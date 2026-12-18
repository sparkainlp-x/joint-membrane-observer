<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.8.0 — finite-speed / delayed dynamic broadcast (prereg_v0.8.0.md, frozen first)

Primary seeds 80000-80047: **7/8 PASS**. Robustness 90000-90047:
**7/8 PASS**. Same claim FAILs in both (N5). Classical toy / metaphor
only. `run4` delay=0 reproduces v0.7 dynamic exactly (regression test).

Pins clamp the broadcast signal to their state from `d` steps ago;
propagation speed `m` = neighbour-mean iterations per time step.
`h` is never an input to the broadcast.

| Claim | Primary | Robustness | Verdict |
|---|---|---|---|
| N1 age hurts at f=0.11, d0−d8 | 0.453−0.284 = **+0.168** (bar ≥0.05) | +0.176 | PASS |
| N2 f50 d0 → d8 | **0.117 → 0.142** (+0.025, bar ≥+0.02) | 0.116 → 0.142 | PASS |
| N3 ceiling f=0.22 d8 | **0.764** (d0 0.782; bars ≥0.60, ≥d0−0.15) | 0.765 | PASS |
| N4 age ordering f=0.11 | d0 0.453 ≥ d2 0.410 ≥ d12 0.220 | same shape | PASS |
| N5 speed compensates age, f=0.11 d=4 m4−m1 | 0.314−0.367 = **−0.053** (bar ≥+0.03) | −0.052 | **FAIL** |
| N6 controls f=0.22 d8 | shuffled 0.184, wrong 0.000, wrong order 0.947 | 0.177 / 0.000 / 0.947 | PASS |
| N7 static local − dynamic d8, f=0.11 | 0.550−0.284 = **+0.265** (bar ≥0.05) | +0.278 | PASS |
| N8 frozen signal f=0.22, d0−d30 | 0.782−0.185 = **+0.598** (bar ≥0.20) | +0.598 | PASS |

Delay sweep (primary, mean crystallized):
f=0.11: d 0→0.453, 1→0.431, 2→0.410, 4→0.367, 8→0.284, 12→0.220,
30→0.102. f=0.22: 0→0.782, 1→0.781, 2→0.781, 4→0.777, 8→0.764,
12→0.717, 30→0.185. SEs ≤0.006 throughout (in results_v0.8.0.json).

## Honest reading

- **Signal age is a threshold cost, not a ceiling cost.** Eight steps
  of age raise f50 by +0.025 (0.117→0.142) and cut threshold
  crystallization by 0.168, while the f=0.22 ceiling barely moves
  (0.782→0.764). Same shape as the v0.6 weakness law, inverted:
  weakness set the ceiling, age sets the threshold.
- **v0.7's dynamic≈static equivalence was ceiling-only.** At f=0.11
  even fresh dynamic (0.453) trails static local labels (0.550);
  aged dynamic (d=8, 0.284) trails by 0.265. State communication
  suffices at high carrier fraction; near threshold, timeless labels
  win and age compounds the gap.
- **N5 FAIL kept: faster propagation does not compensate age — it
  hurts** (m=4 vs m=1 at d=4: −0.053). Consistent with v0.7's
  over-diffusion inverted-U: spreading an aged signal faster averages
  the two halves together sooner. Speed and age are not substitutes;
  both destroy spatial information, by different routes.
- Frozen signal (d=30, pins emit their initial wrong state all run)
  is poison even at f=0.22: 0.185 vs 0.782. A carrier broadcasting
  who it was, not who it is, blocks the village it meant to heal —
  metaphor only.
- Caveats kept: weak sites structural by construction; common-mode
  field `-4*c*h` still uses `h` as an antagonistic environment
  (disclosed); percentages are this testbed only (32×32, 30 steps);
  toy/metaphor, no nature/brain/consciousness/healing claim.
- Next highest value: rewards/proxy join on the non-oracle system
  (v0.7's other suggestion), or age×weak-repair interaction — does
  repairing weak sites buy back the f50 that age took? Push is Jean's
  call via parent.
