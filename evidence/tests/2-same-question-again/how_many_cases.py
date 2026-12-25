"""how_many_cases.py - what the measured flips mean for a comparison of two set-ups (idea E1). No model calls: it redraws from the saved answers.

Haiku at low effort was right on about 88% of the 40 questions, Haiku at high effort on about 96%. That gap is real. How often would a small trial have shown it?
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): sys.argv = sys.argv[:1]; sys.path.insert(0, HERE); from score import Q, R
rng = random.Random(11); N = 40000; ids = list(Q); rate = {a: [sum(R[a, q].values()) / len(R[a, q]) for q in ids] for a in ("haiku-low", "haiku-high", "sonnet-low")}


def trial(a, b, cases, runs):
    """Both set-ups on the same randomly drawn questions. Returns the difference in points (b minus a)."""
    d = 0
    for _ in range(cases):
        k = rng.randrange(len(ids)); d += sum(rng.random() < rate[b][k] for _ in range(runs)) - sum(rng.random() < rate[a][k] for _ in range(runs))
    return 100 * d / (cases * runs)


print("1. Haiku low against ITSELF: how often the two look at least 10 points apart, although nothing differs")
for cases in (8, 15, 30, 40, 100): print(f"   {cases:3d} cases: " + "   ".join(f"{r} run{'s' if r > 1 else ' '} each {100 * sum(abs(trial('haiku-low', 'haiku-low', cases, r)) >= 10 for _ in range(N // cases)) / (N // cases):3.0f}%" for r in (1, 3, 5)))
print("\n2. Haiku low against Haiku high (truly 8 points better): the better one comes out ahead / level / behind")
for cases in (8, 15, 30, 40, 100):
    row = []
    for r in (1, 3, 5):
        t = [trial("haiku-low", "haiku-high", cases, r) for _ in range(N // cases)]; row.append(f"{r} run{'s' if r > 1 else ' '} each {100 * sum(x > 0 for x in t) / len(t):3.0f} / {100 * sum(x == 0 for x in t) / len(t):2.0f} / {100 * sum(x < 0 for x in t) / len(t):2.0f}%")
    print(f"   {cases:3d} cases: " + "    ".join(row))
print("\n3. Two trials with the same number of answers, 40: which shows the better one more often?")
for cases, r in ((40, 1), (13, 3), (8, 5)):
    t = [trial("haiku-low", "haiku-high", cases, r) for _ in range(4000)]; print(f"   {cases} cases, {r} run{'s' if r > 1 else ''} each: ahead in {100 * sum(x > 0 for x in t) / len(t):.0f}%")
