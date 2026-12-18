<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.5.0 — joint-membrane-observer (FROZEN before measuring)

Frozen 2026-12-17 evening AST, after REVIEW_v0.4.0.md, before any v0.5 run.
Old J1–J10 bars/results untouched. New claims K1–K8, bars fixed now.
FAILs stay FAILs. Classical toy / metaphor only, no nature/DNA/brain/
consciousness/quantum/healing/attraction claim.

## Corrected system (run2 in joint.py; v0.4 run() preserved bit-for-bit)
Broadcast mode only. Independent RNG substreams per component shared across
arms (true pairing). Repair arms: none / weak (beta 0.6→1.8 at weak sites) /
random_dose (same count of random units, each +1.2 beta = same total added
coupling) / random_old (v0.4 control, for confound size). Layouts: scattered /
clustered_corner (v0.4) / clustered_balanced (two blocks, one per h-half).
Broadcast gain G parameter (default 3.0; oracle mean-field, disclosed).
Hetero arms: hetero (v0.4 lognormal) / hetero_floor (k_i = k_pin*(0.75+0.25*u_i),
u normalized mean 1, so mean k = k_pin and every seed keeps >=0.75*k_pin). Defaults as v0.4: 32x32, init
-0.85h+0.10N, 30 steps, c=0.05, sigma=0.03, rho=0.5, k_pin=3.0,
crystallized |x-h|<0.20, plus mean_err reported.
Seeds: primary 20000–20047 (48/arm), robustness 30000–30047 (48/arm),
fresh, never used in v0.1–v0.4. K6 uses 96/arm (20000–20095).
f50 = linear interpolation of crystallized(f) crossing 0.50 on frozen grid.

## Frozen claims
- K1 Threshold map: f grid 0.05,0.06,...,0.12 (repair none):
  cryst(0.11)-cryst(0.06) >= 0.40 AND f50 in (0.06,0.11).
- K2 Weak repair lowers threshold: f50(weak) <= f50(none) - 0.01,
  same grid. (The interaction J9 missed below threshold.)
- K3 Dose-matched weak lever: at f=0.11, weak - random_dose >= 0.03.
  Also report weak - random_old (confound size, no bar).
- K4 Antagonism boundary: benefit(c)=weak-random_dose at f=0.11,
  c in {0.05,0.06,0.07,0.08,0.09,0.10}: benefit(0.05) >= 0.03 AND
  benefit(0.10) <= 0.03 AND benefit(0.05)-benefit(0.10) >= 0.03.
  Report crossing c* (benefit=0.03 interpolation), no bar on c* value.
- K5 Need corrected law: alpha grid {0,0.15,0.3,0.45,0.6,0.9,1.2}, d in {0,1},
  f=0.11: alpha_c(d) = first alpha with cryst < 0.35 (grid value, 1.35 if
  none). Claim alpha_c(1) < alpha_c(0). Report mean_err at alpha=1.2,d=0
  vs alpha=0 (overshoot check, no bar).
- K6 Error independence, powered: f=0.11, sigma=0.30, 96/arm:
  cryst(rho=0)-cryst(rho=1) >= 0.03.
- K7 Broadcast dependence (oracle ablation): f=0.22, G=0 cryst <= 0.45 AND
  f50(G=1.5) >= f50(G=3.0) + 0.02 (grid 0.05..0.16 step 0.01 for G=1.5).
- K8 Layout confound + hetero floor: (a) at f=0.11,
  scattered-clustered_balanced <= scattered-clustered_corner - 0.05;
  (b) hetero_floor - uniform >= -0.01 AND hetero - uniform <= 0.01
  (negative law: unfloored hetero does not help; floor rescues to parity).

Robustness: K1–K5,K7,K8 direction/bars re-scored on robustness seeds;
report both, primary is the verdict, robustness disagreement stated plainly.
SEs reported for every arm mean.
