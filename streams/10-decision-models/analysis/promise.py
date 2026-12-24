"""How many labelled examples before you may trust a cut-off, and what sorting costs. Own sums.
Run: python3 promise.py"""
from math import comb
def need(target, errs, conf=.95):
    n = errs + 1
    while sum(comb(n, k) * (1 - target)**k * target**(n - k) for k in range(errs + 1)) > 1 - conf: n += 1
    return n
print("Accepted answers you must check by hand to say, 95% sure, that at least this share is right:")
print(f"{'promise':>8}" + "".join(f"{e:>3} wrong" for e in range(4)))
for t in (.8, .9, .95, .99): print(f"{t:>8.0%}" + "".join(f"{need(t,e):>9}" for e in range(4)))
print("\nCost of sorting 1,000 items of 800 tokens (dollars; answers of about 10 tokens where charged):")
for m, i, o in (("Jev 1.16, list price", .042, 0), ("Gemini Decision 2 or GPT-6 Luna decisions", .10, 0), ("Haiku 5.5, one-word answer", .10, .5), ("Sonnet 5.6, one-word answer", 2, 10)): print(f"  {m:<44}{(1000*800*i+1000*10*o)/1e6:.3f}")
print("\nGrading one output of 3,000 tokens with 25 yes/no lines of 40 tokens:")
print(f"  all lines in one request, decision model at $0.10: ${(3000+25*40)*.1/1e6:.5f};  one line per call, Haiku: ${25*(3040*.1+10*.5)/1e6:.4f}")
