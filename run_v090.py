# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score frozen prereg_v0.9.0.md corrected claims P1-P10. Bars not moved."""
import json
import numpy as np
from joint import run4, condition4, condition3
from run_v050 import f50

PRIMARY = list(range(100000, 100048))
ROBUST = list(range(110000, 110048))
GRID = [0.03, 0.05, 0.07, 0.09, 0.11, 0.14, 0.17, 0.22]


def arm(seeds, **kw):
    m, se = condition4(seeds, **kw)
    return {"mean": m, "se": se}


def curve_f50(seeds, **kw):
    curve = {f: arm(seeds, f=f, **kw) for f in GRID}
    return curve, f50(GRID, [curve[f]["mean"] for f in GRID])


def score(seeds):
    r = {}
    a11 = {d: arm(seeds, f=0.11, delay=d) for d in (0, 2, 8, 12)}
    a22 = {d: arm(seeds, f=0.22, delay=d) for d in (0, 8, 30)}
    r["P1"] = {"f11_d0": a11[0]["mean"], "f11_d8": a11[8]["mean"],
               "f11_d0_se": a11[0]["se"], "f11_d8_se": a11[8]["se"],
               "diff": a11[0]["mean"] - a11[8]["mean"],
               "pass": bool(a11[0]["mean"] - a11[8]["mean"] >= 0.08)}
    c0, f0 = curve_f50(seeds, delay=0)
    c8, f8 = curve_f50(seeds, delay=8)
    r["P2"] = {"f50_d0": f0, "f50_d8": f8,
               "curve_d0": {str(k): v for k, v in c0.items()},
               "curve_d8": {str(k): v for k, v in c8.items()},
               "pass": bool(f0 is not None and f8 is not None
                            and f8 >= f0 + 0.015)}
    r["P3"] = {"f22_d0": a22[0]["mean"], "f22_d8": a22[8]["mean"],
               "f22_d8_se": a22[8]["se"],
               "pass": bool(a22[8]["mean"] >= 0.65
                            and a22[8]["mean"] >= a22[0]["mean"] - 0.08)}
    m1 = arm(seeds, f=0.11, delay=4, diffuse_steps=1)
    m4 = arm(seeds, f=0.11, delay=4, diffuse_steps=4)
    r["P4"] = {"f11_d4_m1": m1["mean"], "f11_d4_m4": m4["mean"],
               "f11_d4_m1_se": m1["se"], "f11_d4_m4_se": m4["se"],
               "diff": m4["mean"] - m1["mean"],
               "pass": bool(m4["mean"] - m1["mean"] <= -0.02)}
    r["P5"] = {"f11_d0": a11[0]["mean"], "f11_d2": a11[2]["mean"],
               "f11_d12": a11[12]["mean"],
               "diff_d0_d12": a11[0]["mean"] - a11[12]["mean"],
               "pass": bool(a11[0]["mean"] >= a11[2]["mean"] - 0.02
                            and a11[2]["mean"] >= a11[12]["mean"] - 0.02
                            and a11[0]["mean"] - a11[12]["mean"] >= 0.10)}
    c8w, f8w = curve_f50(seeds, delay=8, repair="weak")
    r["P6"] = {"f50_d8_none": f8, "f50_d8_weak": f8w,
               "curve_d8_weak": {str(k): v for k, v in c8w.items()},
               "pass": bool(f8 is not None and f8w is not None
                            and f8w >= f8 - 0.01)}
    ceil_w = arm(seeds, f=0.22, delay=8, repair="weak")
    r["P7"] = {"f22_d8_none": a22[8]["mean"], "f22_d8_weak": ceil_w["mean"],
               "f22_d8_weak_se": ceil_w["se"],
               "diff": ceil_w["mean"] - a22[8]["mean"],
               "pass": bool(ceil_w["mean"] - a22[8]["mean"] >= 0.03)}
    static11, static11_se = condition3(seeds, f=0.11, broadcast="local")
    r["P8"] = {"static_local_f11": static11, "static_local_se": static11_se,
               "dynamic_d8_f11": a11[8]["mean"],
               "diff": static11 - a11[8]["mean"],
               "pass": bool(static11 - a11[8]["mean"] >= 0.10)}
    r["P9"] = {"f22_d0": a22[0]["mean"], "f22_d30": a22[30]["mean"],
               "f22_d30_se": a22[30]["se"],
               "diff": a22[0]["mean"] - a22[30]["mean"],
               "pass": bool(a22[0]["mean"] - a22[30]["mean"] >= 0.30)}
    shuf = arm(seeds, f=0.22, delay=8, ref_mode="shuffled")
    wrong_out = [run4(s, f=0.22, delay=8, ref_mode="wrong") for s in seeds]
    wrong = float(np.mean([o["crystallized"] for o in wrong_out]))
    wrong_order = float(np.mean([o["order"] for o in wrong_out]))
    r["P10"] = {"shuffled_f22_d8": shuf["mean"], "shuffled_se": shuf["se"],
                "wrong_f22_d8": wrong, "wrong_order": wrong_order,
                "pass": bool(shuf["mean"] <= 0.20 and wrong <= 0.10
                             and wrong_order >= 0.80)}
    return r


if __name__ == "__main__":
    primary = score(PRIMARY)
    robust = score(ROBUST)
    out = {"primary_seeds": "100000-100047", "robust_seeds": "110000-110047",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims_primary": len(primary), "claims_robust": len(robust)}
    with open("results_v0.9.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j in sorted(res, key=lambda s: int(s[1:])):
            v = res[j]
            nums = " ".join(f"{k}={x:.3f}" for k, x in v.items()
                            if isinstance(x, float))
            print(f"  {j} {'PASS' if v['pass'] else 'FAIL'}  {nums}")
