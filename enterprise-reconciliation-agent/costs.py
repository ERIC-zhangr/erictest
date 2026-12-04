"""Join a dedicated run's invoiced SKU lines to verified business outcomes."""
import csv
import json
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

def calculate(log, invoice):
    runs = [json.loads(line) for line in Path(log).read_text().splitlines() if line.strip()]
    key = {(r["platform"],r["run_id"],r["arm"]) for r in runs}
    if len(key)!=1 or len({r["seq"] for r in runs})!=len(runs):
        raise ValueError("supply one non-empty, unduplicated run")
    platform,run_id,arm=key.pop()
    with open(invoice,newline="",encoding="utf-8-sig") as f:
        rows=[r for r in csv.DictReader(f) if (r["platform"],r["run_id"],r["arm"])==(platform,run_id,arm)]
    if not rows or len({r["currency"] for r in rows})!=1:
        raise ValueError("missing bill or mixed currencies")
    by_component=defaultdict(Decimal)
    details=[]
    seen=set()
    for r in rows:
        if not all(r.get(k,"").strip() for k in ("line_id","component","currency","unit","quantity","net_amount")) or r["line_id"] in seen:
            raise ValueError("missing or repeated invoice line")
        seen.add(r["line_id"])
        qty,amount=Decimal(r["quantity"]),Decimal(r["net_amount"])
        if not qty.is_finite() or not amount.is_finite() or qty<0:
            raise ValueError("invalid quantity or amount")
        by_component[r["component"]]+=amount
        details.append({"line":r["line_id"],"component":r["component"],"unit":r["unit"],
                        "quantity":str(qty),"net":str(amount),"effective_unit_price":str(amount/qty) if qty else None})
    successes=sum(r["correct"] and r["status"]=="ok" for r in runs)
    total=sum(by_component.values())
    planned_vcpu_s = Decimal(0)
    planned_gb_s = Decimal(0)
    for r in runs:
        runtime = ((r.get("resources") or {}).get("runtime") or {})
        if r.get("correct") and r.get("status") == "ok" and runtime:
            seconds = Decimal(runtime.get("cpu_ms") or 0) / 1000
            planned_vcpu_s += seconds
            planned_gb_s += Decimal(runtime.get("mem_mb") or 0) / 1024 * seconds
    return dict(platform=platform,run_id=run_id,arm=arm,currency=rows[0]["currency"],attempts=len(runs),
                successful_reconciliations=successes,total=total,by_component=by_component,lines=details,
                planned_runtime_vcpu_seconds=planned_vcpu_s,planned_runtime_gb_seconds=planned_gb_s,
                cost_per_1000_successes=total*1000/successes if successes else None)

if __name__=="__main__":
    print(json.dumps(calculate(*sys.argv[1:]),default=str,indent=2))
