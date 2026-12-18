<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.8.0 — joint-membrane-observer (FROZEN before measuring)

Frozen 2026-12-17 evening AST, after v0.7.0 (7/7 primary + 7/7
robustness). Jean: "Forget game do a suggestion." Chosen suggestion:
finite-speed / delayed dynamic broadcast, because it directly falsifies
v0.7's strongest reading — dynamic pinned-state broadcast ≈ static
local broadcast (0.781 vs 0.784 at f=0.22) — by asking whether that
equivalence survives signal age. Rewards/proxy join is second, later.
Before any v0.8 run. Classical toy / metaphor only; no claim about
nature, DNA, brains, consciousness, quantum mechanics, or healing.
Fresh seeds primary 80000-80047, robustness 90000-90047 (48/arm).
Old bars (v0.1-v0.7) are not moved; old FAILs stay FAIL.

## System change (only signal age / propagation speed; rest = run3)

`run4` = run3 setup/pairing, dynamic broadcast with two knobs:

- `delay=d`: pins clamp the broadcast signal `u` to their state from
  `d` steps ago, `u[pin] = x_{t-d}[pin]` (initial state for t<d).
  d=0 must reproduce run3 dynamic exactly (regression test).
  d>=30 means pins emit their initial (wrong-pattern) state all run.
- `diffuse_steps=m`: `u = neighbour_mean^m(u)` per time step before
  clamping (propagation speed; m=1 is v0.7). Field `+= G*mean(pin)*u`,
  G=3, as v0.7. `h` is never an input to the broadcast; it enters only
  via pin reference values, antagonistic common-mode `-4*c*h`, scoring.

Static comparator is run3 `broadcast="local"` (timeless labels) on the
same seeds. Delay sweep d in {0,1,2,4,8,12,30}; f grid for f50:
{0.03,0.05,0.07,0.09,0.11,0.14,0.17,0.22} (same grid as v0.7).

## Frozen claims (primary seeds are the verdict; robustness re-scores)

- N1 Signal age hurts at threshold: at f=0.11, m=1,
  cryst(d=0) - cryst(d=8) >= 0.05.
- N2 Delay raises the threshold: f50(d=8) exists on the grid and
  f50(d=8) >= f50(d=0) + 0.02. (If either f50 is undefined on the
  grid, N2 FAILs as frozen.)
- N3 Ceiling resilience: at f=0.22, cryst(d=8) >= 0.60 AND
  cryst(d=8) >= cryst(d=0) - 0.15. (Delay costs threshold more than
  ceiling, mirroring the v0.6 weakness law in reverse.)
- N4 Age ordering at f=0.11: cryst(d=0) >= cryst(d=2) - 0.02 AND
  cryst(d=2) >= cryst(d=12) - 0.02 AND cryst(d=0) - cryst(d=12) >= 0.08.
- N5 Propagation speed compensates age: at f=0.11, d=4,
  cryst(m=4) >= cryst(m=1) + 0.03. (Diffusion x delay interaction:
  faster spread offsets older signal.)
- N6 Controls stay null under delayed broadcast, f=0.22, d=8:
  cryst(ref=shuffled) <= 0.20 AND cryst(ref=wrong) <= 0.10 AND
  order(ref=wrong) >= 0.70.
- N7 Timeless labels beat aged state at threshold: at f=0.11,
  cryst(static local) - cryst(dynamic d=8) >= 0.05.
- N8 Frozen signal is poison: at f=0.22, d=30 (pins emit initial
  wrong state all run), cryst(d=30) <= cryst(d=0) - 0.20.

Report means +/- SE for every arm, full delay sweep and f50 curves,
no other bars. FAILs kept; corrected laws only under a new frozen
preregistration with fresh seeds.
