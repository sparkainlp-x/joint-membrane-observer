<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.3.0 — joint-membrane-observer (FROZEN before measuring v0.3)

Frozen after v0.1.0 (1/10) and v0.2.0 (1/10), bars unmoved, before any v0.3 run.

## The correction (mechanism from v0.2 diagnosis)

Replace linear consensus with a bistable majority (mean-field tanh) update —
the nonlinearity every crystallizing source law actually uses:

    x <- tanh( beta_i * neighbour_mean(x)          # majority repair
             + pin_i * k_i * ref_i                  # internal self-knowing
             - 4c * h )                             # common-mode wrong field
         + alpha * (h - x_delayed)                  # need forcing, delay d
         + field noise eta (rho-split, sigma below)

- beta_i = 1.8 normal; weak sites (20%) beta_i = 0.6 (weak coupling).
  Weak-repair: beta=1.8 at weak sites. Random-repair: same count random.
- pin field k = 3.0 (hetero J8: lognormal, mean 3.0, cap 5.4).
  Pinned units keep neighbour term (majority nonlinearity protects seeds;
  anchor exemption from v0.2 is superseded by saturation — tested by J1/J2).
- c default 0.05 (field 0.2); J4 uses c=0.10 (0.4) vs c=0.25 (1.0).
- Noise sigma = 0.03 default; J10 sigma = 0.30 (field-noise scale).
- Everything else identical: 32×32 torus, h two halves, init −0.85h+0.10N,
  30 steps, crystallized |x−h|<0.20, order mean|x|, defaults f=0.11
  scattered, alpha=0, rho=0.5; primary seeds 1000–1023, robustness
  5000–5023, 24 replicates/condition paired.

## Frozen claims (SAME bars as v0.1.0/v0.2.0)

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
content = interactions J4/J9 + the two necessary conditions measured in
v0.1/v0.2. FAILs stay FAILs; no further bar or parameter tuning after v0.3
within this version — a v0.4 would need its own preregistration.
