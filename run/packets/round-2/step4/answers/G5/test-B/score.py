"""score.py RESULTS.jsonl: share right per arm, pairs against `none`, exact McNemar, cost."""
import json, sys
from math import comb
R = [json.loads(l) for l in open(sys.argv[1])]; arms = list(R[0]["arms"])
def p(b, c): n = b + c; return min(1, 2 * sum(comb(n, k) for k in range(min(b, c) + 1)) / 2**n) if n else 1
def pair(x, y, S=R):
    S = [r for r in S if x in r["arms"] and y in r["arms"]]
    b = sum(bool(r["arms"][x]["right"]) and not r["arms"][y]["right"] for r in S); c = sum(bool(r["arms"][y]["right"]) and not r["arms"][x]["right"] for r in S)
    return f"gained {b}, lost {c}, p={p(b, c):.3f}"
for a in arms:
    V = [r["arms"][a] for r in R if a in r["arms"]]; k = sum(bool(v["right"]) for v in V)
    print(f"{a:11} {k}/{len(V)} = {100*k/len(V):.0f}%  no answer {sum(v['right'] is None for v in V)}  ${sum(v['cost'] or 0 for v in V):.2f}  out/run {sum(v['out'] or 0 for v in V)//len(V)}  vs none: {pair(a, 'none')}")
for x, y in (("fit", "late_fit"), ("late_fit", "late_check"), ("fit", "generic")):
    if x in arms and y in arms: print(x, "over", y, pair(x, y))
print("total $%.2f" % sum(v["cost"] or 0 for r in R for v in r["arms"].values()))
