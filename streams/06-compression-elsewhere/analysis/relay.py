"""Relaying facts, many short reports or few long ones, and a compactor that runs every turn. Own sums.
Run: python3 relay.py"""
import numpy as np
print("1. Share of facts left after repeated rewriting, by the share kept each time")
print("   kept per rewrite " + "".join(f"{r:>8}" for r in (1, 2, 3, 5, 10)))
for k in (.98, .95, .90, .80): print(f"   {k:>16.0%} " + "".join(f"{k**r:>8.0%}" for r in (1, 2, 3, 5, 10)))
print("\n2. Fixed total length: how many workers? Error left for the decider (0 = perfect, 1 = knows nothing).")
print("   Each worker sees the truth plus own noise, reports R/L bits, and nobody compares notes. Part of the noise can be shared by all.")
def D(L, R, noise, shared):
    own = noise * (1 - shared); v = 1 + noise; q = v / (2 ** (2 * R / L) - 1)
    e = noise * shared + (own + q) / L; return e / (1 + e)
Ls = (1, 2, 3, 5, 10, 20, 50)
for noise, name in ((.1, "good workers (noise 0.1)"), (1, "poor workers (noise 1)")):
    for shared in (0, .4):
        for R in (6, 24):
            d = [D(L, R, noise, shared) for L in Ls]; print(f"   {name}, shared {shared:.0%}, {R:>2} bits: " + "  ".join(f"{L}:{x:.3f}" for L, x in zip(Ls, d)) + f"   best {Ls[int(np.argmin(d))]}")
print("\n3. A cheap model rewrites the context every turn. One call's input cost in dollars.")
P = {"Fable 5.2": (8, .20), "Opus 5.6": (4, .20), "Sonnet 5.6": (2, .10), "Haiku 5.5": (.10, .01)}
for m, (fresh, cached) in P.items():
    a, b = 60000 * cached / 1e6, 4000 * fresh / 1e6; h = 60000 * .10 / 1e6 + 4000 * .5 / 1e6
    print(f"   {m:<11} 60,000 cached {a:.4f} | 4,000 fresh {b:.4f} | plus Haiku reading 60,000 fresh and writing 4,000: {b+h:.4f} ({(b+h)/a:.1f}x) | even when cached history passes {b/cached*1e6:,.0f} tokens without the helper, {(b+h)/cached*1e6:,.0f} with it")
print("\n4. 'Shorten at 60 to 75% of the window', cost of one cached re-read on Opus:")
for w in (200000, 1000000): print(f"   window {w:,}: {.6*w:,.0f} to {.75*w:,.0f} tokens, ${.6*w*.2/1e6:.3f} to ${.75*w*.2/1e6:.3f} a call")
