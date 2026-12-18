<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# joint-membrane-observer

One classical toy simulation joining eight measured membrane laws, built as
observer/auditor work 2026-12-17.
https://github.com/sparkainlp-x/joint-membrane-observer

**Honest limits first:** classical toy simulation only, metaphor only.
No claim about nature, DNA chemistry, brains, consciousness, quantum
mechanics, healing, or any real law of attraction. Weak sites are structural
by construction (low coupling), so part of the weak-repair effect is
mechanistic; the novel measured content is the interactions and the three
necessary conditions below. Percentages mean this testbed only.

## Ranked joint constructs considered (by measured value / falsifiability)

1. **CHOSEN — threshold majority + self-knowing broadcast + weak sites +
   common-mode field + need forcing + observer control** (this package).
   Only construct where every law has a distinct, separately falsifiable
   knob and interactions (J4, J9) are not implied by any single law.
2. Pure lattice Ising majority join — rejected after v0.3 measured it:
   seeds stay islands, front pinned; cannot express the 22% law.
3. Linear consensus join — measured v0.1/v0.2: crystallized = pinned
   fraction exactly; deletes nucleation, the mechanism itself.
4. Need-delay-only join (law-of-attraction × independence) — strong but
   already largely measured in independence-attraction v0.1–v0.3; low
   new information.
5. Geometry join (wormhole-cut × shear-vortex) — incommensurate state
   spaces, no shared order parameter; metaphor stacking, not a system.
6. Rewards/proxy join (crystallize v0.5 × civilization) — promising, but
   proxy objective needs its own preregistration; next candidate.

## Measured arc (same frozen bars J1–J10 in every version)

- v0.1.0 linear, pin k=0.35: **1/10**. Majority pull equilibrates seeds at
  x≈0.38h; nothing nucleates. → anchor protection is necessary.
- v0.2.0 anchor-exempt linear: **1/10**. Crystallized = pinned fraction.
  → bistable/threshold update is necessary.
- v0.3.0 tanh majority: **1/10**. Seeds stay islands (f=0.22 → 0.365).
  → self-knowing broadcast is necessary.
- v0.4.0 + broadcast G=3·s·h: **6/10 primary, 5/10 robustness**, 9/9 tests.

v0.4 highlights: f=0.22 scattered crystallized 0.859, f=0 → 0.000, external
observer trajectory exactly identical; scattered−clustered +0.437;
weak−random repair +0.106; wrong reference order 0.971 / crystallized 0.000;
shuffled null 0.118. FAILs kept: J4 antagonism boundary earlier than frozen
contrast (benefit +0.106 at c=0.05 → +0.011 at c=0.10 → −0.011 at c=0.25,
diff +0.022 < 0.08 bar); J7 strong need overshoots even without delay
(α1.2/d0 = 0.000, delay gap 0.757); J8 hetero pin gain hurts (−0.017,
every version); J9 superadditivity falsified below broadcast threshold
(interaction −0.005 at f=0.06; weak lever exists only above threshold);
J10 error independence borderline (+0.062 primary, +0.019 robustness).

## Files

- `prereg_v0.1.0.md` … `prereg_v0.9.0.md` — frozen before each measurement
- `joint.py` — system (run / run2 oracle / run3 non-oracle / run4 delayed dynamic)
- `run_v010.py` … `run_v090.py` — scorers, bars never moved
- `results_v0.1.0.md/.json` … `results_v0.9.0.md/.json`
- `REVIEW_v0.4.0.md`, `REVIEW_v0.8.0.md` — independent reviews, errors named, FAILs kept
- `test_joint.py` — 25 tests
- `index.html` — playable village game (single file, EN/FR, no deps)
- `LICENSE` — AGPL-3.0-only

Run: `~/workspace/.py311/bin/python3.11 run_v090.py` and
`~/workspace/.py311/bin/python3.11 -m pytest -q`

## Review + v0.5/v0.6 (2026-12-17, fresh seeds, frozen bars)
REVIEW_v0.4.0.md: dose-unmatched random-repair control, RNG-stream coupling
(false pairing), broadcast oracle mean-field leakage, clustered sign
confound. v0.4 results stand with caveats; corrected system = run2().
- v0.5.0: **4/8 primary** — f50=0.084 sharp; weak repair raises ceiling,
  does NOT lower threshold (K2 FAIL); dose-matched lever +0.101 (K3 PASS);
  c*~0.097; need law fails transplant (K5); hetero -0.002 paired.
