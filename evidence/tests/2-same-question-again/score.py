"""score.py [ANSWERS QUESTIONS] - test 2: how often the same question flips, whether the retry formula holds, and what a step up brings."""
import collections, json, os, sys
from itertools import combinations
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.dont_write_bytecode = True
from ask import number
A, QS = (sys.argv[1:3] if len(sys.argv) > 2 else (f"{HERE}/answers.jsonl", f"{HERE}/questions.json"))
Q = {x["id"]: x for x in json.load(open(QS))}; rows = [r for r in map(json.loads, open(A)) if "error" not in r]


def right(x, answer):
    n = number(answer); near = .5 * 10 ** -x["places"] + 1e-9
    return n is not None and (abs(n - x["exact"]) <= near or (0 < x["exact"] < 1 and x["places"] >= 2 and abs(n - 100 * x["exact"]) <= 100 * near))


R = collections.defaultdict(dict); money = collections.defaultdict(list); said = collections.defaultdict(list)
for r in rows: R[r["arm"], r["item"]][r["run"]] = right(Q[r["item"]], r["answer"]); money[r["arm"]].append((r["reread"] > 0, r["usd"], r["out"])); said[r["arm"], r["item"]].append(r["answer"].split("\n")[-1][:24])
arms = [a for a in ("haiku-low", "haiku-high", "sonnet-low", "opus-low") if any(k[0] == a for k in R)]; mean = lambda v: sum(v) / len(v) if v else float("nan")
def tries(a): return [list(R[a, q].values()) for q in Q if (a, q) in R]


print(f"{len(rows)} answers to {len(Q)} questions\n")
print(f"{'':12s}{'right':>7s}   " + "".join(f"{k:>7s}" for k in dict.fromkeys(x["kind"] for x in Q.values())) + "   flips in 5 runs   first five   two runs disagree   one answer costs: first, repeat")
for a in arms:
    t = tries(a); by = [mean([mean(list(R[a, q].values())) for q in Q if Q[q]["kind"] == k and (a, q) in R]) for k in dict.fromkeys(x["kind"] for x in Q.values())]
    flip = mean([1 - (comb(sum(v), 5) + comb(len(v) - sum(v), 5)) / comb(len(v), 5) for v in t if len(v) >= 5]); two = mean([2 * sum(v) * (len(v) - sum(v)) / (len(v) * (len(v) - 1)) for v in t]); f5 = [len(set(v[:5])) > 1 for v in t]
    first = [m[1] for m in money[a] if not m[0]]; again = [m[1] for m in money[a] if m[0]]
    print(f"{a:12s}{100 * mean([mean(v) for v in t]):6.1f}%   " + "".join(f"{100 * b:6.0f}%" for b in by) + f"{100 * flip:15.1f}%{sum(f5):9d} of {len(f5)}{100 * two:18.1f}%{'':12s}${mean(first) if first else 0:.4f}, ${mean(again) if again else 0:.4f}")
print("\nOne run per case: how far a score moves from one run to the next, only because the questions are asked again")
for a in arms:
    t = tries(a); n = min(map(len, t)); s = [100 * mean([v[k] for v in t]) for k in range(n)]; print(f"   {a:12s} " + " ".join(f"{x:.0f}%" for x in s) + f"   lowest to highest {max(s) - min(s):.1f} points")
print("\nThe retry formula: p (share right) and r (how strongly two tries go together) come from pairs of tries. Then: chance that the next try is right after k wrong ones")
for a in arms:
    t = tries(a); p = mean([mean(v) for v in t]); both = mean([sum(v) * (sum(v) - 1) / (len(v) * (len(v) - 1)) for v in t])
    if not 0 < p < 1: continue
    r = (both - p * p) / (p * (1 - p)); s = (1 - r) / r if r > 0 else float("inf"); hard = sum(len(v) - sum(v) >= 3 for v in t); print(f"   {a}: p = {100 * p:.1f}%, r = {r:.2f}. Questions with three or more wrong answers: {hard}")
    for k in range(1, min(map(len, t)) - 1):
        w = [comb(len(v) - sum(v), k) / comb(len(v), k) for v in t]; hit = [x * sum(v) / (len(v) - k) for x, v in zip(w, t)]
        if sum(w) > 0 and k in (1, 2, 3, 4, 6): print(f"      after {k} wrong: formula {100 * p * s / (s + k):5.1f}%, measured {100 * sum(hit) / sum(w):5.1f}%")
if {"haiku-low", "sonnet-low"} <= set(arms):
    print("\nRetry or step up? On questions where Haiku (low) was wrong, weighted by how often it was wrong, the next answer is right:")
    for k in (1, 2, 3):
        w = {q: comb(len(v) - sum(v), k) / comb(len(v), k) for q in Q for v in [list(R["haiku-low", q].values())]}; tot = sum(w.values())
        if not tot: continue
        same = sum(w[q] * sum(v) / (len(v) - k) for q in Q for v in [list(R["haiku-low", q].values())]) / tot
        print(f"   after {k} wrong: same again {100 * same:.0f}%, " + ", ".join(f"{a} {100 * sum(w[q] * mean(list(R[a, q].values())) for q in Q) / tot:.0f}%" for a in arms if a != "haiku-low"))
if "--detail" in sys.argv:
    for q, x in Q.items():
        v = {a: list(R[a, q].values()) for a in arms if (a, q) in R}
        if any(not all(y) for y in v.values()): print(f"   {q} {x['kind']:6s} answer {x['answer']}: " + "; ".join(f"{a} {sum(y)}/{len(y)}" + ("" if all(y) else f" {sorted(collections.Counter(s for s, ok in zip(said[a, q], y) if not ok).items(), key=lambda z: -z[1])[:3]}") for a, y in v.items()))
