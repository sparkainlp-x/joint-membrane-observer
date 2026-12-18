# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score frozen prereg_v0.2.0.md: same J1-J10 bars, anchor-exempt, k=0.50."""
import json
import run_v010
from joint import run as base_run, condition as base_condition

BASE = {"anchor_exempt": True, "k_pin": 0.50}
run_v010.run = lambda seed, **kw: base_run(seed, **{**BASE, **kw})
run_v010.condition = lambda seeds, **kw: base_condition(seeds, **{**BASE, **kw})

if __name__ == "__main__":
    primary = run_v010.score(run_v010.PRIMARY)
    robust = run_v010.score(run_v010.ROBUST)
    out = {"primary_seeds": "1000-1023", "robust_seeds": "5000-5023",
           "correction": "anchor_exempt=True, k_pin=0.50 (prereg_v0.2.0.md)",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims": len(primary)}
    with open("results_v0.2.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j, v in res.items():
            nums = " ".join(f"{k}={x:.3f}" for k, x in v.items()
                            if isinstance(x, float))
            print(f"  {j} {'PASS' if v['pass'] else 'FAIL'}  {nums}")
