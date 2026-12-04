"""Microsoft's Invocations host provides readiness, session integration and shutdown."""
import asyncio
import json
from azure.ai.agentserver.invocations import InvocationAgentServerHost
from starlette.requests import Request
from starlette.responses import JSONResponse
from agent import run

app = InvocationAgentServerHost()

@app.invoke_handler
async def invoke(request: Request):
    raw = bytearray()
    async for chunk in request.stream():
        raw.extend(chunk)
        if len(raw) > 65536:
            return JSONResponse({"error":"request too large"},413)
    try:
        body = json.loads(raw)
        if not isinstance(body,dict) or not isinstance(body.get("report"),str):
            raise ValueError()
    except (UnicodeError,ValueError):
        return JSONResponse({"error":"invalid report"},400)
    return JSONResponse(await asyncio.to_thread(run,body))

if __name__ == "__main__":
    app.run()