- v0.6.0: **3/6 primary** — weakness sets ceiling not threshold; repair
  hurts below / helps above threshold, no partial optimum; c*=0.098
  powered; hetero equivalence +-0.01; f50*G increasing (oracle signature);
  need inside tanh: delay helps (L3 FAIL). Tests 13/13.

## v0.7.0 non-oracle broadcast (2026-12-17 evening, prereg frozen first)
Oracle `G*s*h` removed; pins emit only their own value, signal diffuses
locally (`neighbour_mean^8(pin*ref)`, dose-matched). **7/7 primary
(60000-60047), 7/7 robustness (70000-70047), tests 18/18.**
f50 local 0.100 vs oracle 0.083 same seeds (locality cost +0.017);
f=0.22 local 0.784, f=0 0.000; diffusion inverted-U (t=0 0.130, t=8
0.570, t=64 0.387 at f=0.11); shuffled 0.169 / wrong 0.000 order 0.938;
scattered-clustered +0.375; weak lever +0.083; dynamic pinned-state
broadcast 0.781 ≈ static 0.784. Threshold survives without leakage;
locality smooths it and lowers the ceiling. See results_v0.7.0.md.

## 🎮 Play the village game

**https://sparkainlp-x.github.io/joint-membrane-observer/**

(Pages must be enabled once by Jean: repo Settings → Pages →
Deploy from a branch → `main` / root. Until then, open `index.html`
locally in a browser — single file, no dependencies.)

Ancient green village metaphor of the measured laws, EN/FR toggle:
place scattered carriers (budget 92 = 16%; measured threshold ~10%
flips about half), repair weak huts, win at ≥70% crystallized.
The 👀 Observe button does exactly nothing (as measured), 🌊 Flood
over-diffuses (t=64) and destroys memory, clustered carriers fail
where scattered win, and 🙃 Wrong pattern gives high order with
0 crystallized — perfectly ordered, perfectly wrong. The game grid
is 24×24 and simplified for play; the measured-numbers panel in the
game quotes the v0.7 package results (f50 local 0.100, f=0.22
0.784, scattered−clustered +0.375, weak lever +0.083, diffusion
inverted-U 0.130→0.570→0.387), not game scores. Toy/metaphor only.

## v0.8.0 finite-speed / delayed dynamic broadcast (2026-12-17 evening, prereg frozen first)
Pins clamp the broadcast signal to their state from `d` steps ago
(run4; d=0 reproduces v0.7 dynamic exactly). **7/8 primary
(80000-80047), 7/8 robustness (90000-90047), tests 22/22; N5 FAIL
kept in both.** Signal age is a threshold cost, not a ceiling cost:
f50 0.117 (d=0) → 0.142 (d=8); at f=0.11 crystallization 0.453→0.284
(−0.168), while f=0.22 ceiling barely moves 0.782→0.764. v0.7's
dynamic≈static was ceiling-only: at f=0.11 static local labels 0.550
beat fresh dynamic 0.453 and aged dynamic 0.284. Faster propagation
does NOT compensate age (N5 FAIL: m=4 vs m=1 at d=4, −0.053) — speed
and age both destroy spatial information. Frozen signal (d=30, pins
emit initial wrong state) is poison: f=0.22 0.185 vs 0.782. Controls
null (shuffled 0.184, wrong 0.000/order 0.947). See results_v0.8.0.md.

## v0.9.0 corrected laws (2026-12-17 evening, review + prereg frozen first)
REVIEW_v0.8.0.md: bars/JSON/tests verified; caveats named —
diffuse_steps is speed+dose, static comparator not dose-matched.
Corrected claims on fresh seeds: **10/10 primary (100000-100047),
10/10 robustness (110000-110047), tests 25/25; old FAILs stay FAIL.**
Age sets threshold (f50 0.116→0.142 at d=8, threshold −0.173,
ceiling 0.779→0.762); weak repair buys back only 0.006 of the f50
age cost but raises aged ceiling +0.126 (0.762→0.887) — weakness
sets ceiling, in the same system. Extra diffusion antagonises age
(m=4 vs m=1 at d=4: −0.056, N5 corrected). Static labels beat aged
state +0.266; frozen signal poison +0.594; controls null.
See results_v0.9.0.md.

## Next step (not done, Jean's call)
Rewards/proxy join on the non-oracle system.
