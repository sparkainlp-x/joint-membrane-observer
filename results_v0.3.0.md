<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.3.0 — 1/10 PASS (primary), 1/10 robustness. FAILs kept.

Bistable tanh majority, same frozen bars (prereg_v0.3.0.md). Full numbers in
results_v0.3.0.json.

Measured: f=0.22 scattered crystallized 0.365 (bar 0.70); scattered−clustered
+0.021 (bar 0.15); weak−random repair +0.013 (bar 0.08); J4 diff +0.008;
wrong-reference order 0.886 / cryst 0.000 but healthy arm under bar;
shuffled null PASS 0.117; need delay gap 0.663 (α1.2/d1 0.007 vs α0.3/d1
0.670) but α1.2/d0 = 0.000 overshoots the crystallization band, failing
J7's second clause; hetero-k diff −0.035 (uniform wins, third version in a
row); J9 interaction +0.004; J10 reversed: common-mode noise HELPS
(rho1 0.104 > rho0 0.079; robustness 0.137 > 0.081).

## Diagnosis (measured)

Bistability alone does not nucleate from scattered singletons on a lattice:
an isolated seed's neighbours sit at a stable island equilibrium, and a flat
cluster front is pinned by the common-mode field. The source systems that
crystallize at 22% (civilization) or by scattered dose (crystallize-
convergence) are not pure lattice-front systems — self-knowing there acts
beyond nearest neighbours. **Third necessary condition: self-knowing must
broadcast (global coupling proportional to the signed pinned fraction), or
seeds stay islands.** Also measured across versions: heterogeneous pin gain
consistently hurts (symmetry breaking in gain is the wrong symmetry here —
seeds must all exceed threshold), and common-mode noise ignites rather than
blocks in the bistable join (J10 direction falsified).

Corrected construct: prereg_v0.4.0.md (broadcast term, same bars, final
version of this arc — no parameter tuning after it).
