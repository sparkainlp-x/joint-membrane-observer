# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score frozen prereg_v0.8.0.md claims N1-N8. Bars not moved here."""
import json
import numpy as np
from joint import run4, condition4, condition3
from run_v050 import f50

PRIMARY = list(range(80000, 80048))
ROBUST = list(range(90000, 90048))
GRID = [0.03, 0.05, 0.07, 0.09, 0.11, 0.14, 0.17, 0.22]
DELAYS = [0, 1, 2, 4, 8, 12, 30]


def arm(seeds, **kw):
    m, se = condition4(seeds, **kw)
    return {"mean": m, "se": se}


def score(seeds):
    r = {}
    sweep11 = {d: arm(seeds, f=0.11, delay=d) for d in DELAYS}
    sweep22 = {d: arm(seeds, f=0.22, delay=d) for d in DELAYS}
    r["N1"] = {"f11_d0": sweep11[0]["mean"], "f11_d8": sweep11[8]["mean"],
               "f11_d0_se": sweep11[0]["se"], "f11_d8_se": sweep11[8]["se"],
               "diff": sweep11[0]["mean"] - sweep11[8]["mean"],
               "pass": bool(sweep11[0]["mean"] - sweep11[8]["mean"] >= 0.05)}
    curves = {}
    f50s = {}
    for d in (0, 8):
        curves[d] = {f: arm(seeds, f=f, delay=d) for f in GRID}
        f50s[d] = f50(GRID, [curves[d][f]["mean"] for f in GRID])
    r["N2"] = {"f50_d0": f50s[0], "f50_d8": f50s[8],
               "curve_d0": {str(k): v for k, v in curves[0].items()},
               "curve_d8": {str(k): v for k, v in curves[8].items()},
               "pass": bool(f50s[0] is not None and f50s[8] is not None
                            and f50s[8] >= f50s[0] + 0.02)}
    r["N3"] = {"f22_d0": sweep22[0]["mean"], "f22_d8": sweep22[8]["mean"],
               "f22_d8_se": sweep22[8]["se"],
               "pass": bool(sweep22[8]["mean"] >= 0.60
                            and sweep22[8]["mean"]
                            >= sweep22[0]["mean"] - 0.15)}
    r["N4"] = {"f11_d0": sweep11[0]["mean"], "f11_d2": sweep11[2]["mean"],
               "f11_d12": sweep11[12]["mean"],
               "sweep_f11": {str(k): v for k, v in sweep11.items()},
               "sweep_f22": {str(k): v for k, v in sweep22.items()},
               "pass": bool(sweep11[0]["mean"] >= sweep11[2]["mean"] - 0.02
                            and sweep11[2]["mean"]
                            >= sweep11[12]["mean"] - 0.02
                            and sweep11[0]["mean"] - sweep11[12]["mean"]
                            >= 0.08)}
    m1 = arm(seeds, f=0.11, delay=4, diffuse_steps=1)
    m4 = arm(seeds, f=0.11, delay=4, diffuse_steps=4)
    r["N5"] = {"f11_d4_m1": m1["mean"], "f11_d4_m4": m4["mean"],
               "f11_d4_m1_se": m1["se"], "f11_d4_m4_se": m4["se"],
               "diff": m4["mean"] - m1["mean"],
               "pass": bool(m4["mean"] >= m1["mean"] + 0.03)}
    shuf = arm(seeds, f=0.22, delay=8, ref_mode="shuffled")
    wrong_out = [run4(s, f=0.22, delay=8, ref_mode="wrong") for s in seeds]
    wrong = float(np.mean([o["crystallized"] for o in wrong_out]))
    wrong_order = float(np.mean([o["order"] for o in wrong_out]))
    r["N6"] = {"shuffled_f22_d8": shuf["mean"], "shuffled_se": shuf["se"],
               "wrong_f22_d8": wrong, "wrong_order": wrong_order,
               "pass": bool(shuf["mean"] <= 0.20 and wrong <= 0.10
                            and wrong_order >= 0.70)}
    static11, static11_se = condition3(seeds, f=0.11, broadcast="local")
    r["N7"] = {"static_local_f11": static11, "static_local_se": static11_se,
               "dynamic_d8_f11": sweep11[8]["mean"],
               "diff": static11 - sweep11[8]["mean"],
               "pass": bool(static11 - sweep11[8]["mean"] >= 0.05)}
    r["N8"] = {"f22_d0": sweep22[0]["mean"], "f22_d30": sweep22[30]["mean"],
               "f22_d30_se": sweep22[30]["se"],
               "diff": sweep22[0]["mean"] - sweep22[30]["mean"],
               "pass": bool(sweep22[30]["mean"]
                            <= sweep22[0]["mean"] - 0.20)}
    return r


if __name__ == "__main__":
    primary = score(PRIMARY)
    robust = score(ROBUST)
    out = {"primary_seeds": "80000-80047", "robust_seeds": "90000-90047",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims_primary": len(primary), "claims_robust": len(robust)}
    with open("results_v0.8.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j in sorted(res):
            v = res[j]
            nums = " ".join(f"{k}={x:.3f}" for k, x in v.items()
                            if isinstance(x, float))
            print(f"  {j} {'PASS' if v['pass'] else 'FAIL'}  {nums}")
