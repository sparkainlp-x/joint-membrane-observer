# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score frozen prereg_v0.7.0.md claims M1-M7. Bars not moved here."""
import json
import numpy as np
from joint import run3, condition3
from run_v050 import f50

PRIMARY = list(range(60000, 60048))
ROBUST = list(range(70000, 70048))
GRID = [0.03, 0.05, 0.07, 0.09, 0.11, 0.14, 0.17, 0.22]


def curve3(seeds, grid, **kw):
    out = {}
    for f in grid:
        m, se = condition3(seeds, f=f, **kw)
        out[f] = {"mean": m, "se": se}
    return out


def score(seeds):
    r = {}
    hi, hi_se = condition3(seeds, f=0.22)
    lo, lo_se = condition3(seeds, f=0.0)
    r["M1"] = {"local_f22": hi, "local_f22_se": hi_se,
               "local_f0": lo, "local_f0_se": lo_se,
               "pass": bool(hi >= 0.70 and lo <= 0.05)}
    local_c = curve3(seeds, GRID)
    oracle_c = curve3(seeds, GRID, broadcast="oracle")
    f50_local = f50(GRID, [local_c[f]["mean"] for f in GRID])
    f50_oracle = f50(GRID, [oracle_c[f]["mean"] for f in GRID])
    r["M2"] = {"curve_local": {str(k): v for k, v in local_c.items()},
               "curve_oracle": {str(k): v for k, v in oracle_c.items()},
               "f50_local": f50_local, "f50_oracle": f50_oracle,
               "locality_cost": (None if None in (f50_local, f50_oracle)
                                 else f50_local - f50_oracle),
               "pass": bool(f50_local is not None and f50_local <= 0.17)}
    ts = {}
    for t in (0, 1, 4, 8, 16, 64):
        m, se = condition3(seeds, f=0.11, t_diffuse=t)
        ts[t] = {"mean": m, "se": se}
    r["M3"] = {"by_t": {str(k): v for k, v in ts.items()},
               "rise_t0_t8": ts[8]["mean"] - ts[0]["mean"],
               "fall_t8_t64": ts[8]["mean"] - ts[64]["mean"],
               "pass": bool(ts[8]["mean"] >= ts[0]["mean"] + 0.15
                            and ts[64]["mean"] <= ts[8]["mean"] - 0.15)}
    shuf, shuf_se = condition3(seeds, f=0.22, ref_mode="shuffled")
    wrong_out = [run3(s, f=0.22, ref_mode="wrong") for s in seeds]
    wrong = float(np.mean([o["crystallized"] for o in wrong_out]))
    wrong_order = float(np.mean([o["order"] for o in wrong_out]))
    r["M4"] = {"shuffled_f22": shuf, "shuffled_se": shuf_se,
               "wrong_f22": wrong, "wrong_order": wrong_order,
               "pass": bool(shuf <= 0.20 and wrong <= 0.10
                            and wrong_order >= 0.70)}
    scat, _ = condition3(seeds, f=0.11, layout="scattered")
    bal, _ = condition3(seeds, f=0.11, layout="clustered_balanced")
    r["M5"] = {"scattered_f11": scat, "clustered_balanced_f11": bal,
               "gap": scat - bal, "pass": bool(scat - bal >= 0.15)}
    w, _ = condition3(seeds, f=0.22, repair="weak")
    rd, _ = condition3(seeds, f=0.22, repair="random_dose")
    r["M6"] = {"weak_f22": w, "random_dose_f22": rd, "diff": w - rd,
               "pass": bool(w - rd >= 0.03)}
    dyn, dyn_se = condition3(seeds, f=0.22, broadcast="dynamic")
    r["M7"] = {"dynamic_f22": dyn, "dynamic_se": dyn_se,
               "local_f22": hi, "diff_dynamic_local": dyn - hi,
               "pass": bool(dyn >= 0.60 and dyn >= hi - 0.15)}
    return r


if __name__ == "__main__":
    primary = score(PRIMARY)
    robust = score(ROBUST)
    out = {"primary_seeds": "60000-60047", "robust_seeds": "70000-70047",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims_primary": len(primary), "claims_robust": len(robust)}
    with open("results_v0.7.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j in sorted(res):
            v = res[j]
            nums = " ".join(f"{k}={x:.3f}" for k, x in v.items()
                            if isinstance(x, float))
            print(f"  {j} {'PASS' if v['pass'] else 'FAIL'}  {nums}")
