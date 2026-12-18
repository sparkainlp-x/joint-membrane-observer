# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score frozen prereg_v0.6.0.md claims L1-L6."""
import json
import numpy as np
from joint import run2, condition2
from run_v050 import f50, curve

PRIMARY = list(range(40000, 40048))
ROBUST = list(range(50000, 50048))
BIG = list(range(40000, 40096))


def score(seeds):
    r = {}
    grid = [round(0.05 + 0.01 * i, 2) for i in range(8)]
    curves, f50s = {}, {}
    for bw in (0.2, 0.6, 1.8):
        curves[bw] = curve(seeds, grid, beta_weak=bw)
        f50s[bw] = f50(grid, [curves[bw][f]["mean"] for f in grid])
    r["L1"] = {"f50_by_beta_weak": {str(k): v for k, v in f50s.items()},
               "ceiling_f12": {str(bw): curves[bw][0.12]["mean"]
                               for bw in curves},
               "curves": {str(bw): curves[bw] for bw in curves},
               "pass": bool(f50s[0.2] is not None and f50s[1.8] is not None
                            and f50s[0.2] <= f50s[1.8] - 0.01
                            and curves[1.8][0.12]["mean"]
                            >= curves[0.2][0.12]["mean"] + 0.05)}
    arms = {}
    for f in (0.08, 0.11):
        for pf in (0.0, 0.5, 1.0):
            m, se = condition2(seeds, f=f, repair="weak", repair_frac=pf)
            arms[f"f{f}_repair{pf}"] = {"mean": m, "se": se}
    r["L2"] = {"arms": arms,
               "pass": bool(arms["f0.08_repair0.5"]["mean"]
                            >= arms["f0.08_repair0.0"]["mean"] + 0.02
                            and arms["f0.08_repair0.5"]["mean"]
                            >= arms["f0.08_repair1.0"]["mean"] + 0.02)}
    amap = {}
    for d in (0, 1):
        for a in (0.5, 1.0, 2.0, 3.0):
            m, se = condition2(seeds, f=0.11, alpha=a, delay=d,
                               alpha_inside=True)
            err = float(np.mean([run2(s, f=0.11, alpha=a, delay=d,
                                      alpha_inside=True)["mean_err"]
                                 for s in seeds]))
            amap[f"a{a}_d{d}"] = {"mean": m, "se": se, "mean_err": err}
    r["L3"] = {"alpha_inside_map": amap,
               "pass": bool(amap["a3.0_d1"]["mean"]
                            <= amap["a3.0_d0"]["mean"] - 0.15)}
    grid6 = [round(0.03 + 0.01 * i, 2) for i in range(10)]
    f50g = {}
    for G in (2.0, 3.0, 6.0):
        cg = curve(seeds, grid6, G=G)
        f50g[G] = f50(grid6, [cg[f]["mean"] for f in grid6])
    r["L6"] = {"f50_by_G": {str(k): v for k, v in f50g.items()},
               "f50_times_G": {str(k): (None if v is None else v * k)
                               for k, v in f50g.items()},
               "pass": bool(all(v is not None for v in f50g.values())
                            and f50g[6.0] < f50g[3.0] < f50g[2.0]
                            and f50g[2.0] * 2 < f50g[3.0] * 3 < f50g[6.0] * 6)}
    return r


if __name__ == "__main__":
    primary = score(PRIMARY)
    robust = score(ROBUST)
    ben = {}
    for c in (0.08, 0.09, 0.10, 0.11, 0.12):
        bw, _ = condition2(BIG, f=0.11, repair="weak", c=c)
        br, _ = condition2(BIG, f=0.11, repair="random_dose", c=c)
        ben[c] = bw - br
    cs = sorted(ben)
    cstar = None
    for c0, c1 in zip(cs, cs[1:]):
        if ben[c0] >= 0.03 > ben[c1]:
            cstar = c0 + (c1 - c0) * (ben[c0] - 0.03) / (ben[c0] - ben[c1])
    primary["L4"] = {"benefit_by_c": {str(c): ben[c] for c in cs},
                     "c_star": cstar,
                     "pass": bool(ben[0.09] >= 0.03 and ben[0.12] <= 0.03)}
    uni, _ = condition2(BIG, f=0.11)
    het, _ = condition2(BIG, f=0.11, hetero="hetero")
    hfl, _ = condition2(BIG, f=0.11, hetero="hetero_floor")
    primary["L5"] = {"uniform": uni, "hetero_diff": het - uni,
                     "hetero_floor_diff": hfl - uni,
                     "pass": bool(abs(het - uni) <= 0.01
                                  and abs(hfl - uni) <= 0.01)}
    out = {"primary_seeds": "40000-40047 (L4/L5 40000-40095)",
           "robust_seeds": "50000-50047",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims_primary": len(primary), "claims_robust": len(robust)}
    with open("results_v0.6.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j in sorted(res):
            print(f"  {j} {'PASS' if res[j]['pass'] else 'FAIL'}",
                  {k: (round(v, 3) if isinstance(v, float) else v)
                   for k, v in res[j].items()
                   if k not in ("curves", "arms", "alpha_inside_map")})
