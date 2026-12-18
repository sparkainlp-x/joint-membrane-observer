<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.4.0 — 6/10 PASS primary, 5/10 robustness. FAILs kept.

Broadcast join (prereg_v0.4.0.md, same bars as v0.1–v0.3). Primary seeds
1000–1023, robustness 5000–5023, 24 replicates/condition. Full numbers in
results_v0.4.0.json.

| Claim | Primary measured | Bar | Verdict |
|---|---|---|---|
| J1 observer/triad | observer identical ✓; f=0: 0.000; f=0.22: 0.859 | f22 ≥ 0.70 | PASS |
| J2 scattered>clustered | 0.745 vs 0.308, diff +0.437 | ≥ 0.15 | PASS |
| J3 weak>random repair | 0.880 vs 0.774, diff +0.106 | ≥ 0.08 | PASS |
| J4 common-mode antagonism | benefit c=0.10: +0.011; c=0.25: −0.011; diff +0.022 | diff ≥ 0.08 | FAIL |
| J5 wrong reference | wrong cryst 0.000, order 0.971; healthy 0.859 | as frozen | PASS |
| J6 shuffled null | 0.118 | ≤ 0.20 | PASS |
| J7 need delay×gain | α1.2/d1 0.010 vs α0.3/d1 0.767 (gap 0.757 ✓); α1.2/d0 0.000 vs α0.3/d0 0.769 | both clauses | FAIL |
| J8 hetero k | diff −0.017 | ≥ 0.03 | FAIL |
| J9 superadditivity | f=0.06 only 0.147, repair only 0.000, both 0.141, interaction −0.005 | ≥ 0.05 | FAIL |
| J10 error independence | rho0−rho1 = +0.062 primary, +0.019 robustness | ≥ 0.05 | PASS primary / FAIL robustness |

## What the join measured (interaction content)

1. **Three necessary conditions, each measured by a 1/10 version:**
   anchor protection from majority pull (v0.1), bistable/threshold update
   (v0.2: linear consensus crystallizes exactly the pinned fraction),
   self-knowing broadcast beyond nearest neighbours (v0.3: seeds stay
   islands). With all three, the same frozen bars go 1/10 → 6/10.
2. **Sharp broadcast threshold between f=0.06 and f=0.11:** at f=0.06
   crystallized 0.147 and weak-repair adds nothing (both 0.141, J9
   interaction −0.005 — superadditivity falsified below threshold); at
   f=0.11 crystallized 0.745 and weak-repair adds +0.106. Weak-site lever
   exists only above the self-knowing threshold — an interaction no single
   law states.
3. **Common-mode antagonism is earlier than preregistered:** weak benefit
   already collapses from +0.106 (c=0.05) to +0.011 (c=0.10) to −0.011
   (c=0.25). Direction as predicted, frozen contrast (c=0.10 vs 0.25)
   misses its bar — J4 FAIL stands; the boundary is between c=0.05 and 0.10.
4. **Need law transplants only halfway:** delay×gain destruction is huge
   (gap 0.757) but strong need without delay overshoots the crystallization
   band entirely (α1.2/d0 = 0.000) — in the joint system there is no
   "strong need, no delay, still arrives" regime at α=1.2.
5. **Symmetry breaking in pin gain hurts in every version**
   (−0.035, −0.017, robustness −0.016): seeds must all exceed threshold;
   uniform gain is the right symmetry here. J8 falsified, kept.
6. **Error independence is borderline in the join** (+0.062 primary,
   +0.019 robustness; reversed in v0.3): common-mode noise both blocks
   repair and ignites nucleation; net sign is regime-dependent.

Observer external = exactly nothing (identical trajectory, all versions).
Wrong reference = perfectly ordered perfectly wrong (order 0.971,
crystallized 0.000). Shuffled reference null holds (0.118).

Classical toy only, metaphor only. No claim about nature, DNA, brains,
consciousness, quantum mechanics, healing, or real law of attraction.
