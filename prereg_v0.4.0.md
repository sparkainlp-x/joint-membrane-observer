<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.4.0 — joint-membrane-observer (FROZEN before measuring v0.4)

Frozen after v0.1.0/v0.2.0/v0.3.0 each measured 1/10, bars unmoved, before
any v0.4 run. Final version of this arc: whatever it measures stands.

## The correction (mechanism from v0.3 diagnosis)

Add self-knowing broadcast to the v0.3 bistable majority update:

    x <- tanh( beta_i * neighbour_mean(x)
             + pin_i * k_i * ref_i
             + G * s * h                       # broadcast, G = 3.0
             - 4c * h )
         + alpha * (h - x_delayed) + eta

where s = mean over ALL units of pin_i * ref_i * h_i (signed pinned
fraction: +f healthy ref, −f wrong ref, ≈0 shuffled ref). This is the
civilization/crystallize mechanism transplanted: knowing units act beyond
nearest neighbours, proportional to their signed fraction.

Everything else identical to prereg_v0.3.0.md (beta 1.8/0.6 weak, k=3.0,
hetero mean 3.0 cap 5.4, c default 0.05, J4 c=0.10/0.25, sigma 0.03,
J10 sigma 0.30, 32×32 torus, init −0.85h+0.10N, 30 steps, crystallized
|x−h|<0.20, primary seeds 1000–1023, robustness 5000–5023).

## Frozen claims (SAME bars as v0.1.0–v0.3.0)

- J1: observer identical; cryst(f=0) ≤ 0.05; cryst(f=0.22 scattered) ≥ 0.70.
- J2: f=0.11 scattered − clustered ≥ 0.15.
- J3: f=0.11 weak-repair − random-repair ≥ 0.08.
- J4: weak benefit(c=0.10) − benefit(c=0.25) ≥ 0.08 and benefit(c=0.25) ≤ 0.03.
- J5: ref=−h cryst ≤ 0.10, order ≥ 0.70; ref=h f=0.22 cryst ≥ 0.70.
- J6: shuffled ref f=0.22 cryst ≤ 0.20.
- J7: cryst(α=1.2,d=1) ≤ cryst(α=0.3,d=1) − 0.30 and
  cryst(α=1.2,d=0) ≥ cryst(α=0.3,d=0) − 0.10.
- J8: hetero k − uniform k at f=0.11 ≥ 0.03.
- J9: superadditivity interaction at f=0.06 ≥ 0.05 (v0.1 formula).
- J10: f=0.11, sigma=0.30, cryst(rho=0) − cryst(rho=1) ≥ 0.05.

Honest limits identical: classical toy, metaphor only, no nature/DNA/brain/
consciousness/quantum claim; weak sites structural by construction; novel
content = interactions J4/J9 + three necessary conditions measured across
v0.1–v0.3. FAILs stay FAILs.
