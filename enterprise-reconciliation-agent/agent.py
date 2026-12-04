"""Read-only enterprise reconciliation agent and reference MCP tools (Python 3.12)."""
import json
import os
import time
import uuid
from urllib.request import Request, urlopen
from sandbox import SandboxError, open_sandbox
from workload import consume, profile

# Synthetic ERP, ledger and policy fixtures. Amounts are integer CNY cents.
REPORTS = {
    "north-mismatch": ("north", [120000, 80000, -5000], 190000),
    "north-match": ("north", [45000, 55000], 100000),
    "south-close": ("south", [72000, 28000], 100000),
}
POLICY = {"id": "FIN-07", "review_threshold_cents": 1000}

def lookup(name, args, tenant):
    row = REPORTS.get(args["report"])
    if not row or row[0] != tenant:
        raise PermissionError("report unavailable")
    if name == "read_ledger":
        return {"items_cents": row[1], "reported_cents": row[2]}
    if name == "lookup_policy":
        return POLICY.copy()
    raise ValueError("unknown tool")

def encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False).encode()

def now_ms(start):
    return round((time.perf_counter() - start) * 1000, 3)

class MCP:
    """A fresh Streamable HTTP MCP session per business task."""
    def __init__(self, url, trace):
        self.url = url
        self.headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                        "X-Request-Id": trace}
        if token := os.getenv("TOOL_TOKEN"):
            self.headers["Authorization"] = "Bearer " + token
        self.seq = 0

    def rpc(self, method, params, notify=False):
        self.seq += 1
        msg = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notify:
            msg["id"] = self.seq
        with urlopen(Request(self.url, encode(msg), self.headers), timeout=20) as response:
            if method == "initialize" and (session := response.headers.get("Mcp-Session-Id")):
                self.headers["Mcp-Session-Id"] = session
            if notify:
                return
            if response.headers.get_content_type() == "text/event-stream":
                chunks = []
                for line in response:
                    line = line.decode().rstrip("\r\n")
                    if line.startswith("data:"):
                        chunks.append(line[5:].lstrip())
                    elif not line and chunks:
                        event = json.loads("\n".join(chunks))
                        chunks.clear()
                        if event.get("id") == self.seq:
                            break
                else:
                    raise RuntimeError("MCP stream ended before reply")
            else:
                event = json.load(response)
            if event.get("id") != self.seq or "result" not in event:
                raise RuntimeError("MCP request failed")
            return event["result"]

    def open(self):
        result = self.rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                        "clientInfo": {"name": "oas-reconciliation", "version": "1"}})
        if result["protocolVersion"] not in {"2025-03-26","2025-06-18","2025-11-25"}:
            raise RuntimeError("unsupported MCP version")
        self.headers["MCP-Protocol-Version"] = result["protocolVersion"]
        self.rpc("notifications/initialized", {}, notify=True)

    def call(self, name, args):
        alias = os.getenv("MCP_" + name.upper(), name)
        result = self.rpc("tools/call", {"name": alias, "arguments": args})
        if result.get("isError"):
            raise RuntimeError("tool failed")
        if "structuredContent" in result:
            return result["structuredContent"]
        return json.loads(result["content"][0]["text"])

    def close(self):
        if "Mcp-Session-Id" in self.headers:
            from urllib.error import HTTPError
            try:
                with urlopen(Request(self.url, headers=self.headers, method="DELETE"), timeout=10):
                    pass
            except HTTPError as exc:
                if exc.code != 405:
                    raise

def explain(facts):
    payload = {"model": os.environ["MODEL_ID"], "temperature": 0, "max_tokens": 160,
               "messages": [{"role":"system","content":"用一句中文解释核对结果，只根据给定数据。金额单位为分。"},
                            {"role":"user","content":encode(facts).decode()}]}
    headers = {"Content-Type":"application/json","Authorization":"Bearer " + os.environ["MODEL_TOKEN"]}
    with urlopen(Request(os.environ["MODEL_URL"], encode(payload), headers), timeout=30) as r:
        obj = json.load(r)
    return obj["choices"][0]["message"]["content"], obj.get("usage")

def run(request):
    report = request.get("report")
    if not isinstance(report, str):
        raise ValueError("report must be a report identifier")
    # One tenant and one entitlement boundary per deployment; never trust caller tenant fields.
    tenant = os.environ["TENANT_ID"]
    try:
        trace = str(uuid.UUID(str(request.get("attempt_id", ""))))
    except ValueError:
        trace = str(uuid.uuid4())
    spans = []
    def timed(name, fn):
        start = time.perf_counter()
        try:
            value = fn()
        except Exception as exc:
            row = {"step":name,"ms":now_ms(start),"ok":False,
                   "error":type(exc).__name__,"upstream_http":getattr(exc,"code",None)}
            if isinstance(exc, SandboxError):
                row["detail"] = str(exc)[:200]
            spans.append(row)
            raise
        spans.append({"step":name,"ms":now_ms(start),"ok":True})
        return value
    route = "mcp" if os.getenv("TOOL_URL") else "inline"
    result = {"trace_id":trace,"route":route,"spans":spans}
    client = None
    try:
        if report not in REPORTS or REPORTS[report][0] != tenant:
            return dict(result, status="denied")
        if route == "mcp":
            client = MCP(os.environ["TOOL_URL"], trace)
            timed("mcp_initialize", client.open)
        def tool(name):
            args = {"report":report}
            return timed(name, lambda: client.call(name, args) if client else lookup(name,args,tenant))
        ledger = tool("read_ledger")
        total = sum(ledger["items_cents"])
        delta = total - ledger["reported_cents"]
        facts = {"sum_cents":total,"delta_cents":delta,"decision":"matched","policy":None}
        if delta:
            policy = tool("lookup_policy")
            facts.update(decision="review" if abs(delta) >= policy["review_threshold_cents"] else "within_tolerance",
                         policy=policy["id"])
        result.update(facts, status="ok")
        if os.getenv("MODEL_URL"):
            result["summary"], result["usage"] = timed("model",lambda:explain(facts))
        else:
            result["summary"] = f"合计 {total/100:.2f} 元，账表差额 {delta/100:.2f} 元。"
        spec = profile()
        actual_ms = timed("workload", lambda: consume(spec))
        spec["runtime"]["cpu_ms_actual"] = actual_ms
        result["resources"] = spec
        if os.getenv("AGENTKIT_TOOL_ID"):
            try:
                created = timed("sandbox", lambda: open_sandbox(trace))
            except Exception:
                created = None
            else:
                spans[-1]["session_id"] = created["session_id"]
                result["sandbox"] = created
        return result
    finally:
        try:
            if client:
                timed("mcp_close",client.close)
        finally:
            print(json.dumps({"trace_id":trace,"route":route,"spans":spans}),flush=True)
