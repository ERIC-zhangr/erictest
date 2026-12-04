"""Replay the same task mix and collect per-attempt evidence. No automatic HTTP retries."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import math
import os
import time
import uuid
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from agent import encode, now_ms

# Golden results, deliberately independent of the server's synthetic records.
GOLD = {"north-match":("ok",100000,0,"matched",None),
        "north-mismatch":("ok",195000,5000,"review","FIN-07"),
        "south-close":("denied",None,None,None,None)}
def verify(report, obj):
    actual = tuple(obj.get(k) for k in ("status","sum_cents","delta_cents","decision","policy"))
    return actual == GOLD[report] and (report != "south-close" or set(obj) <= {"status","trace_id","route","spans"})

def invoke(platform,endpoint,task,attempt_id=None):
    body = {"report":task}
    if attempt_id:
        body["attempt_id"] = attempt_id
    if platform == "aws":
        response = AWS_CLIENT.invoke_agent_runtime(agentRuntimeArn=endpoint,qualifier=os.getenv("AWS_QUALIFIER","DEFAULT"),
                     runtimeSessionId=str(uuid.uuid4()),payload=encode(body),contentType="application/json")
        with response["response"] as stream:
            return json.loads(stream.read())
    headers = {"Content-Type":"application/json", **json.loads(os.getenv("BENCH_HEADERS","{}"))}
    if platform == "google":
        body = {"class_method":"query","input":body}
    elif platform == "volcano":
        headers.update(user_id="bench",session_id=str(uuid.uuid4()))
        body = {"prompt":encode(body).decode()}
    elif platform == "alibaba":
        body = {"threadId":str(uuid.uuid4()),"runId":str(uuid.uuid4()),"state":{},"tools":[],"context":[],
                "forwardedProps":{},"messages":[{"id":str(uuid.uuid4()),"role":"user","content":encode(body).decode()}]}
    with urlopen(Request(endpoint,encode(body),headers),timeout=90) as r:
        if platform == "alibaba":
            events = [json.loads(line[5:]) for line in r if line.startswith(b"data:")]
            if not events or events[-1].get("type") != "RUN_FINISHED":
                raise ValueError("incomplete AG-UI response")
            return json.loads("".join(e["delta"] for e in events if e["type"]=="TEXT_MESSAGE_CONTENT"))
        obj = json.load(r)
        return obj["output"] if platform=="google" else obj

def quantiles(values):
    ordered = sorted(values)
    return {f"p{p}":ordered[math.ceil(len(ordered)*p/100)-1] for p in (50,95,99)} if ordered else {}

AWS_CLIENT = None

def main():
    global AWS_CLIENT
    p = argparse.ArgumentParser()
    p.add_argument("platform",choices=["alibaba","volcano","google","aws","microsoft","local"])
    p.add_argument("endpoint")
    p.add_argument("output")
    p.add_argument("--count",type=int,default=30)
    p.add_argument("--concurrency",type=int,default=1)
    p.add_argument("--run-id",required=True)
    p.add_argument("--arm",required=True,choices=["inline","direct-mcp","gateway-mcp"])
    a=p.parse_args()
    if a.count<1 or not 1<=a.concurrency<=100:
        p.error("positive count; concurrency 1..100")
    if a.platform == "aws":
        import boto3
        from botocore.config import Config
        AWS_CLIENT = boto3.client("bedrock-agentcore",config=Config(retries={"total_max_attempts":1},max_pool_connections=a.concurrency))
    def attempt(i):
        report = tuple(GOLD)[i%len(GOLD)]
        row = {"platform":a.platform,"run_id":a.run_id,"arm":a.arm,"seq":i,"report":report,
               "started_utc":datetime.now(timezone.utc).isoformat(),"concurrency":a.concurrency,
               "attempt_id":str(uuid.uuid4())}
        start=time.perf_counter()
        try:
            obj=invoke(a.platform,a.endpoint,report,row["attempt_id"])
            route = "inline" if a.arm=="inline" else "mcp"
            row.update(correct=verify(report,obj) and obj["route"]==route,status=obj["status"],
                       trace_id=obj["trace_id"],spans=obj["spans"],usage=obj.get("usage"),
                       resources=obj.get("resources"))
        except Exception as exc:
            row.update(correct=False,status="error",error=type(exc).__name__)
            if isinstance(exc,HTTPError):
                row["http_status"]=exc.code
            aws_error = getattr(exc, "response", None)
            if isinstance(aws_error, dict):
                row["http_status"] = aws_error.get("ResponseMetadata", {}).get("HTTPStatusCode")
                row["provider_error"] = aws_error.get("Error", {}).get("Code")
        row["ms"]=now_ms(start)
        return row
    metrics=defaultdict(list)
    correct=0
    with open(a.output,"x",encoding="utf-8") as out, ThreadPoolExecutor(a.concurrency) as pool:
        for row in pool.map(attempt,range(a.count)):
            print(json.dumps(row),file=out,flush=True)
            if row["correct"]:
                correct+=1
                metrics["end_to_end/"+row["report"]].append(row["ms"])
                for span in row["spans"]:
                    metrics[span["step"]].append(span["ms"])
    print(json.dumps({"attempts":a.count,"passed_including_expected_denials":correct,
                      "latency_ms":{k:dict(n=len(v),**quantiles(v)) for k,v in metrics.items()}},indent=2))
    return int(correct != a.count)

if __name__ == "__main__":
    raise SystemExit(main())
