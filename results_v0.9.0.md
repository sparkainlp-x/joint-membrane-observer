<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.9.0 — corrected laws (prereg_v0.9.0.md, frozen first)

Primary seeds 100000-100047: **10/10 PASS**. Robustness
110000-110047: **10/10 PASS**. Classical toy / metaphor only.
Old FAILs stay FAIL (incl. v0.8 N5); these are corrected claims
under new frozen bars on fresh seeds, per REVIEW_v0.8.0.md.

| Claim | Primary | Robustness | Verdict |
|---|---|---|---|
| P1 age hurts f=0.11 d0−d8 | 0.462−0.289 = **+0.173** (bar ≥0.08) | +0.172 | PASS |
| P2 f50 d0 → d8 | **0.116 → 0.142** (+0.026, bar ≥+0.015) | 0.117 → 0.142 | PASS |
| P3 ceiling f=0.22 d8 | **0.762** (d0 0.779; bars ≥0.65, ≥d0−0.08) | 0.759 | PASS |
| P4 extra diffusion antagonises age, d=4 m4−m1 | **−0.056** (bar ≤−0.02) | −0.051 | PASS |
| P5 age ordering f=0.11 | d0 0.462 ≥ d2 0.416 ≥ d12 0.217, diff +0.245 | +0.236 | PASS |
| P6 repair does not buy back f50 (d=8) | f50 none 0.142 → weak **0.136** (−0.006, bar ≥−0.01) | 0.142 → 0.136 | PASS |
| P7 repair raises aged ceiling f=0.22 d8 | 0.762 → **0.887** (+0.126, bar ≥0.03) | +0.124 | PASS |
| P8 static local − dynamic d8, f=0.11 | **+0.266** (bar ≥0.10) | +0.272 | PASS |
| P9 frozen poison f=0.22 d0−d30 | **+0.594** (bar ≥0.30) | +0.595 | PASS |
| P10 controls f=0.22 d8 | shuffled 0.189, wrong 0.000, order 0.946 | 0.176 / 0.000 / 0.947 | PASS |

SEs ≤0.006 throughout (in results_v0.9.0.json, with f50 curves).

## Honest reading

- **Age sets threshold, weakness sets ceiling — now in one system.**
  Eight steps of signal age raise f50 by +0.026 (0.116→0.142) and cut
  threshold crystallization by 0.173, ceiling barely moves
  (0.779→0.762). Weak repair under age buys back only 0.006 of that
  0.026 f50 cost (~a quarter) but raises the aged ceiling by +0.126
  (0.762→0.887). Repair is a ceiling tool, not a threshold refund.
- **N5 corrected:** extra diffusion (speed+dose, confound disclosed in
  REVIEW_v0.8.0.md) antagonises aged signal: m=4 vs m=1 at d=4 is
  −0.056 both seed sets. Speed and age both destroy spatial
  information; neither compensates the other.
- Timeless static labels beat aged state at threshold by +0.266
  (comparator dose/shape caveat kept); frozen signal remains poison
  (+0.594); controls null.
- Caveats kept: weak sites structural by construction; common-mode
  `-4*c*h` antagonistic oracle environment disclosed; static
  comparator not dose-matched; percentages this testbed only
  (32×32, 30 steps); toy/metaphor, no nature/brain/consciousness/
  healing claim.
- Next highest value: rewards/proxy join on the non-oracle system.
