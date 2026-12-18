<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.6.0 — joint-membrane-observer (FROZEN before measuring)

Frozen 2026-12-17 evening AST after v0.5.0 measured 4/8 primary (K1,K3,K6,K7
PASS; K2,K4,K5,K8 FAIL kept). Before any v0.6 run. Classical toy/metaphor
only. Fresh seeds primary 40000–40047, robustness 50000–50047 (48/arm;
L4/L5 96/arm primary 40000–40095). System = run2 + parameters beta_weak,
repair_frac (fraction of weak sites repaired, random subset via repair
stream), alpha_inside (need term inside tanh instead of outside).

## Frozen claims
- L1 Weakness trades threshold for ceiling: beta_weak in {0.2,0.6,1.8}
  (1.8 = no weak sites), f grid 0.05–0.12 step 0.01:
  f50(beta_weak=0.2) <= f50(1.8) - 0.01 AND
  cryst(f=0.12, beta_weak=1.8) >= cryst(f=0.12, beta_weak=0.2) + 0.05.
- L2 Partial repair optimum below threshold: repair_frac in {0,0.5,1.0}
  at f=0.08: cryst(0.5) >= cryst(0) + 0.02 AND cryst(0.5) >= cryst(1.0)
  + 0.02. (Report f=0.11 same arms, no bar.)
- L3 Need inside tanh restores delay law: alpha_inside=True,
  alpha in {0.5,1.0,2.0,3.0}, d in {0,1}, f=0.11:
  cryst(alpha=3.0,d=1) <= cryst(alpha=3.0,d=0) - 0.15.
  Report full map + mean_err (must stay bounded, no bar).
- L4 Antagonism crossing, powered fresh: benefit(c)=weak-random_dose,
  f=0.11, c in {0.08,0.09,0.10,0.11,0.12}, 96/arm:
  benefit(0.09) >= 0.03 AND benefit(0.12) <= 0.03. Report c* interpolation.
- L5 Hetero equivalence (negative law, powered): f=0.11, 96/arm:
  |hetero - uniform| <= 0.01 AND |hetero_floor - uniform| <= 0.01.
- L6 Broadcast scaling: G in {2,6} plus v0.5 G=3 reference re-measured on
  these seeds, f grid 0.03–0.12 step 0.01:
  f50(G=6) < f50(G=3) < f50(G=2) AND f50(G)*G strictly increasing in G
  (mean-field oracle signature, disclosed as such).

Robustness seeds re-score L1,L2,L3,L6; primary is verdict.
