"""Compare two matched replay windows, preserving the business-task denominators."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from bench import GOLD, quantiles
from costs import calculate

def read_run(path, arm):
    rows = [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
    settings = {(r["platform"],r["run_id"],r["concurrency"],r["arm"]) for r in rows}
    if len(settings) != 1 or settings.pop()[-1] != arm:
        raise ValueError(f"expected one {arm} run in {path}")
    if len({r["seq"] for r in rows}) != len(rows):
        raise ValueError("duplicate attempts")
    return rows

def describe(rows):
    oks = [r for r in rows if r["correct"] and r["status"]=="ok"]
    eligible = [r for r in rows if r["report"]!="south-close"]
    rejects = [r for r in rows if r["report"]=="south-close"]
    samples = defaultdict(list)
    for row in rows:
        if row["correct"]:
            samples["task/"+row["report"]].append(row["ms"])
            for span in row["spans"]:
                if span["ok"]:
                    samples["step/"+span["step"]].append(span["ms"])
    return {"submitted":len(rows),"eligible":len(eligible),"completed":len(oks),
            "unexpected_outcomes":sum(not r["correct"] for r in rows),
            "unexpected_pct":100*sum(not r["correct"] for r in rows)/len(rows),
            "business_failure_pct":100*(len(eligible)-len(oks))/len(eligible) if eligible else None,
            "expected_denials":len(rejects),"correct_denials":sum(r["correct"] for r in rejects),
            "failed_http_or_validation":dict(Counter(str(r.get("http_status") or r.get("error") or "wrong_result") for r in rows if not r["correct"])),
            "latency_ms":{k:{"n":len(v),**quantiles(v)} for k,v in sorted(samples.items())}}

def compare(direct, gateway, bill=None):
    left,right=read_run(direct,"direct-mcp"),read_run(gateway,"gateway-mcp")
    def signature(rows):
        return Counter((r["platform"],r["concurrency"],r["report"]) for r in rows)
    if signature(left)!=signature(right) or set(r["report"] for r in left)!=set(GOLD):
        raise ValueError("require matched platform, concurrency and counts for all three workloads")
    b,c=describe(left),describe(right)
    common=b["latency_ms"].keys() & c["latency_ms"].keys()
    delta={"p95_ms":{k:round(c["latency_ms"][k]["p95"]-b["latency_ms"][k]["p95"],3) for k in sorted(common)},
           "business_failure_percentage_points":round(c["business_failure_pct"]-b["business_failure_pct"],4)}
    if bill:
        bcost,ccost=calculate(direct,bill),calculate(gateway,bill)
        if bcost["currency"]!=ccost["currency"]:
            raise ValueError("use one currency")
        for summary,cost in [(b,bcost),(c,ccost)]:
            summary["cost"]={k:cost[k] for k in ("currency","total","by_component","cost_per_1000_successes")}
        if bcost["cost_per_1000_successes"] is not None and ccost["cost_per_1000_successes"] is not None:
            delta["cost_per_1000_successes"]=ccost["cost_per_1000_successes"]-bcost["cost_per_1000_successes"]
    return {"direct_mcp":b,"gateway_mcp":c,"gateway_minus_direct":delta}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("direct")
    parser.add_argument("gateway")
    parser.add_argument("--bill")
    args=parser.parse_args()
    print(json.dumps(compare(args.direct,args.gateway,args.bill),ensure_ascii=False,indent=2,default=str))
