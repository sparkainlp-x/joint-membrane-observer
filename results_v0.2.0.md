<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.2.0 — 1/10 PASS (primary), 1/10 robustness. FAILs kept.

Anchor-exempt, k=0.50, same frozen bars (prereg_v0.2.0.md). Full numbers in
results_v0.2.0.json.

Headline measured: crystallized ≈ f exactly (f=0.22 → 0.157 after weak-site
lag; f=0.11 → 0.075; f=0.06 → 0.042; clustered = scattered 0.074 vs 0.075;
weak-repair − random-repair = −0.005; interaction J9 = 0.000; hetero-k
diff = −0.018; J7 delay gap 0.158 < 0.30 bar; J6 shuffled null PASS 0.076).

## Diagnosis (measured)

Linear consensus cannot nucleate. Diffusion averages: a pinned island raises
its neighbours' equilibrium only to x≈−0.57·h, far below the crystallization
threshold, so the front never propagates and crystallized fraction is just
the pinned fraction itself. Every source law that crystallizes does so
through a nonlinearity — discrete majority sign (membrane-collision),
threshold ignition (crystallize-convergence), triad saturation
(civilization). Joining them into a linear system deletes the very mechanism
that makes them work. **Second necessary condition: the joint update must be
bistable/thresholded, or self-knowing stays a private island.**

Corrected construct: prereg_v0.3.0.md (mean-field majority/tanh update,
same bars).
