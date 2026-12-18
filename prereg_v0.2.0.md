<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.2.0 — joint-membrane-observer (FROZEN before measuring v0.2)

Frozen after v0.1.0 measured 1/10 (kept, bars unmoved), before any v0.2 run.

## The one correction (mechanism from v0.1 diagnosis + prior measured law)

Self-knowing (pinned) units are EXEMPT from the consensus/majority term —
they are not pulled by neighbours — and pin gain k = 0.50.
Ground: v0.1.0 diagnosis (pinned unit equilibrates at x≈0.38·h under
majority pull, nothing nucleates) and intention-propulsion-membrane v0.5.0
("trusted = not pulled, not voted", anchors exempt, err 0.034, lock 1.000).

Everything else identical to prereg_v0.1.0.md: same system, same defaults,
same seeds (primary 1000–1023, robustness 5000–5023), same claims J1–J10
with the SAME frozen bars. No bar is lowered.

## Frozen claims (identical bars to v0.1.0)

- J1: observer identical; cryst(f=0) ≤ 0.05; cryst(f=0.22 scattered) ≥ 0.70.
- J2: f=0.11 scattered − clustered ≥ 0.15.
- J3: f=0.11 weak-repair − random-repair ≥ 0.08.
- J4: weak benefit(c=0.10) − benefit(c=0.25) ≥ 0.08 and benefit(c=0.25) ≤ 0.03.
- J5: ref=−h cryst ≤ 0.10, order ≥ 0.70; ref=h f=0.22 cryst ≥ 0.70.
- J6: shuffled ref f=0.22 cryst ≤ 0.20.
- J7: cryst(α=1.2,d=1) ≤ cryst(α=0.3,d=1) − 0.30 and
  cryst(α=1.2,d=0) ≥ cryst(α=0.3,d=0) − 0.10.
- J8: hetero k (mean 0.50, capped 0.9) − uniform k at f=0.11 ≥ 0.03.
- J9: superadditivity interaction at f=0.06 ≥ 0.05 (formula in v0.1 prereg).
- J10: f=0.11, sigma=0.06, cryst(rho=0) − cryst(rho=1) ≥ 0.05.

Honest limits identical to v0.1.0: classical toy, metaphor only, weak sites
structural by construction; novel content is interactions J4/J9 and the
anchor-exemption necessary condition. FAILs stay FAILs.
