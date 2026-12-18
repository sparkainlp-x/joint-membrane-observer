<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.7.0 — non-oracle broadcast (prereg_v0.7.0.md, frozen first)

Primary seeds 60000-60047: **7/7 PASS**. Robustness 70000-70047: **7/7 PASS**.
Tests 18/18. Local only, nothing pushed. Classical toy / metaphor only.

The oracle term `G*s*h` is gone. Pinned units emit only their own
reference value at their own site; the signal diffuses locally
(`b = neighbour_mean^8 (pin*ref)`, field `+= 3*b`, dose-matched to the
oracle in expectation). `h` is never an input to the broadcast.

| Claim | Primary | Robustness | Verdict |
|---|---|---|---|
| M1 local f=0.22 / f=0 | 0.784 / 0.000 | 0.788 / 0.000 | PASS |
| M2 f50 local (oracle same seeds) | 0.100 (0.083), cost +0.017 | 0.102 (0.083), cost +0.018 | PASS |
| M3 t=0→8 rise, t=8→64 fall (f=0.11) | +0.440, −0.183 | +0.425, −0.173 | PASS |
| M4 shuffled / wrong / wrong order (f=0.22) | 0.169 / 0.000 / 0.938 | 0.163 / 0.000 / 0.938 | PASS |
| M5 scattered − clustered_balanced (f=0.11) | 0.570 − 0.195 = +0.375 | +0.361 | PASS |
| M6 weak − random_dose (f=0.22) | 0.899 − 0.816 = +0.083 | +0.082 | PASS |
| M7 dynamic state broadcast (f=0.22) | 0.781 (local 0.784) | 0.783 (local 0.788) | PASS |

Local curve (primary): f 0.03→0.049, 0.05→0.131, 0.07→0.278, 0.09→0.432,
0.11→0.570, 0.14→0.673, 0.17→0.733, 0.22→0.784. Oracle on same seeds is
sharper and higher (0.09→0.624, 0.22→0.858): locality smooths the
threshold and lowers the ceiling, it does not delete the phenomenon.

Diffusion radius (f=0.11, primary): t=0→0.130, 1→0.458, 4→0.543,
8→0.570, 16→0.564, 64→0.387. Inverted-U as preregistered: one diffusion
step already carries most of the effect; over-diffusion averages the two
halves together and destroys the spatial information.

## Honest reading

- The join is **not** only mean-field leakage: with purely local,
  pinned-state communication the threshold survives at f50≈0.10 vs
  oracle 0.083 — locality costs about +0.017 of pinned fraction.
- Dynamic broadcast (pins clamp the signal to their current state, no
  reference label emitted) matches static reference broadcast within
  0.003-0.005. Communication of state suffices; labels are not needed.
- Caveats kept: weak sites structural by construction; common-mode field
  `-4*c*h` still uses `h` as an antagonistic environment (it works
  against crystallization, disclosed in prereg); percentages are this
  testbed only; toy/metaphor, no nature/brain/consciousness claim.
- Next highest value: rewards/proxy join on the non-oracle system, or
  finite-speed dynamic broadcast with delay (signal age vs threshold).
  Repo creation/push remains Jean's call.
