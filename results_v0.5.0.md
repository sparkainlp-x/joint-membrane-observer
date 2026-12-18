<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.5.0 — 4/8 PASS primary, 4/7 robustness. FAILs kept.

Corrected system (REVIEW_v0.4.0.md fixes: dose-matched repair control,
independent RNG substreams, sign-balanced clustered, explicit G).
Fresh seeds 20000–20047 primary / 30000–30047 robustness, 48/arm
(K6 96/arm). Full numbers + SEs in results_v0.5.0.json.

| Claim | Primary measured | Bar | Verdict |
|---|---|---|---|
| K1 threshold map | f50=0.084, rise f.06→.11 +0.603 (0.139→0.742) | rise≥0.40, f50∈(.06,.11) | PASS |
| K2 weak lowers f50 | f50 weak 0.087 vs none 0.084, shift −0.003 | shift≥+0.01 | FAIL |
| K3 dose-matched lever | weak 0.866 − random_dose 0.765 = +0.101 (old control +0.093) | ≥0.03 | PASS |
| K4 antagonism | benefit c.05 +0.101 → c.10 +0.033, monotone | benefit(.10)≤0.03 | FAIL primary / PASS robust (c*=0.097) |
| K5 need α_c | α_c(d0)=α_c(d1)=0.9 grid; delay HELPS at α=0.6 (0.809 vs 0.575); mean_err α1.2/d0 = 484 (divergent overshoot) | α_c(d1)<α_c(d0) | FAIL |
| K6 error independence | rho0−rho1 = +0.042, 96/arm, sigma 0.30 | ≥0.03 | PASS |
| K7 broadcast ablation | G=0,f.22: 0.371; f50 G1.5=0.127 vs G3=0.084 | as frozen | PASS |
| K8 layout/hetero | gap corner 0.442, balanced 0.410; hetero −0.002, floor 0.000 | gap shrink≥0.05 + hetero clauses | FAIL (layout clause; hetero clauses hold) |

## What v0.5 measured
1. **Threshold is real and sharp under corrected controls:** f50≈0.084,
   crystallized 0.139 (f=0.06) → 0.742 (f=0.11). Robustness f50=0.083.
2. **Weak repair does NOT lower the threshold** (K2 FAIL, both seed sets):
   it raises the ceiling (f=0.11: 0.742→0.866; f=0.12: 0.748→0.901) while
   slightly lowering the mid-curve. Threshold/ceiling tradeoff, tested v0.6.
3. **Weak targeting survives dose matching:** +0.101 dose-matched vs +0.093
   old control — v0.4 J3 was not a dose artifact, though control was flawed.
4. **Antagonism boundary c*≈0.097–0.10:** benefit decays monotonically
   +0.101 (c=0.05) → +0.033 (c=0.10); primary misses ≤0.03 bar by 0.003.
5. **Need law does not transplant as frozen:** α outside tanh diverges
   (mean_err 484); delay helps mid-gain. J7/K5 FAILs stand.
6. **Hetero-k "hurts" was mostly RNG noise:** paired streams give −0.002
   (was −0.017 unpaired). Layout confound is small (balanced gap 0.410
   vs corner 0.442): scattered advantage is real.
7. **Broadcast is load-bearing and oracle:** G=0 caps at 0.371 even f=0.22;
   halving G shifts f50 0.084→0.127. Disclosed mean-field leakage.

Classical toy only, metaphor only. No nature/DNA/brain/consciousness/
quantum/healing/attraction claim.
