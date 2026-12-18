<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Independent review of joint-membrane-observer v0.1–v0.4 — 2026-12-17

Reviewer role: observer/auditor, before any v0.5 measurement. Classical toy /
metaphor only. Old bars J1–J10 untouched; FAILs J4/J7/J8/J9 and borderline
J10 stay exactly as measured.

## Sure (verified by reading code + results)
- Bars in run_v010.py match prereg_v0.1.0.md claim-for-claim; run_v020–v040
  reuse score() with only mode/k/sigma translation documented in their
  preregs. No threshold-moving found in code.
- Results md tables match results json pass counts (1/1, 1/1, 1/1, 6/5).
- Observer arm is read-only by construction (copy, zero coupling), so
  "identical trajectory" is a construction check, not a discovery.
- Weak sites are structural by construction (beta 0.6 vs 1.8): README and
  preregs already disclose this. J3 alone is mechanistic, not novel.

## Errors / confounds found (fix in v0.5, do not rewrite v0.4 history)
1. **Random-repair control is not dose-matched (major).** Weak repair raises
   beta 0.6→1.8 at ALL ~20% weak units. Random repair sets beta=1.8 at the
   same COUNT of random units, but ~80% of those are already 1.8, so total
   added coupling is ~5x smaller. J3 (+0.106) therefore mixes targeting
   with dose. Corrected control: random units each get +1.2 beta (same total
   added coupling), wherever they sit.
2. **RNG stream coupling breaks "paired" claim.** One rng per replicate;
   repair="random", shuffled ref, hetero k, and scattered-vs-clustered pin
   choice consume different amounts, so pin placement and noise differ
   across arms that were claimed paired. Not bias toward a direction, but
   pairing is false and variance is inflated. Corrected: independent
   substreams per component (init/weak/repair/pin/ref/hetero/noise), shared
   across arms.
3. **Broadcast term is an oracle mean-field.** G*s*h injects the healthy
   pattern h itself, globally, scaled by signed pinned fraction. That is
   leakage by construction: units receive the answer's sign pattern, not
   only pinned neighbours' states. The f-threshold is therefore partly
   analytic (3f vs 4c + majority field), not pure nucleation. Must be
   disclosed as such; ablation G=0 / G halved quantifies dependence.
4. **Clustered layout confounded with sign coverage.** Corner block sits
   entirely in the +h half; scattered pins cover both halves. J2 mixes
   clustering with one-sidedness. Corrected: sign-balanced clustered
   (two blocks, one per half).
5. **Need overshoot is partly metric artifact.** alpha term sits outside
   tanh; x can overshoot h and |x-h|<0.20 penalizes overshoot same as
   wrongness. J7 second clause failure is real under frozen metric, but
   mean_err must be reported alongside to separate overshoot from failure.
6. **No uncertainty reported.** condition() returns SE; scorers discard it.
   24 replicates, several diffs near bars (J10 +0.062/+0.019) with no CI.
7. **Tests reuse primary seeds** (1000–1011 subset) and frozen bars: they
   are regression tests, not independent evidence.

## Not verified
- That preregs were truly frozen before each run (file timestamps are
  minutes apart, same session; no external timestamp). Taken on trust,
  stated plainly.
- Source-law numbers in prereg inventory (spot-consistent with
  ~/memory/topics/science-packages.md; not re-derived from source repos).
- Hetero-k cap loop: mean after capping is approximately, not exactly, k_pin.

## Verdict
v0.4 arc stands as measured (6/10, 5/10) with caveats 1–4 attached to
J3/J2/broadcast-threshold interpretations. The interaction findings
(weak lever only above f-threshold; antagonism earlier than frozen;
hetero hurts) are the real content and survive as hypotheses for v0.5
under corrected controls, fresh seeds, frozen bars.
