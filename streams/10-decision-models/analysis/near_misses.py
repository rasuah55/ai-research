"""A filter sorts 1,000 items a month and drops the lowest 70%. How do you notice that it drops good ones? Own sums, not measurements.
Compares two monthly looks of 30 items: 30 dropped items at random, or the 30 just below the line. Then lets the line move by the rule in the report.
AUC = the chance that a good item is ranked above a poor one. Run: python3 near_misses.py"""
import numpy as np
from statistics import NormalDist
rng = np.random.default_rng(3); N, T, K, LOOK = 1000, 4000, 300, 30


def months(g, auc, t):
    good = rng.random((t, N)) < g
    s = rng.normal(size=(t, N)) + NormalDist().inv_cdf(auc) * 2**.5 * good
    return np.take_along_axis(good, np.argsort(-s, 1), 1)                       # each row: was the item good, best score first


print(f"{'good items':>10} {'AUC':>5} | {'lost by the filter':>18} | {'random 30: none seen':>21} | {'next 30: none seen':>19}")
for g in (.02, .05, .10):
    for auc in (.95, .90, .80):
        G = months(g, auc, T); below = G[:, K:]
        pick = np.argsort(rng.random(below.shape), 1)[:, :LOOK]
        print(f"{g:>10.0%} {auc:>5} | {below.sum() / G.sum():>18.0%} | {(np.take_along_axis(below, pick, 1).sum(1) == 0).mean():>21.0%} | {(below[:, :LOOK].sum(1) == 0).mean():>19.0%}")

print("\nThe rule: something good in the next 30 -> move the line down by 30. Nothing good in the last 30 kept -> move it up by 30.")
print(f"{'good items':>10} {'AUC':>5} | {'kept after a year':>17} | {'good items lost, before':>23} | {'after':>6}")
for g in (.02, .05, .10):
    for auc in (.95, .90, .80):
        k = np.full(1000, K); lost = []
        for m in range(24):
            G = months(g, auc, 1000); c = G.cumsum(1); r = np.arange(1000); at = lambda i: np.where(i > 0, c[r, np.clip(i, 1, N) - 1], 0)
            if m >= 12: lost.append((c[:, -1] - at(k)).sum() / c[:, -1].sum())
            if m == 12: mid = k.mean()
            down, up = at(np.minimum(k + LOOK, N)) - at(k) > 0, at(k) - at(k - LOOK) == 0
            k = np.clip(np.where(down, k + LOOK, np.where(up, k - LOOK, k)), LOOK, N)
        G = months(g, auc, T); print(f"{g:>10.0%} {auc:>5} | {mid:>17.0f} | {G[:, K:].sum() / G.sum():>23.0%} | {np.mean(lost):>6.0%}")
