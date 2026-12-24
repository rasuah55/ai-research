"""A filter sorts 1,000 items a month and drops the lowest 70%. How do you notice that it drops good ones? Own sums, not measurements.
Part 1 compares two monthly looks of 30 items: 30 dropped items at random, or the 30 just below the line.
Part 2 lets the line move by the rule in the report, for two years, and looks at the second year.
AUC = the chance that a good item is ranked above a poor one. Run: python3 near_misses.py (about 6 seconds; the cases run side by side)"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from statistics import NormalDist

N, T, K, LOOK = 1000, 4000, 300, 30                                             # items a month, months tried, items kept at first, items looked at
CASES = [(g, auc) for g in (.02, .05, .10) for auc in (.95, .90, .80)]


def months(rng, g, auc, t):
    good = rng.random((t, N)) < g
    s = rng.normal(size=(t, N)) + NormalDist().inv_cdf(auc) * 2**.5 * good
    return np.take_along_axis(good, np.argsort(-s, 1), 1)                       # each row: was the item good, best score first


def look(case):
    g, auc = case; rng = np.random.default_rng([1, int(g * 100), int(auc * 100)])
    G = months(rng, g, auc, T); below = G[:, K:]
    pick = np.argsort(rng.random(below.shape), 1)[:, :LOOK]
    return f"{g:>10.0%} {auc:>5} | {below.sum() / G.sum():>18.0%} | {(np.take_along_axis(below, pick, 1).sum(1) == 0).mean():>21.0%} | {(below[:, :LOOK].sum(1) == 0).mean():>19.0%}"


def rule(job):
    up_look, (g, auc) = job; rng = np.random.default_rng([2, up_look, int(g * 100), int(auc * 100)])
    k = np.full(1000, K); r = np.arange(1000); lost, kept, before = [], [], []
    for m in range(24):
        c = months(rng, g, auc, 1000).cumsum(1); at = lambda i: np.where(i > 0, c[r, np.clip(i, 1, N) - 1], 0)
        before.append((c[:, -1] - c[:, K - 1]).sum() / c[:, -1].sum())
        if m >= 12: lost.append((c[:, -1] - at(k)).sum() / c[:, -1].sum()); kept.append(k.mean())
        down, up = at(np.minimum(k + LOOK, N)) - at(k) > 0, at(k) - at(np.maximum(k - up_look, 0)) == 0
        k = np.clip(np.where(down, k + LOOK, np.where(up, k - LOOK, k)), LOOK, N)
    return f"{up_look:>3} {g:>10.0%} {auc:>5} | {np.mean(kept):>17.0f} | {np.mean(before):>23.0%} | {np.mean(lost):>6.0%}"


if __name__ == "__main__":
    with ProcessPoolExecutor(max(1, min(4, (os.cpu_count() or 2) - 1))) as pool:
        a, b = pool.map(look, CASES), pool.map(rule, [(u, c) for u in (30, 60) for c in CASES])
        print(f"{'good items':>10} {'AUC':>5} | {'lost by the filter':>18} | {'random 30: none seen':>21} | {'next 30: none seen':>19}", *a, sep="\n")
        print("\nThe rule: something good in the next 30 -> move the line down by 30. Nothing good in the last UP kept -> move it up by 30.")
        print("It settles where both are equally likely: about one good item in " + ", ".join(f"{1 / (1 - x ** (1 / LOOK)):.0f} (UP {u})" for u, x in ((30, .5), (60, (5 ** .5 - 1) / 2))))
        print(f"{'UP':>3} {'good items':>10} {'AUC':>5} | {'kept, second year':>17} | {'good items lost, before':>23} | {'after':>6}", *b, sep="\n")
