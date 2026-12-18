# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score frozen prereg_v0.5.0.md claims K1-K8. Bars not moved here."""
import json
import numpy as np
from joint import run2, condition2

PRIMARY = list(range(20000, 20048))
ROBUST = list(range(30000, 30048))
K6SEEDS = list(range(20000, 20096))


def f50(grid, vals):
    for (f0, v0), (f1, v1) in zip(zip(grid, vals), zip(grid[1:], vals[1:])):
        if v0 < 0.50 <= v1:
            return f0 + (f1 - f0) * (0.50 - v0) / (v1 - v0)
    return None


def curve(seeds, grid, **kw):
    out = {}
    for f in grid:
        m, se = condition2(seeds, f=f, **kw)
        out[round(f, 3)] = {"mean": m, "se": se}
    return out


def score(seeds):
    r = {}
    grid = [round(0.05 + 0.01 * i, 2) for i in range(8)]  # .05-.12
    none_c = curve(seeds, grid)
    weak_c = curve(seeds, grid, repair="weak")
    f50_none = f50(grid, [none_c[f]["mean"] for f in grid])
    f50_weak = f50(grid, [weak_c[f]["mean"] for f in grid])
    r["K1"] = {"curve_none": none_c, "f50_none": f50_none,
               "rise_06_11": none_c[0.11]["mean"] - none_c[0.06]["mean"],
               "pass": bool(none_c[0.11]["mean"] - none_c[0.06]["mean"] >= 0.40
                            and f50_none is not None and 0.06 < f50_none < 0.11)}
    r["K2"] = {"curve_weak": weak_c, "f50_weak": f50_weak,
               "f50_none": f50_none,
               "shift": (None if None in (f50_none, f50_weak)
                         else f50_none - f50_weak),
               "pass": bool(None not in (f50_none, f50_weak)
                            and f50_weak <= f50_none - 0.01)}
    w, wse = condition2(seeds, f=0.11, repair="weak")
    rd, rdse = condition2(seeds, f=0.11, repair="random_dose")
    ro, rose = condition2(seeds, f=0.11, repair="random_old")
    r["K3"] = {"weak": w, "weak_se": wse, "random_dose": rd,
               "random_dose_se": rdse, "random_old": ro,
               "diff_dose_matched": w - rd, "diff_old_control": w - ro,
               "pass": bool(w - rd >= 0.03)}
    ben = {}
    for c in (0.05, 0.06, 0.07, 0.08, 0.09, 0.10):
        bw, _ = condition2(seeds, f=0.11, repair="weak", c=c)
        br, _ = condition2(seeds, f=0.11, repair="random_dose", c=c)
        ben[c] = bw - br
    cs = sorted(ben)
    cstar = None
    for c0, c1 in zip(cs, cs[1:]):
        if ben[c0] >= 0.03 > ben[c1]:
            cstar = c0 + (c1 - c0) * (ben[c0] - 0.03) / (ben[c0] - ben[c1])
    r["K4"] = {"benefit_by_c": {str(c): ben[c] for c in cs}, "c_star": cstar,
               "pass": bool(ben[0.05] >= 0.03 and ben[0.10] <= 0.03
                            and ben[0.05] - ben[0.10] >= 0.03)}
    alphas = [0, 0.15, 0.3, 0.45, 0.6, 0.9, 1.2]
    ac, amap = {}, {}
    for d in (0, 1):
        vals = []
        for a in alphas:
            m, se = condition2(seeds, f=0.11, alpha=a, delay=d)
            vals.append(m)
            amap[f"a{a}_d{d}"] = {"mean": m, "se": se}
        below = [a for a, v in zip(alphas, vals) if v < 0.35]
        ac[d] = below[0] if below else 1.35
    err12 = float(np.mean([run2(s, f=0.11, alpha=1.2, delay=0)["mean_err"]
                           for s in seeds]))
    err0 = float(np.mean([run2(s, f=0.11, alpha=0)["mean_err"]
                          for s in seeds]))
    r["K5"] = {"alpha_map": amap, "alpha_c_d0": ac[0], "alpha_c_d1": ac[1],
               "mean_err_a1.2_d0": err12, "mean_err_a0": err0,
               "pass": bool(ac[1] < ac[0])}
    g0, g0se = condition2(seeds, f=0.22, G=0.0)
    grid15 = [round(0.05 + 0.01 * i, 2) for i in range(12)]  # .05-.16
    c15 = curve(seeds, grid15, G=1.5)
    f50_15 = f50(grid15, [c15[f]["mean"] for f in grid15])
    r["K7"] = {"G0_f22": g0, "G0_se": g0se, "curve_G1.5": c15,
               "f50_G1.5": f50_15, "f50_G3": f50_none,
               "pass": bool(g0 <= 0.45 and f50_15 is not None
                            and f50_none is not None
                            and f50_15 >= f50_none + 0.02)}
    scat, _ = condition2(seeds, f=0.11, layout="scattered")
    corner, _ = condition2(seeds, f=0.11, layout="clustered_corner")
    bal, _ = condition2(seeds, f=0.11, layout="clustered_balanced")
    het, _ = condition2(seeds, f=0.11, hetero="hetero")
    hfl, _ = condition2(seeds, f=0.11, hetero="hetero_floor")
    r["K8"] = {"scattered": scat, "clustered_corner": corner,
               "clustered_balanced": bal,
               "gap_corner": scat - corner, "gap_balanced": scat - bal,
               "hetero_diff": het - scat, "hetero_floor_diff": hfl - scat,
               "pass": bool(scat - bal <= scat - corner - 0.05
                            and hfl - scat >= -0.01 and het - scat <= 0.01)}
    return r


if __name__ == "__main__":
    primary = score(PRIMARY)
    robust = score(ROBUST)
    rho0, rho0se = condition2(K6SEEDS, f=0.11, sigma=0.30, rho=0.0)
    rho1, rho1se = condition2(K6SEEDS, f=0.11, sigma=0.30, rho=1.0)
    primary["K6"] = {"rho0": rho0, "rho0_se": rho0se, "rho1": rho1,
                     "rho1_se": rho1se, "diff": rho0 - rho1,
                     "pass": bool(rho0 - rho1 >= 0.03)}
    out = {"primary_seeds": "20000-20047 (K6 20000-20095)",
           "robust_seeds": "30000-30047",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims_primary": len(primary), "claims_robust": len(robust)}
    with open("results_v0.5.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j in sorted(res):
            v = res[j]
            nums = " ".join(f"{k}={x:.3f}" for k, x in v.items()
                            if isinstance(x, float))
            print(f"  {j} {'PASS' if v['pass'] else 'FAIL'}  {nums}")
