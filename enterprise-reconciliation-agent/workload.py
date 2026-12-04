"""One fixed consumption profile for every successful reconciliation."""
import os
import time
from decimal import Decimal

PROFILE = "recon-v2"
# List prices from the AgentKit billing table, yuan. Sandbox estimate assumes
# the template keeps 1 vCPU and 1 GiB for the whole session TTL.
RATES = {
    "runtime_vcpu_per_s": Decimal("0.000097375"),
    "runtime_gb_per_s": Decimal("0.000015456"),
    "sandbox_vcpu_per_s": Decimal("0.0000405"),
    "sandbox_gb_per_s": Decimal("0.0000102"),
}

def _int(name, default, low, high):
    try:
        value = int(os.getenv(name, str(default)))
    except ValueError:
        value = default
    return min(high, max(low, value))

def profile():
    runtime_cpu_ms = _int("WORK_CPU_MS", 300000, 0, 1800000)
    runtime_mem_mb = _int("WORK_MEM_MB", 768, 0, 1024)
    sandbox_cpu_ms = _int("SANDBOX_CPU_MS", 120000, 0, 600000)
    sandbox_mem_mb = _int("SANDBOX_MEM_MB", 256, 0, 512)
    sandbox_ttl_s = _int("SANDBOX_TTL", 43200, 60, 86400)
    runtime_vcpu_s = Decimal(runtime_cpu_ms) / 1000
    runtime_gb_s = Decimal(runtime_mem_mb) / 1024 * runtime_vcpu_s
    sandbox_vcpu_s = Decimal(sandbox_ttl_s)
    sandbox_gb_s = Decimal(sandbox_ttl_s)
    return {
        "profile": PROFILE,
        "runtime": {"cpu_ms": runtime_cpu_ms, "mem_mb": runtime_mem_mb},
        "sandbox": {"cpu_ms": sandbox_cpu_ms, "mem_mb": sandbox_mem_mb, "ttl_s": sandbox_ttl_s,
                    "assumed_spec": "1 vCPU + 1 GiB for the session TTL"},
        "list_price_cny": {
            "runtime_cpu": str(runtime_vcpu_s * RATES["runtime_vcpu_per_s"]),
            "runtime_mem": str(runtime_gb_s * RATES["runtime_gb_per_s"]),
            "sandbox_if_1vcpu_1gib": str(sandbox_vcpu_s * RATES["sandbox_vcpu_per_s"] + sandbox_gb_s * RATES["sandbox_gb_per_s"]),
        },
    }

def consume(spec):
    cpu_ms = spec["runtime"]["cpu_ms"]
    mem_mb = spec["runtime"]["mem_mb"]
    buf = bytearray(mem_mb * 1024 * 1024) if mem_mb else b""
    for offset in range(0, len(buf), 4096):
        buf[offset] = 1
    started = time.perf_counter()
    deadline = started + cpu_ms / 1000
    acc = 0
    while time.perf_counter() < deadline:
        acc = (acc * 1664525 + 1013904223) & 0xFFFFFFFF
    actual_ms = (time.perf_counter() - started) * 1000
    del buf, acc
    return round(actual_ms, 3)

def sandbox_source(spec):
    cpu_ms = spec["sandbox"]["cpu_ms"]
    mem_mb = spec["sandbox"]["mem_mb"]
    return (
        "import time\n"
        f"cpu_ms={cpu_ms}\n"
        f"mem_mb={mem_mb}\n"
        "buf=bytearray(mem_mb*1024*1024) if mem_mb else b''\n"
        "for i in range(0,len(buf),4096):\n"
        "    buf[i]=1\n"
        "end=time.perf_counter()+cpu_ms/1000\n"
        "x=0\n"
        "while time.perf_counter()<end:\n"
        "    x=(x*1664525+1013904223)&0xFFFFFFFF\n"
        "print(x)\n"
    )
