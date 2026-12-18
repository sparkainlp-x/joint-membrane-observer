# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Score the frozen prereg_v0.1.0.md claims J1-J10. Bars are not moved here."""
import json
import numpy as np
from joint import run, condition

PRIMARY = list(range(1000, 1024))
ROBUST = list(range(5000, 5024))


def score(seeds):
    r = {}
    # J1
    same = all(np.array_equal(run(s, observer=True)["x"], run(s)["x"])
               for s in seeds[:4])
    f0, _ = condition(seeds, f=0.0)
    f22, _ = condition(seeds, f=0.22)
    r["J1"] = {"observer_identical": bool(same), "f0": f0, "f22": f22,
               "pass": bool(same and f0 <= 0.05 and f22 >= 0.70)}
    # J2
    scat, _ = condition(seeds, f=0.11, layout="scattered")
    clus, _ = condition(seeds, f=0.11, layout="clustered")
    r["J2"] = {"scattered": scat, "clustered": clus, "diff": scat - clus,
               "pass": bool(scat - clus >= 0.15)}
    # J3
    weak, _ = condition(seeds, f=0.11, repair="weak")
    rand, _ = condition(seeds, f=0.11, repair="random")
    r["J3"] = {"weak": weak, "random": rand, "diff": weak - rand,
               "pass": bool(weak - rand >= 0.08)}
    # J4
    ben = {}
    for c in (0.10, 0.25):
        w, _ = condition(seeds, f=0.11, repair="weak", c=c)
        q, _ = condition(seeds, f=0.11, repair="random", c=c)
        ben[c] = w - q
    r["J4"] = {"benefit_c010": ben[0.10], "benefit_c025": ben[0.25],
               "diff": ben[0.10] - ben[0.25],
               "pass": bool(ben[0.10] - ben[0.25] >= 0.08 and ben[0.25] <= 0.03)}
    # J5
    wrong = [run(s, f=0.22, ref_mode="wrong") for s in seeds]
    wc = float(np.mean([w["crystallized"] for w in wrong]))
    wo = float(np.mean([w["order"] for w in wrong]))
    r["J5"] = {"wrong_cryst": wc, "wrong_order": wo, "healthy_cryst": f22,
               "pass": bool(wc <= 0.10 and wo >= 0.70 and f22 >= 0.70)}
    # J6
    shuf, _ = condition(seeds, f=0.22, ref_mode="shuffled")
    r["J6"] = {"shuffled": shuf, "pass": bool(shuf <= 0.20)}
    # J7
    a12d1, _ = condition(seeds, alpha=1.2, delay=1)
    a03d1, _ = condition(seeds, alpha=0.3, delay=1)
    a12d0, _ = condition(seeds, alpha=1.2, delay=0)
    a03d0, _ = condition(seeds, alpha=0.3, delay=0)
    r["J7"] = {"a1.2_d1": a12d1, "a0.3_d1": a03d1, "a1.2_d0": a12d0,
               "a0.3_d0": a03d0,
               "pass": bool(a12d1 <= a03d1 - 0.30 and a12d0 >= a03d0 - 0.10)}
    # J8
    het, _ = condition(seeds, f=0.11, hetero_k=True)
    r["J8"] = {"hetero": het, "uniform": scat, "diff": het - scat,
               "pass": bool(het - scat >= 0.03)}
    # J9
    base, _ = condition(seeds, f=0.0, repair="none")
    f_only, _ = condition(seeds, f=0.06, repair="none")
    rep_only, _ = condition(seeds, f=0.0, repair="weak")
    both, _ = condition(seeds, f=0.06, repair="weak")
    inter = (both - base) - ((f_only - base) + (rep_only - base))
    r["J9"] = {"baseline": base, "f_only": f_only, "repair_only": rep_only,
               "both": both, "interaction": inter,
               "pass": bool(inter >= 0.05)}
    # J10
    rho0, _ = condition(seeds, f=0.11, rho=0.0, sigma=0.06)
    rho1, _ = condition(seeds, f=0.11, rho=1.0, sigma=0.06)
    r["J10"] = {"rho0": rho0, "rho1": rho1, "diff": rho0 - rho1,
                "pass": bool(rho0 - rho1 >= 0.05)}
    return r


if __name__ == "__main__":
    primary = score(PRIMARY)
    robust = score(ROBUST)
    out = {"primary_seeds": "1000-1023", "robust_seeds": "5000-5023",
           "primary": primary, "robustness": robust,
           "primary_pass": sum(v["pass"] for v in primary.values()),
           "robust_pass": sum(v["pass"] for v in robust.values()),
           "claims": len(primary)}
    with open("results_v0.1.0.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name, res in (("PRIMARY", primary), ("ROBUSTNESS", robust)):
        print(name, f"{sum(v['pass'] for v in res.values())}/{len(res)} PASS")
        for j, v in res.items():
            nums = " ".join(f"{k}={x:.3f}" for k, x in v.items()
                            if isinstance(x, float))
            print(f"  {j} {'PASS' if v['pass'] else 'FAIL'}  {nums}")
