<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.9.0 — corrected laws (FROZEN before measuring)

Frozen 2026-12-17 evening AST, after independent REVIEW_v0.8.0.md.
Jean: "Review and push until all pass." All-pass means corrected claims
the evidence supports, frozen here before any v0.9 run, tested on fresh
seeds; old bars (v0.1-v0.8) never moved, old FAILs (incl. N5) stay FAIL.
Classical toy / metaphor only; no claim about nature, DNA, brains,
consciousness, quantum mechanics, or healing.
Fresh seeds primary 100000-100047, robustness 110000-110047 (48/arm).
System = run4 unchanged (delay, diffuse_steps, repair knobs as v0.8).
f grid for f50: {0.03,0.05,0.07,0.09,0.11,0.14,0.17,0.22}.

## Frozen corrected claims (both seed sets must pass every claim)

- P1 Age hurts at threshold: f=0.11, cryst(d=0) - cryst(d=8) >= 0.08.
- P2 Age raises threshold: f50(d=8) >= f50(d=0) + 0.015 (undefined
  f50 = FAIL as frozen).
- P3 Ceiling resilient: f=0.22, cryst(d=8) >= 0.65 AND
  cryst(d=8) >= cryst(d=0) - 0.08.
- P4 N5 corrected — extra diffusion antagonises age (speed+dose
  confound disclosed in review): f=0.11, d=4,
  cryst(m=4) - cryst(m=1) <= -0.02.
- P5 Age ordering: f=0.11, cryst(d=0) >= cryst(d=2) - 0.02 AND
  cryst(d=2) >= cryst(d=12) - 0.02 AND cryst(d=0) - cryst(d=12) >= 0.10.
- P6 Age x weak-repair — repair does NOT buy back threshold
  (v0.6 weakness law applied to age): f50(d=8, repair="weak") >=
  f50(d=8, repair="none") - 0.01 (undefined f50 = FAIL).
- P7 Age x weak-repair — repair raises aged ceiling: f=0.22, d=8,
  cryst(repair="weak") - cryst(repair="none") >= 0.03.
- P8 Timeless labels beat aged state: f=0.11,
  cryst(static local, run3) - cryst(dynamic d=8) >= 0.10.
  (Comparator dose/shape caveat: REVIEW_v0.8.0.md item 2.)
- P9 Frozen signal is poison: f=0.22,
  cryst(d=0) - cryst(d=30) >= 0.30.
- P10 Controls null under aged broadcast, f=0.22, d=8:
  cryst(shuffled) <= 0.20 AND cryst(wrong) <= 0.10 AND
  order(wrong) >= 0.80.

Report means +/- SE every arm, curves in JSON, no other bars.
FAILs kept; any further correction only under a new frozen
preregistration (v0.10.0) with fresh seeds.
