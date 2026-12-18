<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.6.0 — 3/6 PASS primary, 1/4 robustness-scored. FAILs kept.

Fresh seeds 40000–40047 / 50000–50047 (L4/L5 96/arm). Full numbers in
results_v0.6.0.json. Tests now 13/13.

| Claim | Primary measured | Bar | Verdict |
|---|---|---|---|
| L1 weakness tradeoff | f50 beta_weak .2/.6/1.8 = 0.085/0.084/0.087; ceiling f.12 = 0.738/0.753/0.902 | f50 shift≥0.01 + ceiling≥0.05 | FAIL (ceiling clause holds +0.164; threshold clause misses) |
| L2 partial repair optimum | f.08: repair 0/.5/1 = 0.436/0.409/0.374; f.11: 0.744/0.816/0.866 | partial beats both at f.08 | FAIL |
| L3 need inside tanh | alpha3: d1 0.971 vs d0 0.894 (delay helps) | d1 ≤ d0−0.15 | FAIL |
| L4 antagonism c* | benefit c.08 +0.053 → c.12 +0.013, c*=0.098, 96/arm | benefit(.09)≥.03, (.12)≤.03 | PASS |
| L5 hetero equivalence | hetero −0.002, floor −0.000, 96/arm | both \|diff\|≤0.01 | PASS |
| L6 broadcast scaling | f50 G2/3/6 = 0.107/0.084/0.051; f50·G = 0.214/0.251/0.303 | ordering + product increasing | PASS |

## Corrected laws after v0.5+v0.6 (toy only)
1. **Weakness sets the ceiling, not the threshold.** f50≈0.084 almost
   independent of beta_weak; ceiling at f=0.12 rises 0.738→0.902 when weak
   sites are removed. Repair is monotonic: hurts below threshold
   (f=0.08: 0.436→0.374 full repair), helps above (f=0.11: 0.744→0.866).
   Crossover between f=0.08 and 0.11. No partial-repair optimum.
2. **Antagonism boundary c*≈0.098** replicated powered (v0.5 robust 0.097).
3. **Hetero pin gain is neutral**, not harmful (equivalence ±0.01, 96/arm);
   v0.4 J8 direction was unpaired-RNG noise. Uniform = hetero = floor.
4. **Broadcast scaling is mean-field oracle signature:** f50·G increases
   with G (0.214→0.303); threshold is set by G·f vs common-mode+majority
   field, disclosed leakage, not pure lattice nucleation.
5. **Need-delay law does not transplant in either placement:** outside tanh
   diverges; inside tanh delay helps at high gain (0.971 vs 0.894).
   Law-of-attraction α_c(delay) stays in its own system.

Classical toy only, metaphor only. No nature/DNA/brain/consciousness/
quantum/healing/attraction claim.
