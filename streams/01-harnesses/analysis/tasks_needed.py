"""How many tasks a home test needs before a harness gap of a given size can be seen.
Paired design: both harnesses do the same tasks once. 'flip' = share of tasks whose result differs
between two arms by chance alone (2610.04433 reports a median of 13% on hard coding tasks for reruns).
Exact two-sided sign test on the tasks that differ, 5% level, simulated.
"""
import random
from math import comb
random.seed(7)
def p2(a, b):
    n = a + b
    if n == 0: return 1.0
    k = min(a, b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)
CACHE = {}
def power(n, gap, flip, sims=3000):
    up, down = flip / 2 + gap, flip / 2     # tasks won, tasks lost
    hit = 0
    for _ in range(sims):
        a = b = 0
        for _ in range(n):
            r = random.random()
            if r < up: a += 1
            elif r < up + down: b += 1
        if (a, b) not in CACHE: CACHE[(a, b)] = p2(a, b)
        hit += CACHE[(a, b)] < 0.05
    return hit / sims
for flip in (0.13, 0.25):
    print(f"chance flips {flip:.0%}")
    for gap in (0.05, 0.10, 0.15, 0.20):
        print(f"  true gap {gap:.0%}: " + ", ".join(f"{n} tasks {power(n, gap, flip):.0%}" for n in (20, 50, 100, 200, 400)))
