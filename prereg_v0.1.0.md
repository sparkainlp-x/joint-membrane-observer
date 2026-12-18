<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.1.0 — joint-membrane-observer (FROZEN before measuring)

Frozen: 2026-12-17 20:07 AST (2026-12-18T00:07Z), before any run of this system.
Thresholds below will not be moved. FAILs stay FAILs.

## Observer inventory (laws joined, verified in ~/memory/topics/science-packages.md)

1. Weak-site count is a causal lever (dna-fecundity v0.16–v0.18: AUC 0.893,
   sabotage −0.619 vs wall-matched −0.412, boundary-peaked).
2. Majority repair works only with error independence (membrane-collision
   v0.5.0: same-hot trio cannot self-repair, independently wounded heal 0.890).
3. Common-mode = perfectly ordered, perfectly wrong (entropy-membrane:
   H=0.000, err 1.532; independence-attraction: lock collapses ρ 0.90→0.95).
4. Triad / 22% self-knowing crystallizes the whole (civilization v0.4.0:
   triad 3.546 vs sum 1.466; 22% self-knowing crystallizes).
5. Symmetry breaking in every unit's own update (symmetry-autocorrection
   10/10; recalibration v0.2.0: every failure mode is an unbroken symmetry).
6. Need wins only inside a stability boundary α_c(delay)
   (law-of-attraction v0.2.0: α_c(delay 0–5)=1.9/0.9/0.6/0.4/0.3/0.2).
7. External observer does nothing; scattered nucleation beats frontier
   (crystallize-convergence v0.3.1: observer external nothing, dose =
   ignition probability).
8. Reference must carry the healthy pattern (generational v0.2.0:
   own-snapshot reference locks the wound in, flipped 0.160 vs healthy).

## Joint system (one falsifiable construct, classical toy only)

32×32 torus. Healthy pattern h = +1 (left half) / −1 (right half).
Initial state ordered-wrong: x = −0.85·h + 0.10·N(0,1) per unit.
Update (30 steps, synchronous):

    x += a_i·(neighbour_mean − x)                 # majority/consensus repair
       + pin_i·k_i·(ref_i − x)                    # internal self-knowing
       + alpha·(h − x_delayed)                    # need field, delay d
       + c·(−h − x)                               # common-mode wrong field
       + noise,  eta = sqrt(rho)·eta_common + sqrt(1−rho)·eta_i, sigma=0.03
         (sigma=0.06 only for J10)

- a_i = 0.12 normal; 20% of units are structural weak sites, a_i = 0.01.
- Weak-target repair: set a_i = 0.12 for all weak sites.
  Random repair control: set a_i = 0.12 for the same count of random units.
- pin_i: fraction f of units, scattered (random) or clustered (one block),
  k = 0.35 uniform unless J8. ref = h unless J5 (ref = −h) / J6 (shuffled h).
- External observer: a read-only copy of the state each step, zero coupling.
- Crystallized fraction = share of units with |x − h| < 0.20 at step 30.
- Order = mean |x| (ordered-wrong check for J5).
- Defaults: f=0.11 scattered, c=0.05, alpha=0, d=0, rho=0.5, no repair.
- Primary seeds 1000–1023 (24 replicates/condition, paired across conditions).
- Robustness seeds 5000–5023 for J1, J3, J4, J9 (direction must hold).

## Frozen claims (directional, bars fixed now)

- J1 Observer/triad: external-observer trajectory is EXACTLY identical to
  no-observer; crystallized(f=0) ≤ 0.05 and crystallized(f=0.22 scattered)
  ≥ 0.70.
- J2 Scattered nucleation: at f=0.11, scattered − clustered ≥ 0.15.
- J3 Weak lever joint: at f=0.11, weak-repair − random-repair ≥ 0.08.
- J4 Common-mode antagonism (interaction): weak-repair benefit
  (weak − random) at c=0.10 exceeds benefit at c=0.25 by ≥ 0.08, and
  benefit at c=0.25 ≤ 0.03. (No single law predicts this vanishing.)
- J5 Wrong reference: ref=−h gives crystallized ≤ 0.10 with order ≥ 0.70,
  while ref=h at same f=0.22 gives crystallized ≥ 0.70.
- J6 Shuffled-reference null: ref=shuffled h at f=0.22 gives
  crystallized ≤ 0.20.
- J7 Need delay×gain: crystallized(alpha=1.2, d=1) ≤
  crystallized(alpha=0.3, d=1) − 0.30, AND crystallized(alpha=1.2, d=0) ≥
  crystallized(alpha=0.3, d=0) − 0.10. (Stronger need destroys arrival
  only with delay.)
- J8 Symmetry breaking: heterogeneous k_i (lognormal, capped 0.9,
  renormalized to mean 0.35) at f=0.11 beats uniform k by ≥ 0.03.
- J9 Superadditivity (interaction): at f=0.06,
  [cryst(f + weak-repair) − cryst(baseline f=0, no repair)] −
  {[cryst(f only) − cryst(baseline)] + [cryst(weak-repair only, f=0) −
  cryst(baseline)]} ≥ 0.05.
- J10 Error independence: at f=0.11, sigma=0.06,
  crystallized(rho=0) − crystallized(rho=1) ≥ 0.05.

## Honest limits (frozen with the claims)

Classical toy simulation only. Metaphor only: no claim about nature, DNA,
brains, consciousness, quantum mechanics, healing, or real law of attraction.
Weak sites are structural by construction (low coupling), so part of J3 is
mechanistic; the novel measured content is the interactions J4 and J9 and
the joint phase behaviour. 100% here would mean this testbed only.
