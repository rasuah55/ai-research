#!/usr/bin/env python3
"""Self-improvement with small noisy tests: which rule for keeping an edit really improves a procedure?

A procedure succeeds on a case with some probability. Each round someone proposes an edit. Most edits do nothing, some
help, some harm. We only see pass or fail on n cases. A rule decides: keep the edit or not. After 20 rounds we compare what
the tests showed with what is true for new cases.

Each case has its own difficulty. An edit written after looking at a failed case also helps that one case (`patch`).
That is what makes re-using the same cases misleading.

Run: python3 promotion_rule.py      (under a minute)
"""
import numpy as np
from multiprocessing import Pool
SIG = lambda x: 1 / (1 + np.exp(-x))
POP = np.random.default_rng(1).normal(0, 1.2, 1500)


def run(job):
    rule, n, good, bad, seed = job
    rng = np.random.default_rng(seed); R, K, spread, patch, size = 3000, 20, 1.2, 1.0, 0.5
    fresh, final = rule.startswith("new cases"), "final check" in rule
    g0 = 0.60; gen = np.full(R, g0); dif = rng.normal(0, spread, (R, n)); loc = np.zeros((R, n))
    true = lambda g: np.array([SIG(x + POP).mean() for x in np.linspace(-6, 12, 721)])[np.clip(((g + 6) * 40).round().astype(int), 0, 720)]
    draw = lambda g, d: rng.random(d.shape) < SIG(g[:, None] + d)
    cur = draw(gen, dif); runs = np.full(R, float(n)); kept = np.zeros(R); idle = np.zeros(R); seen = cur.mean(1)
    for _ in range(K):
        k = rng.choice(3, size=R, p=[1 - good - bad, good, bad]); m = np.abs(rng.normal(size, size / 2, R)); e = np.where(k == 1, m, np.where(k == 2, -m, 0))
        if fresh:
            d = rng.normal(0, spread, (R, n)); old, new = draw(gen, d), draw(gen + e, d); runs += 2 * n; l1 = loc
        else:
            hit = np.zeros((R, n)); hit[np.arange(R), np.argmin(cur + rng.random((R, n)) * .001, axis=1)] = patch; l1 = loc + hit
            old, new = cur, draw(gen + e, dif + l1); runs += n
        w, b = (new & ~old).sum(1), (~new & old).sum(1)
        ok = {"any gain": w > b, "not worse": w >= b, "net +2": w - b >= 2, "net +3": w - b >= 3, "fixes 1+, breaks none": (w >= 1) & (b == 0), "fixes 2+, breaks none": (w >= 2) & (b == 0),
              "keep everything": np.ones(R, bool)}[rule.split(": ")[1].split(" | ")[0]]
        if "confirm" in rule:                                        # the winners are tried once more on other new cases
            i = np.where(ok)[0]; d2 = rng.normal(0, spread, (len(i), n)); ok = np.zeros(R, bool)
            ok[i] = draw((gen + e)[i], d2).sum(1) > draw(gen[i], d2).sum(1); runs[i] += 2 * n
        gen = np.where(ok, gen + e, gen); kept += ok; idle += ok & (e == 0); loc = np.where(ok[:, None], l1, loc)
        if not fresh: cur = np.where(ok[:, None], new, cur)
        seen = np.where(ok, new.mean(1), seen)
    if final:                                                        # at the end: start version against end version, 30 new cases
        d = rng.normal(0, spread, (R, 30)); good_end = draw(gen, d).sum(1) > draw(np.full(R, g0), d).sum(1); gen = np.where(good_end, gen, g0); runs += 60
    t0, t1 = true(np.full(R, g0)), true(gen)
    return job, t0.mean(), seen.mean(), t1.mean(), (t1 < t0 - .005).mean(), kept.mean(), idle.mean(), runs.mean()


RULES = ["new cases: keep everything", "same cases: any gain", "same cases: not worse", "new cases: any gain", "new cases: net +2", "new cases: fixes 1+, breaks none",
         "new cases: fixes 2+, breaks none", "new cases: net +2 | confirm", "new cases: any gain | final check", "new cases: net +2 | confirm | final check"]
if __name__ == "__main__":
    sets = [("Edits as they often are: 20% help, 20% harm, 60% do nothing", .2, .2), ("Poor edits: 10% help, 30% harm", .1, .3), ("Good edits: 40% help, 10% harm", .4, .1)]
    jobs = [(r, n, g, b, 11 + i * 7 + n) for _, g, b in sets for n in (8, 15, 30) for i, r in enumerate(RULES)]
    with Pool() as p: res = {x[0][:4]: x[1:] for x in p.imap_unordered(run, jobs)}
    for name, g, b in sets:
        print(f"\n{name}\n{'rule':<44}{'cases':>6}{'start':>7}{'tests show':>11}{'really':>8}{'gain':>7}{'ended worse':>12}{'kept':>6}{'useless kept':>13}{'test runs':>10}")
        for n in (8, 15, 30):
            for r in RULES:
                t0, s, t1, worse, k, i, c = res[(r, n, g, b)]
                print(f"{r:<44}{n:>6}{t0:>7.0%}{s:>11.0%}{t1:>8.0%}{(t1 - t0) * 100:>+7.1f}{worse:>12.0%}{k:>6.1f}{i:>13.1f}{c:>10.0f}")
