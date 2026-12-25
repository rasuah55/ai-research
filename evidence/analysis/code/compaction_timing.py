#!/usr/bin/env python3
"""When does shortening a long AI conversation pay for itself, at December 2026 list prices?

Every turn re-reads the whole conversation at the cached price. Shortening it costs one full re-read, the summary written
as output, and storing the summary again. After that every turn is cheaper. Growth per turn = new text added each turn.

Best size to shorten at (minimises average cost per turn), growing from S to L by d tokens per turn:
    average cost per turn = read*(L+S)/2 + (S*(out+write) + L*read) * d/(L-S)
    L* = S + sqrt(2*d*(S*(out+write)/read + S))        (derived; checked against brute force below)
"""
import math
P = {  # $ per million tokens: cached read, cache write (5 min), output. Vendor price page, 23 Dec 2026
    "Fable 5.2": (0.20, 10.0, 40.0), "Opus 5.6": (0.20, 5.0, 20.0), "Sonnet 5.6": (0.10, 2.5, 10.0), "Haiku 5.5 (to 100k)": (0.01, 0.125, 0.5)}


def per_turn(L, S, d, r, w, o):
    return (r * (L + S) / 2 + (S * (o + w) + L * r) * d / (L - S)) / 1e6


def best(S, d, r, w, o):
    return S + math.sqrt(2 * d * (S * (o + w) / r + S))


print(f"{'model':<22}{'summary':>9}{'new/turn':>10}{'best size to':>14}{'cost/turn':>11}{'at 50k':>9}{'at 100k':>9}{'at 200k':>9}{'at 400k':>9}   (extra cost against the best)")
print(f"{'':<22}{'tokens':>9}{'tokens':>10}{'shorten at':>14}{'there':>11}")
for m, (r, w, o) in P.items():
    for S, d in ((5000, 2000), (10000, 2000), (10000, 6000), (30000, 6000)):
        L = best(S, d, r, w, o); c = per_turn(L, S, d, r, w, o)
        brute = min(range(int(S * 1.2), 3_000_000, 500), key=lambda x: per_turn(x, S, d, r, w, o))
        assert abs(brute - L) / L < 0.02, (brute, L)
        rel = "".join(f"{per_turn(x, S, d, r, w, o) / c - 1:>+9.0%}" if x > S else f"{'':>9}" for x in (50000, 100000, 200000, 400000))
        print(f"{m:<22}{S:>9,}{d:>10,}{L:>14,.0f}{c:>11.4f}{rel}")

print("\nTurns left needed before shortening pays back (150,000 tokens down to 10,000):")
for m, (r, w, o) in P.items():
    N, S = 150000, 10000
    t = (S * (o + w) + N * r) / ((N - S) * r)
    print(f"  {m:<22} {t:5.1f} turns" + ("   (above 100k Haiku costs five times as much, so pays back sooner)" if "Haiku" in m else ""))

print("\nShare of facts still there after k rounds of re-summarising, if each round keeps q of them:")
print("   q \\ k " + "".join(f"{k:>7}" for k in (1, 2, 3, 5, 8)))
for q in (0.95, 0.9, 0.8, 0.6):
    print(f"   {q:>5.0%} " + "".join(f"{q**k:>7.0%}" for k in (1, 2, 3, 5, 8)))
print("   A fact written to a file before shortening stays at 100%.")
