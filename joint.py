# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Joint membrane observer: one classical toy joining eight measured laws.

See prereg_v0.1.0.md (frozen before measuring). Classical toy / metaphor
only: no claim about nature, DNA, brains, consciousness, or quantum mechanics.
"""
import numpy as np

N = 32
STEPS = 30
A_NORMAL = 0.12
A_WEAK = 0.01
WEAK_FRAC = 0.20
K_PIN = 0.35


def healthy():
    h = np.ones((N, N))
    h[:, N // 2:] = -1.0
    return h


def neighbour_mean(x):
    return 0.25 * (np.roll(x, 1, 0) + np.roll(x, -1, 0)
                   + np.roll(x, 1, 1) + np.roll(x, -1, 1))


def run(seed, f=0.11, layout="scattered", repair="none", c=0.05,
        alpha=0.0, delay=0, rho=0.5, sigma=0.03, ref_mode="healthy",
        hetero_k=False, observer=False, anchor_exempt=False, k_pin=K_PIN,
        mode="linear"):
    """One replicate. Paired across conditions via the same seed."""
    rng = np.random.default_rng(seed)
    h = healthy()
    x = -0.85 * h + 0.10 * rng.standard_normal((N, N))

    weak = rng.random((N, N)) < WEAK_FRAC
    a = np.where(weak, A_WEAK, A_NORMAL).astype(float)
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        a[weak] = A_NORMAL
        beta[weak] = 1.8
    elif repair == "random":
        idx = rng.choice(N * N, size=int(weak.sum()), replace=False)
        a.flat[idx] = A_NORMAL
        beta.flat[idx] = 1.8
    elif repair != "none":
        raise ValueError(repair)

    pin = np.zeros((N, N), dtype=bool)
    n_pin = int(round(f * N * N))
    if n_pin:
        if layout == "scattered":
            idx = rng.choice(N * N, size=n_pin, replace=False)
            pin.flat[idx] = True
        elif layout == "clustered":
            side = int(np.ceil(np.sqrt(n_pin)))
            pin[:side, :side] = True
            extra = int(pin.sum()) - n_pin
            if extra > 0:
                pin.flat[np.flatnonzero(pin)[-extra:]] = False
        else:
            raise ValueError(layout)

    if ref_mode == "healthy":
        ref = h
    elif ref_mode == "wrong":
        ref = -h
    elif ref_mode == "shuffled":
        ref = rng.permutation(h.ravel()).reshape(N, N)
    else:
        raise ValueError(ref_mode)

    k = np.full((N, N), k_pin)
    if hetero_k and n_pin:
        cap_ratio = 1.8 if mode == "ising" else 0.9 / k_pin
        raw = np.exp(0.8 * rng.standard_normal(int(pin.sum())))
        for _ in range(50):                         # mean 1, capped ratio
            raw = np.minimum(raw / raw.mean(), cap_ratio)
        k[pin] = k_pin * raw

    history = [x.copy()] * (delay + 1)
    observed = []
    for _ in range(STEPS):
        if observer:
            observed.append(x.copy())               # read-only, zero coupling
        x_delayed = history[0]
        eta = sigma * (np.sqrt(rho) * rng.standard_normal()
                       + np.sqrt(1.0 - rho) * rng.standard_normal((N, N)))
        if mode in ("ising", "broadcast"):
            field = (beta * neighbour_mean(x)
                     + np.where(pin, k * ref, 0.0)
                     - 4.0 * c * h)
            if mode == "broadcast":
                s = float(np.mean(pin * ref * h))   # signed pinned fraction
                field = field + 3.0 * s * h
            x = np.tanh(field) + alpha * (h - x_delayed) + eta
        elif mode == "linear":
            consensus = a * (neighbour_mean(x) - x)
            if anchor_exempt:
                consensus = np.where(pin, 0.0, consensus)
            x = (x + consensus
                 + np.where(pin, k * (ref - x), 0.0)
                 + alpha * (h - x_delayed)
                 + c * (-h - x)
                 + eta)
        else:
            raise ValueError(mode)
        history = history[1:] + [x.copy()]

    return {
        "crystallized": float(np.mean(np.abs(x - h) < 0.20)),
        "order": float(np.mean(np.abs(x))),
        "mean_err": float(np.mean(np.abs(x - h))),
        "x": x,
        "observed_steps": len(observed),
    }


def condition(seeds, **kw):
    vals = [run(s, **kw)["crystallized"] for s in seeds]
    return float(np.mean(vals)), float(np.std(vals) / np.sqrt(len(vals)))


def run2(seed, f=0.11, layout="scattered", repair="none", c=0.05,
         alpha=0.0, delay=0, rho=0.5, sigma=0.03, ref_mode="healthy",
         hetero="none", G=3.0, k_pin=3.0, beta_weak=0.6,
         repair_frac=1.0, alpha_inside=False):
    """v0.5 corrected broadcast system (prereg_v0.5.0.md).

    Independent RNG substreams per component, shared across arms (true
    pairing); dose-matched random repair; sign-balanced clustered layout;
    broadcast gain G explicit (oracle mean-field G*s*h, disclosed).
    v0.4 run() above is preserved unchanged for reproducibility.
    """
    ss = np.random.SeedSequence(seed).spawn(7)
    r_init, r_weak, r_repair, r_pin, r_ref, r_hetero, r_noise = (
        np.random.default_rng(s) for s in ss)
    h = healthy()
    x = -0.85 * h + 0.10 * r_init.standard_normal((N, N))
    weak = r_weak.random((N, N)) < WEAK_FRAC
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        if repair_frac >= 1.0:
            beta[weak] = 1.8
        elif repair_frac > 0:
            widx = np.flatnonzero(weak)
            sel = r_repair.choice(widx, size=int(round(repair_frac * len(widx))),
                                  replace=False)
            beta.flat[sel] = 1.8
    elif repair == "random_dose":
        idx = r_repair.choice(N * N, size=int(weak.sum()), replace=False)
        beta.flat[idx] += 1.2
    elif repair == "random_old":
        idx = r_repair.choice(N * N, size=int(weak.sum()), replace=False)
        beta.flat[idx] = 1.8
    elif repair != "none":
        raise ValueError(repair)

    pin = np.zeros((N, N), dtype=bool)
    n_pin = int(round(f * N * N))
    if n_pin:
        if layout == "scattered":
            idx = r_pin.choice(N * N, size=n_pin, replace=False)
            pin.flat[idx] = True
        elif layout in ("clustered_corner", "clustered_balanced"):
            blocks = [(0, 0)] if layout == "clustered_corner" else \
                [(0, 0), (0, N // 2)]
            per = [n_pin] if len(blocks) == 1 else \
                [n_pin // 2, n_pin - n_pin // 2]
            for (r0, c0), cnt in zip(blocks, per):
                side = int(np.ceil(np.sqrt(cnt)))
                blk = np.zeros((N, N), dtype=bool)
                blk[r0:r0 + side, c0:c0 + side] = True
                extra = int(blk.sum()) - cnt
                if extra > 0:
                    blk.flat[np.flatnonzero(blk)[-extra:]] = False
                pin |= blk
        else:
            raise ValueError(layout)

    if ref_mode == "healthy":
        ref = h
    elif ref_mode == "wrong":
        ref = -h
    elif ref_mode == "shuffled":
        ref = r_ref.permutation(h.ravel()).reshape(N, N)
    else:
        raise ValueError(ref_mode)

    k = np.full((N, N), k_pin)
    if hetero == "hetero" and n_pin:
        raw = np.exp(0.8 * r_hetero.standard_normal(int(pin.sum())))
        for _ in range(50):
            raw = np.minimum(raw / raw.mean(), 1.8)
        k[pin] = k_pin * raw
    elif hetero == "hetero_floor" and n_pin:
        u = np.exp(0.8 * r_hetero.standard_normal(int(pin.sum())))
        u = u / u.mean()
        k[pin] = k_pin * (0.75 + 0.25 * u)
    elif hetero != "none":
        raise ValueError(hetero)

    history = [x.copy()] * (delay + 1)
    s = float(np.mean(pin * ref * h))
    for _ in range(STEPS):
        x_delayed = history[0]
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1.0 - rho)
                       * r_noise.standard_normal((N, N)))
        field = (beta * neighbour_mean(x)
                 + np.where(pin, k * ref, 0.0)
                 + G * s * h
                 - 4.0 * c * h)
        if alpha_inside:
            x = np.tanh(field + alpha * (h - x_delayed)) + eta
        else:
            x = np.tanh(field) + alpha * (h - x_delayed) + eta
        history = history[1:] + [x.copy()]
    return {
        "crystallized": float(np.mean(np.abs(x - h) < 0.20)),
        "order": float(np.mean(np.abs(x))),
        "mean_err": float(np.mean(np.abs(x - h))),
        "x": x,
    }


def condition2(seeds, **kw):
    vals = [run2(s, **kw)["crystallized"] for s in seeds]
    return float(np.mean(vals)), float(np.std(vals) / np.sqrt(len(vals)))


def local_broadcast(pin, ref, t=8):
    """Diffused pinned signal: b0 = pin*ref, neighbour_mean iterated t
    times. Built only from pinned sites' own reference values; the
    healthy pattern h is never an input (v0.7, prereg_v0.7.0.md)."""
    b = pin * ref
    for _ in range(t):
        b = neighbour_mean(b)
    return b


def run3(seed, f=0.11, layout="scattered", repair="none", c=0.05,
         rho=0.5, sigma=0.03, ref_mode="healthy", G=3.0, k_pin=3.0,
         broadcast="local", t_diffuse=8):
    """v0.7 non-oracle broadcast system (prereg_v0.7.0.md).

    Identical setup/pairing to run2; only the broadcast term changes:
    local = G * diffused(pin*ref); dynamic = G * mean(pin) * u with u
    clamped at pins to their current state; oracle = run2's G*s*h;
    none = no broadcast.
    """
    ss = np.random.SeedSequence(seed).spawn(7)
    r_init, r_weak, r_repair, r_pin, r_ref, r_hetero, r_noise = (
        np.random.default_rng(s) for s in ss)
    h = healthy()
    x = -0.85 * h + 0.10 * r_init.standard_normal((N, N))
    weak = r_weak.random((N, N)) < WEAK_FRAC
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        beta[weak] = 1.8
    elif repair == "random_dose":
        idx = r_repair.choice(N * N, size=int(weak.sum()), replace=False)
        beta.flat[idx] += 1.2
    elif repair != "none":
        raise ValueError(repair)

    pin = np.zeros((N, N), dtype=bool)
    n_pin = int(round(f * N * N))
    if n_pin:
        if layout == "scattered":
            idx = r_pin.choice(N * N, size=n_pin, replace=False)
            pin.flat[idx] = True
        elif layout == "clustered_balanced":
            per = [n_pin // 2, n_pin - n_pin // 2]
            for (r0, c0), cnt in zip([(0, 0), (0, N // 2)], per):
                side = int(np.ceil(np.sqrt(cnt)))
                blk = np.zeros((N, N), dtype=bool)
                blk[r0:r0 + side, c0:c0 + side] = True
                extra = int(blk.sum()) - cnt
                if extra > 0:
                    blk.flat[np.flatnonzero(blk)[-extra:]] = False
                pin |= blk
        else:
            raise ValueError(layout)

    if ref_mode == "healthy":
        ref = h
    elif ref_mode == "wrong":
        ref = -h
    elif ref_mode == "shuffled":
        ref = r_ref.permutation(h.ravel()).reshape(N, N)
    else:
        raise ValueError(ref_mode)

    if broadcast == "local":
        bcast = G * local_broadcast(pin, ref, t_diffuse)
    elif broadcast == "oracle":
        bcast = G * float(np.mean(pin * ref * h)) * h
    elif broadcast in ("dynamic", "none"):
        bcast = 0.0
    else:
        raise ValueError(broadcast)

    u = np.zeros((N, N))
    for _ in range(STEPS):
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1.0 - rho)
                       * r_noise.standard_normal((N, N)))
        if broadcast == "dynamic":
            u = neighbour_mean(u)
            u[pin] = x[pin]
            bcast = G * float(np.mean(pin)) * u
        field = (beta * neighbour_mean(x)
                 + np.where(pin, k_pin * ref, 0.0)
                 + bcast
                 - 4.0 * c * h)
        x = np.tanh(field) + eta
    return {
        "crystallized": float(np.mean(np.abs(x - h) < 0.20)),
        "order": float(np.mean(np.abs(x))),
        "mean_err": float(np.mean(np.abs(x - h))),
        "x": x,
    }


def condition3(seeds, **kw):
    vals = [run3(s, **kw)["crystallized"] for s in seeds]
    return float(np.mean(vals)), float(np.std(vals) / np.sqrt(len(vals)))


def run4(seed, f=0.11, layout="scattered", repair="none", c=0.05,
         rho=0.5, sigma=0.03, ref_mode="healthy", G=3.0, k_pin=3.0,
         delay=0, diffuse_steps=1):
    """v0.8 finite-speed / delayed dynamic broadcast (prereg_v0.8.0.md).

    Identical setup/pairing to run3; broadcast is dynamic pinned-state
    with signal age `delay` (pins clamp u to x_{t-delay}) and propagation
    speed `diffuse_steps` neighbour_mean iterations per time step.
    delay=0, diffuse_steps=1 reproduces run3 broadcast="dynamic" exactly.
    h is never an input to the broadcast.
    """
    ss = np.random.SeedSequence(seed).spawn(7)
    r_init, r_weak, r_repair, r_pin, r_ref, r_hetero, r_noise = (
        np.random.default_rng(s) for s in ss)
    h = healthy()
    x = -0.85 * h + 0.10 * r_init.standard_normal((N, N))
    weak = r_weak.random((N, N)) < WEAK_FRAC
    beta = np.where(weak, 0.6, 1.8).astype(float)
    if repair == "weak":
        beta[weak] = 1.8
    elif repair == "random_dose":
        idx = r_repair.choice(N * N, size=int(weak.sum()), replace=False)
        beta.flat[idx] += 1.2
    elif repair != "none":
        raise ValueError(repair)

    pin = np.zeros((N, N), dtype=bool)
    n_pin = int(round(f * N * N))
    if n_pin:
        if layout == "scattered":
            idx = r_pin.choice(N * N, size=n_pin, replace=False)
            pin.flat[idx] = True
        elif layout == "clustered_balanced":
            per = [n_pin // 2, n_pin - n_pin // 2]
            for (r0, c0), cnt in zip([(0, 0), (0, N // 2)], per):
                side = int(np.ceil(np.sqrt(cnt)))
                blk = np.zeros((N, N), dtype=bool)
                blk[r0:r0 + side, c0:c0 + side] = True
                extra = int(blk.sum()) - cnt
                if extra > 0:
                    blk.flat[np.flatnonzero(blk)[-extra:]] = False
                pin |= blk
        else:
            raise ValueError(layout)

    if ref_mode == "healthy":
        ref = h
    elif ref_mode == "wrong":
        ref = -h
    elif ref_mode == "shuffled":
        ref = r_ref.permutation(h.ravel()).reshape(N, N)
    else:
        raise ValueError(ref_mode)

    u = np.zeros((N, N))
    history = [x.copy()]  # history[t] = state before step t; history[0]=init
    for t in range(STEPS):
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1.0 - rho)
                       * r_noise.standard_normal((N, N)))
        for _ in range(diffuse_steps):
            u = neighbour_mean(u)
        x_src = history[max(0, t - delay)]
        u[pin] = x_src[pin]
        bcast = G * float(np.mean(pin)) * u
        field = (beta * neighbour_mean(x)
                 + np.where(pin, k_pin * ref, 0.0)
                 + bcast
                 - 4.0 * c * h)
        x = np.tanh(field) + eta
        history.append(x.copy())
    return {
        "crystallized": float(np.mean(np.abs(x - h) < 0.20)),
        "order": float(np.mean(np.abs(x))),
        "mean_err": float(np.mean(np.abs(x - h))),
        "x": x,
    }


def condition4(seeds, **kw):
    vals = [run4(s, **kw)["crystallized"] for s in seeds]
    return float(np.mean(vals)), float(np.std(vals) / np.sqrt(len(vals)))
