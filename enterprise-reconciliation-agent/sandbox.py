"""Open one AgentKit code-sandbox session per reconciliation."""
import hashlib
import hmac
import json
import os
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

class SandboxError(Exception):
    pass

def _sign(host, query, body, ak, sk, region, now):
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    day = stamp[:8]
    payload_hash = hashlib.sha256(body).hexdigest()
    canonical_query = "&".join(
        f"{quote(key, safe='-_.~')}={quote(query[key], safe='-_.~')}" for key in sorted(query))
    canonical_headers = f"host:{host}\nx-content-sha256:{payload_hash}\nx-date:{stamp}\n"
    canonical = "\n".join(("POST", "/", canonical_query, canonical_headers, "host;x-content-sha256;x-date", payload_hash))
    scope = f"{day}/{region}/agentkit/request"
    string_to_sign = "\n".join(("HMAC-SHA256", stamp, scope, hashlib.sha256(canonical.encode()).hexdigest()))
    key = sk.encode()
    for part in (day, region, "agentkit", "request"):
        key = hmac.new(key, part.encode(), hashlib.sha256).digest()
    signature = hmac.new(key, string_to_sign.encode(), hashlib.sha256).hexdigest()
    authorization = f"HMAC-SHA256 Credential={ak}/{scope}, SignedHeaders=host;x-content-sha256;x-date, Signature={signature}"
    return authorization, stamp, payload_hash

def open_sandbox(trace):
    tool_id = os.environ["AGENTKIT_TOOL_ID"]
    ak = os.getenv("VOLCENGINE_ACCESS_KEY") or os.getenv("VOLC_ACCESSKEY")
    sk = os.getenv("VOLCENGINE_SECRET_KEY") or os.getenv("VOLC_SECRETKEY")
    if not ak or not sk:
        raise SandboxError("missing_credentials")
    region = os.getenv("VOLCENGINE_REGION", "cn-beijing")
    from workload import profile, sandbox_source
    spec = profile()
    ttl = spec["sandbox"]["ttl_s"]
    code = sandbox_source(spec)
    # A new user session makes InvokeTool create a sandbox instance.
    body = json.dumps({
        "ToolId": tool_id,
        "UserSessionId": "recon-" + trace,
        "Ttl": ttl,
        "OperationType": "RunCode",
        "OperationPayload": json.dumps({
            "code": code,
            "timeout": max(30, spec["sandbox"]["cpu_ms"] // 1000 + 30),
            "kernel_name": "python3",
        }, separators=(",", ":")),
    }, separators=(",", ":")).encode()
    host = f"agentkit.{region}.volces.com"
    query = {"Action": "InvokeTool", "Version": "2025-10-30"}
    authorization, stamp, payload_hash = _sign(host, query, body, ak, sk, region, datetime.now(timezone.utc))
    request = Request(
        "https://" + host + "/?" + "&".join(f"{key}={query[key]}" for key in sorted(query)),
        data=body,
        headers={
            "Host": host,
            "Content-Type": "application/json",
            "X-Date": stamp,
            "X-Content-Sha256": payload_hash,
            "Authorization": authorization,
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=max(90, spec["sandbox"]["cpu_ms"] // 1000 + 75)) as response:
            payload = json.load(response)
    except HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        code = f"HTTP {exc.code}"
        try:
            code = json.loads(raw)["ResponseMetadata"]["Error"]["Code"]
        except (KeyError, ValueError, TypeError):
            pass
        error = SandboxError(code)
        error.code = exc.code
        raise error from None
    meta = payload.get("ResponseMetadata") or {}
    if "Error" in meta:
        raise SandboxError((meta["Error"] or {}).get("Code") or "ApiError")
    result = payload["Result"]
    return {"session_id": result.get("SessionId"), "user_session_id": result.get("UserSessionId"), "tool_id": tool_id,
            "cpu_ms": spec["sandbox"]["cpu_ms"], "mem_mb": spec["sandbox"]["mem_mb"], "ttl_s": ttl}
