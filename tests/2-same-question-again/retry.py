"""retry.py - both question sets of test 2 together, Haiku at low effort, ten tries each: does the retry formula hold, and is a step up better?

Formula (report 03): chance that the next try is right after k wrong ones = p * s / (s + k), s = (1 - r) / r.
p = share right, r = how strongly two tries on the same question go together. Both come from pairs of tries only.
"""
import json, os, random, sys
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
import contextlib, io
def load(a, q):
    with contextlib.redirect_stdout(io.StringIO()):
        sys.argv = ["score.py", f"{HERE}/{a}", f"{HERE}/{q}"]; sys.path.insert(0, HERE); sys.modules.pop("score", None); import score
    return score.R, score.Q
SETS = [load("answers.jsonl", "questions.json"), load("answers-harder.jsonl", "harder.json")]
low = [[(sum(R["haiku-low", q].values()), len(R["haiku-low", q])) for q in Q] for R, Q in SETS]; mean = lambda v: sum(v) / len(v)


def fit(t):
    p = mean([a / n for a, n in t]); both = mean([a * (a - 1) / (n * (n - 1)) for a, n in t]); return p, (both - p * p) / (p * (1 - p))


def after(t, k):   # chance that the next try is right after k wrong ones, over every order of the ten tries
    w = [comb(n - a, k) / comb(n, k) for a, n in t]; return sum(x * a / (n - k) for x, (a, n) in zip(w, t)) / sum(w) if sum(w) else None


formula = lambda p, r, k: p * ((1 - r) / r) / ((1 - r) / r + k)
for name, t in (("40 hand-written questions", low[0]), ("200 questions by script", low[1]), ("both together", low[0] + low[1])):
    p, r = fit(t); print(f"\n{name}: p = {100 * p:.1f}%, r = {r:.2f}, wrong at least three times of ten: {sum(n - a >= 3 for a, n in t)}, never right: {sum(a == 0 for a, n in t)}")
    for k in (1, 2, 3, 4, 5): print(f"   after {k} wrong: formula {100 * formula(p, r, k):5.1f}%, measured {100 * after(t, k):5.1f}%")
rng = random.Random(5); miss = []
for _ in range(4000):
    t = [x for s in low for x in [rng.choice(s) for _ in s]]
    if after(t, 3) is not None: p, r = fit(t); miss.append(100 * (formula(p, r, 3) - after(t, 3)))
miss.sort(); print(f"\nFormula minus measured after three wrong, questions redrawn 4,000 times: middle {miss[len(miss) // 2]:+.1f} points, 90% range {miss[int(.05 * len(miss))]:+.1f} to {miss[int(.95 * len(miss))]:+.1f}; above +5 in {100 * mean([m > 5 for m in miss]):.0f}%")
print("\nWhere Haiku at low effort was wrong, the next answer is right (questions weighted by how often k tries in a row were wrong):")
for k in (1, 2, 3):
    w, hit = [], []
    for (R, Q), t in zip(SETS, low):
        for q, (a, n) in zip(Q, t):
            if n - a >= k: w.append(comb(n - a, k) / comb(n, k)); hit.append((a / (n - k), mean(list(R["haiku-high", q].values()))))
    print(f"   after {k} wrong ({len(w)} questions): same again {100 * sum(x * h[0] for x, h in zip(w, hit)) / sum(w):.0f}%, Haiku at high effort {100 * sum(x * h[1] for x, h in zip(w, hit)) / sum(w):.0f}%")
