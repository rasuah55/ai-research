#!/usr/bin/env python3
"""Self-improvement with small noisy tests: which rule for accepting an edit really improves a procedure?

A procedure succeeds on a case with some probability. Each round someone proposes an edit. Most edits do nothing,
some help a little, a few help a lot, some harm. We can only see pass/fail on n cases. The rule decides: keep or not.
After K rounds we compare what the tests said with what is true.

Case i has its own difficulty. An edit changes the chance on every case by a shift plus case-specific noise
(an edit written to fix one failure helps that case more than the others: this is what makes re-using cases dangerous).

Run: python3 promotion_rule.py            (about a minute)
"""
import numpy as np, sys
rng = np.random.default_rng(7)
SIG = lambda x: 1 / (1 + np.exp(-x))


def edits(R, good=0.20, bad=0.20, size=0.5):
    """true general effect of each proposed edit, in log-odds"""
    k = rng.choice([0, 1, 2], size=R, p=[1 - good - bad, good, bad])
    return np.where(k == 1, np.abs(rng.normal(size, size / 2, R)), np.where(k == 2, -np.abs(rng.normal(size, size / 2, R)), 0.0))


def run(rule, n, K=20, R=4000, start=0.62, spread=1.2, patch=1.0, good=0.20, bad=0.20, size=0.5, reps=1):
    """R independent projects at once. Returns true start, true end, what the last accepted test showed."""
    base = np.log(start / (1 - start)) * np.sqrt(1 + spread**2 / 3)      # mean log-odds giving about `start` on average
    pop = rng.normal(0, spread, (1, 4000))                               # the real population of future cases
    gen = np.full(R, base)                                               # general skill of the current version
    dif = rng.normal(0, spread, (R, n))                                  # the fixed test cases
    loc = np.zeros((R, n))                                               # extra, case-specific gains on the fixed cases
    true = lambda g: SIG(g[:, None] + pop).mean(1)
    t0 = true(gen); seen = np.full(R, np.nan); tests = np.zeros(R); acc = np.zeros(R)
    cur = (rng.random((R, n, reps)) < SIG(gen[:, None] + dif + loc)[:, :, None]).mean(2)   # first score of the start version
    for k in range(K):
        e = edits(R, good, bad, size)
        if rule.startswith("fresh"):                                     # new cases each round, both versions run on them
            d = rng.normal(0, spread, (R, n)); l0 = np.zeros((R, n)); l1 = l0
        else:
            d, l0 = dif, loc
            hit = np.zeros((R, n)); fail = np.argmin(cur + rng.random((R, n)) * 1e-3, axis=1)
            hit[np.arange(R), fail] = patch                              # the edit was written looking at one failed case
            l1 = loc + hit
        new = (rng.random((R, n, reps)) < SIG((gen + e)[:, None] + d + l1)[:, :, None]).mean(2)
        if rule.startswith("fresh") or "rerun" in rule:
            old = (rng.random((R, n, reps)) < SIG(gen[:, None] + d + l0)[:, :, None]).mean(2); tests += 2 * n * reps
        else:
            old = cur; tests += n * reps
        w = (new > old).sum(1); b = (new < old).sum(1)
        if rule in ("reuse: any gain", "fresh: any gain", "reuse, rerun old: any gain"): ok = new.mean(1) > old.mean(1)
        elif rule.endswith("not worse"): ok = new.mean(1) >= old.mean(1)
        elif rule.endswith("net 2"): ok = (w - b) >= 2
        elif rule.endswith("net 3"): ok = (w - b) >= 3
        elif rule.endswith("net 2, confirm"):
            ok = (w - b) >= 2; c = np.zeros(R, bool); idx = np.where(ok)[0]
            if len(idx):                                                 # second look on new cases, only for the winners
                d2 = rng.normal(0, spread, (len(idx), n))
                a1 = (rng.random((len(idx), n)) < SIG((gen + e)[idx, None] + d2)); a0 = (rng.random((len(idx), n)) < SIG(gen[idx, None] + d2))
                c[idx] = a1.sum(1) > a0.sum(1); tests[idx] += 2 * n
            ok = c
        elif rule.endswith("never"): ok = np.zeros(R, bool)
        elif rule.endswith("always"): ok = np.ones(R, bool)
        elif rule.endswith("oracle"): ok = e > 0
        else: raise ValueError(rule)
        gen = np.where(ok, gen + e, gen); acc += ok
        if not rule.startswith("fresh"): loc = np.where(ok[:, None], l1, loc); cur = np.where(ok[:, None], new, cur if "rerun" not in rule else old)
        seen = np.where(ok, new.mean(1), seen)
    t1 = true(gen)
    return t0.mean(), t1, np.where(np.isnan(seen), t0, seen), acc.mean(), tests.mean()


if __name__ == "__main__":
    rules = ["fresh: always", "reuse: any gain", "reuse: not worse", "reuse, rerun old: any gain", "fresh: any gain", "fresh: net 2", "fresh: net 3", "fresh: net 2, confirm", "fresh: oracle"]
    for label, kw in (("Mixed edits (20% help, 20% harm, 60% nothing)", {}), ("Poor edits (10% help, 30% harm)", dict(good=.10, bad=.30)), ("Good edits (40% help, 10% harm)", dict(good=.40, bad=.10))):
        print("\n" + label); print(f"{'rule':<30}{'n':>4}{'start':>8}{'shown':>8}{'true end':>10}{'true gain':>11}{'ended worse':>13}{'accepted':>10}{'test runs':>11}")
        for n in (8, 15, 30):
            for r in rules:
                if r in ("fresh: always", "fresh: oracle") and n != 8: continue
                t0, t1, s, a, c = run(r, n, **kw)
                print(f"{r:<30}{n:>4}{t0:>8.1%}{s.mean():>8.1%}{t1.mean():>10.1%}{t1.mean() - t0:>+11.1%}{(t1 < t0 - .005).mean():>13.0%}{a:>10.1f}{c:>11.0f}")
