import hmac
import json
import os
import signal
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from agent import encode, lookup, run

TOOLS = ["read_ledger","lookup_policy"]
class Handler(BaseHTTPRequestHandler):
    def send(self, status, value, content_type="application/json"):
        data = value if isinstance(value,bytes) else encode(value)
        self.send_response(status)
        self.send_header("Content-Type",content_type)
        self.send_header("Content-Length",str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.split("?")[0] in ("/","/healthz","/health","/liveness","/ping","/readiness"):
            self.send(200,{"status":"Healthy","time_of_last_update":int(time.time())})
        else:
            self.send(404,{})

    def do_POST(self):
        path = self.path.split("?")[0]
        try:
            length = int(self.headers.get("Content-Length",0))
            if not 0 < length <= 65536:
                return self.send(413,{})
            data = json.loads(self.rfile.read(length))
            if not isinstance(data,dict):
                raise ValueError()
            if self.server.tools_mode:
                if path != "/mcp":
                    return self.send(404,{})
                return self.mcp(data)
            if path == "/ag-ui/agent":
                message = next(m["content"] for m in reversed(data["messages"]) if m["role"]=="user")
                task = json.loads(message)
                thread, run_id = data["threadId"], data["runId"]
            elif path == "/api/reasoning_engine":
                if data.get("class_method") != "query":
                    raise ValueError()
                task = data["input"]
            elif path in ("/invoke","/invocations"):
                task = json.loads(data["prompt"]) if path == "/invoke" and "prompt" in data else data
            else:
                return self.send(404,{})
            if not isinstance(task,dict) or not isinstance(task.get("report"),str):
                raise ValueError()
        except (KeyError,ValueError,StopIteration,TypeError):
            return self.send(400,{"error":"invalid request"})
        try:
            output = run(task)
        except Exception as exc:
            print("task failure: " + type(exc).__name__, file=sys.stderr,flush=True)
            return self.send(502,{"error":"upstream task failed"})
        if path == "/ag-ui/agent":
            mid = str(uuid.uuid4())
            events = [{"type":"RUN_STARTED","threadId":thread,"runId":run_id},
                      {"type":"TEXT_MESSAGE_START","messageId":mid,"role":"assistant"},
                      {"type":"TEXT_MESSAGE_CONTENT","messageId":mid,"delta":encode(output).decode()},
                      {"type":"TEXT_MESSAGE_END","messageId":mid},
                      {"type":"RUN_FINISHED","threadId":thread,"runId":run_id}]
            return self.send(200,b"".join(b"data: "+encode(e)+b"\n\n" for e in events),"text/event-stream")
        self.send(200,{"output":output} if path == "/api/reasoning_engine" else output)

    def mcp(self,msg):
        token = os.getenv("TOOL_TOKEN")
        if token and not hmac.compare_digest(self.headers.get("Authorization","").encode(),("Bearer "+token).encode()):
            return self.send(401,{})
        # The gateway may replace or omit the caller correlation header.
        try:
            correlation = str(uuid.UUID(self.headers.get("X-Request-Id", "")))
        except ValueError:
            correlation = None
        method = msg.get("method")
        known_methods = {"initialize", "notifications/initialized", "tools/list", "tools/call"}
        print(json.dumps({"event":"mcp_received","trace_id":correlation,
                          "method":method if isinstance(method,str) and method in known_methods else "other"}),flush=True)
        params = msg.get("params",{})
        if method == "initialize":
            value = {"protocolVersion":"2025-03-26","capabilities":{"tools":{}},
                     "serverInfo":{"name":"finance-fixtures","version":"1"}}
        elif method == "notifications/initialized":
            return self.send(202,b"")
        elif method == "tools/list":
            schema = {"type":"object","properties":{"report":{"type":"string"}},"required":["report"]}
            value = {"tools":[{"name":n,"inputSchema":schema} for n in TOOLS]}
        elif method == "tools/call":
            try:
                record = lookup(params["name"],params["arguments"],os.environ["TENANT_ID"])
                value = {"content":[{"type":"text","text":encode(record).decode()}]}
            except (PermissionError, KeyError, ValueError, TypeError):
                value = {"isError":True,"content":[{"type":"text","text":"tool unavailable"}]}
        else:
            return self.send(200,{"jsonrpc":"2.0","id":msg.get("id"),"error":{"code":-32601,"message":"unknown method"}})
        self.send(200,{"jsonrpc":"2.0","id":msg.get("id"),"result":value})

if __name__=="__main__":
    if os.getenv("TENANT_ID") not in ("north","south"):
        sys.exit("Set TENANT_ID to north or south")
    tools_mode = sys.argv[1:]==["tools"]
    bind = os.getenv("BIND","0.0.0.0")
    if tools_mode and bind not in ("localhost","127.0.0.1") and not os.getenv("TOOL_TOKEN"):
        sys.exit("Remote fixture tools require TOOL_TOKEN")
    server = ThreadingHTTPServer((bind,int(os.getenv("PORT",8090 if tools_mode else 8080))),Handler)
    server.daemon_threads = False
    server.tools_mode = tools_mode
    signal.signal(signal.SIGTERM, lambda *_:threading.Thread(target=server.shutdown).start())
    with server:
        server.serve_forever()
