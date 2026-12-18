<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Independent review of v0.8.0 (2026-12-17, Jean: "Review and push until all pass")

Classical toy / metaphor only. v0.8 history untouched; N5 FAIL stays FAIL.

## Sure (verified by re-reading code/JSON, re-running tests)
- Bars in `run_v080.py` match `prereg_v0.8.0.md` exactly; no threshold
  moving. Results MD numbers match `results_v0.8.0.json` (7/8 primary
  80000-80047, 7/8 robustness 90000-90047, same N5 FAIL both).
- Tests re-run: 22/22 pass, incl. delay=0 reproducing run3 dynamic
  exactly (array-equal).
- Delay indexing correct: `history[t]` is state before step t;
  `x_src = history[max(0, t-delay)]`; d>=30 emits initial state all run.
- Pairing true: independent RNG substreams shared across arms; arms
  differ only in delay / diffuse_steps / ref_mode.
- `h` is not an input to the broadcast signal `u`; it enters via pin
  reference values, antagonistic common-mode `-4*c*h`, and scoring
  (disclosed in prereg).

## Caveats / errors of interpretation (not arithmetic)
1. **`diffuse_steps=m` is not pure propagation speed.** Each extra
   neighbour-mean iteration also smooths/decays the signal peak
   (diffusion dose). N5 therefore tested speed+dose jointly; its FAIL
   (-0.053) shows extra diffusion does not compensate age, but cannot
   separate "faster" from "more averaged". Corrected claim must say so.
2. **Static comparator (N7) is not dose-matched.** Static local
   broadcast `G*neighbour_mean^8(pin*ref)` and dynamic
   `G*mean(pin)*u` have different magnitudes/shapes; N7's +0.265 mixes
   timelessness with dose/shape. Direction is large, exact size is
   comparator-dependent.
3. **Controls are not broadcast-only.** Wrong/shuffled refs also enter
   the pin field term `k_pin*ref`; N6 nulls are whole-system nulls.
4. SEs reported are per-arm, not paired-difference SEs (arms are
   paired, so diffs are tighter than arm SEs suggest; conservative).
5. Prereg truly frozen pre-run cannot be verified from timestamps
   (same session); taken on trust, as in REVIEW_v0.4.0.md.
6. Weak sites structural by construction; common-mode uses `h`
   antagonistically; percentages are this testbed only.

## Consequence
Corrected laws under new frozen preregistration (v0.9.0, fresh seeds):
N5 corrected as diffusion-dose antagonism; age×weak-repair interaction
(does repair buy back the f50 age took, or only raise ceiling, per
v0.6 weakness law?); static-vs-aged and frozen-poison re-tested at
conservative bars. Old FAILs stay FAIL forever.
