<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.7.0 — joint-membrane-observer (FROZEN before measuring)

Frozen 2026-12-17 evening AST, after v0.6.0 (3/6) and REVIEW_v0.4.0 named
the oracle broadcast `G*s*h` as the main leakage: it injects the healthy
pattern `h` at every site, including sites no pinned unit has reached.
This version removes that term. Before any v0.7 run. Classical toy /
metaphor only; no claim about nature, DNA, brains, consciousness, quantum
mechanics, or healing. Fresh seeds primary 60000-60047, robustness
70000-70047 (48/arm). Nothing pushed; repo creation/push is Jean's call.

## System change (only the broadcast term; everything else = run2)

- `local` (default): static pinned-signal diffusion. `b0 = pin * ref`
  (a pinned unit emits only its own reference value, at its own site),
  `b = neighbour_mean` iterated `t=8` times, field `+= G * b`, `G=3`.
  Dose-matched to the oracle in expectation: `E[b] ~= f*h` locally, as
  `s*h ~= f*h` was, but `b` is a noisy local estimate built without `h`.
  `h` enters only where it already did in run2: pin reference values,
  the antagonistic common-mode field `-4*c*h`, and scoring.
- `dynamic`: pinned-state communication. Signal `u` starts 0; each step
  `u = neighbour_mean(u)`, then `u[pin] = x[pin]` (pins clamp the signal
  to their current state, not their reference label); field
  `+= G * mean(pin) * u`.
- `oracle`: run2 term `G*s*h`, re-measured on these seeds as reference.
- `none`: no broadcast.

## Frozen claims (primary seeds are the verdict; robustness re-scores)

- M1 Threshold phenomenon survives without the oracle:
  cryst(local, f=0.22) >= 0.70 AND cryst(local, f=0) <= 0.05.
- M2 A local threshold exists and its cost is bounded: on grid
  f in {0.03,0.05,0.07,0.09,0.11,0.14,0.17,0.22}, f50(local) exists and
  f50(local) <= 0.17. Report f50(oracle) on same seeds/grid and the
  locality cost f50(local) - f50(oracle), no bar on the cost.
- M3 Diffusion radius has an optimum (inverted-U): at f=0.11,
  cryst(t=8) >= cryst(t=0) + 0.15 AND cryst(t=64) <= cryst(t=8) - 0.15.
  (t=64 approaches the global mean of pin*ref, which cancels between
  the two halves: over-diffusion destroys the spatial information.)
  Report t in {0,1,4,8,16,64}, no other bars.
- M4 Controls stay null under local broadcast, f=0.22:
  cryst(ref=shuffled) <= 0.20 AND cryst(ref=wrong) <= 0.10 AND
  order(ref=wrong) >= 0.70.
- M5 Layout matters locally: at f=0.11,
  cryst(scattered) - cryst(clustered_balanced) >= 0.15.
- M6 Weak-site lever survives under local broadcast: at f=0.22,
  cryst(repair=weak) - cryst(repair=random_dose) >= 0.03.
- M7 State communication, not just labels: cryst(dynamic, f=0.22) >= 0.60
  AND cryst(dynamic, f=0.22) >= cryst(local, f=0.22) - 0.15.
