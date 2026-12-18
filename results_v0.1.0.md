<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.1.0 — 1/10 PASS (primary), 1/10 robustness. FAILs kept.

Measured 2026-12-17 against frozen prereg_v0.1.0.md, seeds 1000–1023
primary / 5000–5023 robustness, 24 replicates/condition. Full numbers in
results_v0.1.0.json.

| Claim | Primary measured | Bar | Verdict |
|---|---|---|---|
| J1 observer/triad | observer identical ✓; f=0: 0.000; f=0.22: 0.001 | f22 ≥ 0.70 | FAIL |
| J2 scattered>clustered | 0.001 vs 0.006, diff −0.005 | ≥ 0.15 | FAIL |
| J3 weak>random repair | 0.000 vs 0.000 | ≥ 0.08 | FAIL |
| J4 common-mode antagonism | benefit 0.000 at c=0.10 and c=0.25 | diff ≥ 0.08 | FAIL |
| J5 wrong reference | wrong cryst 0.000, order 0.939; healthy 0.001 | healthy ≥ 0.70 | FAIL |
| J6 shuffled null | 0.001 | ≤ 0.20 | PASS |
| J7 need delay×gain | α1.2/d1 0.000 vs α0.3/d1 0.135 (gap 0.135); d0: 1.000 vs 0.112 | gap ≥ 0.30 | FAIL |
| J8 hetero k | diff +0.005 | ≥ 0.03 | FAIL |
| J9 superadditivity | interaction −0.000 (all arms 0.000) | ≥ 0.05 | FAIL |
| J10 error independence | rho0−rho1 = −0.002 | ≥ 0.05 | FAIL |

## Diagnosis (measured, not excuse)

Joining the laws naively does not crystallize at all. A self-knowing unit
pinned with k=0.35 toward h while still consensus-pulled (a=0.12) by
ordered-wrong neighbours equilibrates at x ≈ 0.38·h — it never reaches the
healthy pattern, so there is nothing to nucleate from. Majority repair,
joined without protection, actively destroys the seed. This is exactly the
intention-propulsion v0.5.0 law measured earlier: "trusted = not pulled,
not voted" (anchors exempt from their own term). The joint system therefore
has a necessary condition none of the single-law statements carries alone:
**internal self-knowing must be exempt from majority pull, or the majority
wins and the whole stays ordered-wrong (order 0.939, crystallized 0.001).**

External observer identical-trajectory sub-claim held exactly; shuffled
null held; need-delay direction held (0.000 vs 0.135) but under the frozen
0.30 bar. All bars stay where frozen. Corrected construct: prereg_v0.2.0.md.
