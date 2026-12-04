import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import contextmanager
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from io import BytesIO
from urllib.request import Request, urlopen
from agent import encode, run
from bench import invoke, verify
from costs import calculate
from server import Handler

@contextmanager
def service(tools=False):
    server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
    server.tools_mode=tools
    thread=threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

class ContractTests(unittest.TestCase):
    def setUp(self):
        env=patch.dict(os.environ,{"TENANT_ID":"north","WORK_CPU_MS":"0","WORK_MEM_MB":"0"},clear=True)
        env.start()
        self.addCleanup(env.stop)

    def test_protocols_and_decisions(self):
        with service() as root:
            for profile, path in [("alibaba","/ag-ui/agent"),("volcano","/invoke"),("google","/api/reasoning_engine"),
                                  ("microsoft","/invocations"),("local","/invocations")]:
                for report in ("north-match","north-mismatch","south-close"):
                    with self.subTest(profile=profile,report=report):
                        self.assertTrue(verify(report,invoke(profile,root+path,report)))
            for path in ("/","/readiness","/ping","/healthz","/health","/liveness"):
                with urlopen(root+path) as response:
                    self.assertEqual(response.status,200)

    def test_remote_mcp_and_tenant_guard(self):
        with service(True) as root, patch.dict(os.environ,{"TOOL_URL":root+"/mcp","TOOL_TOKEN":"test-only"}):
            obj=run({"report":"north-mismatch"})
            self.assertTrue(verify("north-mismatch",obj))
            self.assertEqual([s["step"] for s in obj["spans"]][:3],["mcp_initialize","read_ledger","lookup_policy"])
            denied=run({"report":"south-close","tenant":"south"})
            self.assertTrue(verify("south-close",denied))
            self.assertFalse(denied["spans"])

    def test_sandbox_session_is_created_when_configured(self):
        class Response(BytesIO):
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
        captured = {}
        def fake_open(request, timeout):
            captured["url"] = request.full_url
            captured["authorization"] = request.get_header("Authorization")
            return Response(json.dumps({"Result": {"SessionId": "s-1", "UserSessionId": "recon-1"}}).encode())
        with patch.dict(os.environ, {"AGENTKIT_TOOL_ID": "t-1", "VOLCENGINE_ACCESS_KEY": "ak", "VOLCENGINE_SECRET_KEY": "sk"}):
            with patch("sandbox.urlopen", fake_open):
                obj = run({"report": "north-match", "attempt_id": "80982c96-c027-46f4-9f4b-9fa6e3702895"})
        self.assertTrue(verify("north-match", obj))
        self.assertEqual(obj["sandbox"]["session_id"], "s-1")
        self.assertIn("Action=InvokeTool", captured["url"])
        self.assertTrue(captured["authorization"].startswith("HMAC-SHA256 Credential=ak/"))
        self.assertEqual(obj["spans"][-1]["step"], "sandbox")

    def test_workload_profile_is_attached_to_a_successful_check(self):
        with patch.dict(os.environ, {"WORK_CPU_MS": "80", "WORK_MEM_MB": "1"}):
            obj = run({"report": "north-match"})
        self.assertEqual(obj["resources"]["profile"], "recon-v1")
        self.assertGreaterEqual(obj["resources"]["runtime"]["cpu_ms_actual"], 70)
        self.assertEqual(obj["resources"]["runtime"]["mem_mb"], 1)
        self.assertIn("runtime_cpu", obj["resources"]["list_price_cny"])
        denied = run({"report": "south-close"})
        self.assertNotIn("resources", denied)

    def test_invoiced_cost(self):
        with tempfile.TemporaryDirectory() as tmp:
            log=Path(tmp,"run.jsonl")
            bill=Path(tmp,"bill.csv")
            log.write_text("\n".join(json.dumps(dict(platform="test",run_id="r",arm="inline",seq=i,status=s,correct=c))
                                     for i,(s,c) in enumerate([("ok",True),("error",False),("denied",True)])))
            bill.write_text("platform,run_id,arm,line_id,component,currency,unit,quantity,net_amount\n"
                            "test,r,inline,1,gateway,CNY,h,2,1.50\n")
            self.assertEqual(calculate(log,bill)["cost_per_1000_successes"],1500)
