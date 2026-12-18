# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from joint import run, condition

SEEDS = list(range(1000, 1012))
B = {"mode": "broadcast", "k_pin": 3.0}


def test_observer_identical():
    for s in SEEDS[:3]:
        assert np.array_equal(run(s, observer=True, **B)["x"], run(s, **B)["x"])


def test_no_self_knowing_no_crystallization():
    v, _ = condition(SEEDS, f=0.0, **B)
    assert v <= 0.05


def test_22pct_scattered_crystallizes():
    v, _ = condition(SEEDS, f=0.22, **B)
    assert v >= 0.70


def test_scattered_beats_clustered():
    s, _ = condition(SEEDS, f=0.11, layout="scattered", **B)
    c, _ = condition(SEEDS, f=0.11, layout="clustered", **B)
    assert s - c >= 0.15


def test_weak_repair_beats_random():
    w, _ = condition(SEEDS, f=0.11, repair="weak", **B)
    r, _ = condition(SEEDS, f=0.11, repair="random", **B)
    assert w - r >= 0.08


def test_wrong_reference_ordered_wrong():
    out = [run(s, f=0.22, ref_mode="wrong", **B) for s in SEEDS]
    assert np.mean([o["crystallized"] for o in out]) <= 0.10
    assert np.mean([o["order"] for o in out]) >= 0.70


def test_shuffled_reference_null():
    v, _ = condition(SEEDS, f=0.22, ref_mode="shuffled", **B)
    assert v <= 0.20


def test_deterministic_seed():
    assert run(1000, **B)["crystallized"] == run(1000, **B)["crystallized"]


def test_linear_join_does_not_nucleate():
    # v0.2 measured law: linear consensus crystallizes ~pinned fraction only
    v, _ = condition(SEEDS, f=0.22, mode="linear", anchor_exempt=True,
                     k_pin=0.50)
    assert v < 0.30


# v0.5/v0.6 corrected-system regression tests (fresh-seed measured laws)
from joint import run2, condition2
S2 = list(range(20000, 20024))


def test_run2_threshold_and_ceiling():
    lo, _ = condition2(S2, f=0.06)
    hi, _ = condition2(S2, f=0.11)
    assert hi - lo >= 0.40


def test_run2_dose_matched_weak_lever():
    w, _ = condition2(S2, f=0.11, repair="weak")
    r, _ = condition2(S2, f=0.11, repair="random_dose")
    assert w - r >= 0.03


def test_run2_broadcast_ablation():
    v, _ = condition2(S2, f=0.22, G=0.0)
    assert v <= 0.45


def test_run2_repair_hurts_below_helps_above():
    below_none, _ = condition2(S2, f=0.08)
    below_weak, _ = condition2(S2, f=0.08, repair="weak")
    above_none, _ = condition2(S2, f=0.11)
    above_weak, _ = condition2(S2, f=0.11, repair="weak")
    assert below_weak < below_none
    assert above_weak > above_none + 0.05


# v0.7 non-oracle broadcast regression tests (prereg_v0.7.0.md, 7/7 both
# seed sets; measured laws only)
from joint import run3, condition3, local_broadcast
S3 = list(range(60000, 60024))


def test_local_broadcast_no_pins_no_signal():
    pin = np.zeros((32, 32), dtype=bool)
    ref = np.ones((32, 32))
    assert np.all(local_broadcast(pin, ref, 8) == 0.0)


def test_local_broadcast_sign_comes_from_pins_only():
    rng = np.random.default_rng(0)
    pin = rng.random((32, 32)) < 0.11
    ref = np.where(rng.random((32, 32)) < 0.5, 1.0, -1.0)
    assert np.allclose(local_broadcast(pin, -ref, 8),
                       -local_broadcast(pin, ref, 8))


def test_run3_local_threshold_survives():
    hi, _ = condition3(S3, f=0.22)
    lo, _ = condition3(S3, f=0.0)
    assert hi >= 0.70 and lo <= 0.05


def test_run3_overdiffusion_destroys_signal():
    t8, _ = condition3(S3, f=0.11, t_diffuse=8)
    t64, _ = condition3(S3, f=0.11, t_diffuse=64)
    assert t64 <= t8 - 0.10


def test_run3_dynamic_state_broadcast():
    dyn, _ = condition3(S3, f=0.22, broadcast="dynamic")
    assert dyn >= 0.60


# v0.8 delayed dynamic broadcast regression tests (prereg_v0.8.0.md,
# 7/8 both seed sets, N5 FAIL kept; measured laws only)
from joint import run4, condition4
S4 = list(range(80000, 80024))


def test_run4_delay0_reproduces_run3_dynamic():
    for s in S4[:3]:
        assert np.array_equal(
            run4(s, f=0.11, delay=0)["x"],
            run3(s, f=0.11, broadcast="dynamic")["x"])


def test_run4_age_hurts_at_threshold():
    d0, _ = condition4(S4, f=0.11, delay=0)
    d8, _ = condition4(S4, f=0.11, delay=8)
    assert d0 - d8 >= 0.05


def test_run4_ceiling_resilient_to_age():
    d8, _ = condition4(S4, f=0.22, delay=8)
    assert d8 >= 0.60


def test_run4_frozen_signal_poison():
    d0, _ = condition4(S4, f=0.22, delay=0)
    d30, _ = condition4(S4, f=0.22, delay=30)
    assert d30 <= d0 - 0.20


# v0.9 corrected-law regression tests (prereg_v0.9.0.md, 10/10 both
# seed sets; measured laws only, old FAILs stay FAIL)
S5 = list(range(100000, 100024))


def test_run4_extra_diffusion_antagonises_age():
    m1, _ = condition4(S5, f=0.11, delay=4, diffuse_steps=1)
    m4, _ = condition4(S5, f=0.11, delay=4, diffuse_steps=4)
    assert m4 - m1 <= -0.02


def test_run4_repair_raises_aged_ceiling():
    none, _ = condition4(S5, f=0.22, delay=8)
    weak, _ = condition4(S5, f=0.22, delay=8, repair="weak")
    assert weak - none >= 0.03


def test_run4_age_ordering():
    d0, _ = condition4(S5, f=0.11, delay=0)
    d12, _ = condition4(S5, f=0.11, delay=12)
    assert d0 - d12 >= 0.10
