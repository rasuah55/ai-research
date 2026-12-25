"""score.py - test 1: how many faulty claims each check catches, how many correct ones it rejects, and whether it passes the marks set beforehand."""
import collections, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.dont_write_bytecode = True
from ask import verdict
items = {x["id"]: x for x in json.load(open(f"{HERE}/items.json"))}; rows = [json.loads(l) for l in open(f"{HERE}/answers.jsonl")]; rows = [r for r in rows if "error" not in r and "item" in r and "-" in r["item"]]
OUT = set(json.load(open(f"{HERE}/wrong_keys.json"))) if os.path.exists(f"{HERE}/wrong_keys.json") else set()
got = collections.defaultdict(dict); usd = collections.Counter(); odd = 0
for r in rows:
    got[r["arm"], r["item"]][r["run"]] = v = verdict(r["answer"]); usd[r["arm"]] += r["usd"]; odd += v is None
full = lambda a: all(got.get((a, i + s)) for i, x in items.items() if x["set"] == "score" for s in ("-right", "-wrong"))
arms = [a for a in ("plain-low", "plain-high", "list1", "list2", "list3", "fixed1", "fixed2", "fixed3", "sonnet-low", "opus-low", "whole-low", "whole-high") if full(a)]


def rejects(arm, item, how="mean"):
    """Share of runs that reject the claim. A checklist rejects when one line gets a no."""
    v = list(got[arm, item].values())
    if arm[:4] in ("list", "fixe"): return float(sum(not x for x in v) >= {"two": 2, "three": 3}.get(how, 1))
    no = [not x for x in v]
    return {"mean": sum(no) / len(no), "any": float(any(no)), "most": float(sum(no) * 2 > len(no)), "all": float(all(no))}[how]


def score(arms_, ids, how="mean"):
    f = [sum(rejects(a, i + "-wrong", how) for a in arms_) / len(arms_) for i in ids if i + "-wrong" not in OUT]; c = [sum(rejects(a, i + "-right", how) for a in arms_) / len(arms_) for i in ids if i + "-right" not in OUT]
    return 100 * sum(f) / len(f), 100 * sum(c) / len(c), 100 * (sum(f) + len(c) - sum(c)) / (len(f) + len(c))


def spread(fn, ids, n=2000):
    rng = random.Random(1); v = sorted(fn([rng.choice(ids) for _ in ids]) for _ in range(n)); return f"{v[int(.05 * n)]:.0f} to {v[int(.95 * n)]:.0f}"


test = [i for i, x in items.items() if x["set"] == "score"]; real = [i for i in test if items[i]["kind"] == "real"]; plan = [i for i in test if i not in real]
print(f"{len(rows)} answers, {odd} without a yes or no. Scored on {len(test)} pairs: {len(real)} with a real fault, {len(plan)} with a planted one. Left out for a wrong key: {sorted(OUT) or 'none'}\n")
print(f"{'':26s}{'caught':>8s}{'(90% range)':>13s}{'rejected':>10s}{'(90% range)':>13s}{'judged':>8s} |{'caught, by fault':>34s} | rejected | cost of")
print(f"{'':26s}{'faulty':>8s}{'':>13s}{'correct':>10s}{'':>13s}{'right':>8s} |{'real':>7s}{'number':>8s}{'direct.':>8s}{'condition':>11s} | real set | one check")
def line(name, a, how="mean", calls=1):
    f, c, j = score(a, test, how); k = [score(a, [i for i in test if items[i]["kind"] == t], how)[0] for t in ("real", "number", "direction", "condition")]; n = sum(len(got[x, i + s]) for x in a for i in items for s in ("-right", "-wrong") if (x, i + s) in got) ; m = sum((x, i + s) in got for x in a for i in items for s in ("-right", "-wrong"))
    each = sum(usd[x] for x in a) / (m if a[0][:4] in ("list", "fixe") else n) * calls
    print(f"{name:26s}{f:7.0f}%{spread(lambda s: score(a, s, how)[0], test):>13s}{c:9.0f}%{spread(lambda s: score(a, s, how)[1], test):>13s}{j:7.0f}% |{k[0]:6.0f}%{k[1]:7.0f}%{k[2]:7.0f}%{k[3]:10.0f}% |{score(a, real, how)[1]:8.0f}% | ${each:.5f}")
for a in arms: line(a, [a])
for g in ("list", "fixed"):
    if g + "3" in arms: line(f"{g}s, average of three", [g + n for n in "123"])
print()
for a in ("plain-low", "plain-high", "whole-low", "whole-high", "sonnet-low"):
    if a in arms and len(got[a, test[0] + "-right"]) >= 3: line(a + ", any of 3 no", [a], "any", 3); line(a + ", 2 of 3 no", [a], "most", 3); line(a + ", all 3 no", [a], "all", 3)
for g in ("list", "fixed"):
    if g + "3" in arms: line(f"{g}s, two lines say no", [g + n for n in "123"], "two"); line(f"{g}s, three lines say no", [g + n for n in "123"], "three")
if "fixed3" in arms:
    gain = lambda s: score(["fixed1", "fixed2", "fixed3"], s)[2] - score(["plain-low"], s)[2]; print(f"\nRepaired checklist minus plain question, claims judged right: {gain(test):+.1f} points (90% range {spread(gain, test)}). Mark: +10")
print("\nThe same claim asked again: share of claims where the runs don't all agree")
for a in ("plain-low", "plain-high", "whole-low", "whole-high", "sonnet-low", "opus-low"):
    if a in arms: v = [set(got[a, i + s].values()) for i in items for s in ("-right", "-wrong")]; print(f"   {a:12s} {100 * sum(len(x) > 1 for x in v) / len(v):.0f}% of 100 claims")
if "opus-low" in arms:
    print("\nEvery Sonnet and Opus run disagrees with our key (to be read again):"); [print("  ", i + s) for i in items for s in ("-right", "-wrong") if {(not v) for a in ("sonnet-low", "opus-low") for v in got[a, i + s].values()} == {s == "-right"}]
if "--lines" in sys.argv:
    L = json.load(open(f"{HERE}/checklists.json")); print("\nEach checklist line: how often it says no to a correct claim, and to a faulty one")
    for a in L:
        if a in arms:
            for k, t in enumerate(L[a], 1): print(f"   {a} line {k}: {100 * sum(got[a, i + '-right'][k] is False for i in test) / len(test):3.0f}% {100 * sum(got[a, i + '-wrong'][k] is False for i in test) / len(test):4.0f}%   {t[:110]}")
if "--detail" in sys.argv:
    print("\nWhat plain-low (three runs), plain-high, the repaired lists, Sonnet and Opus missed or wrongly rejected, share of runs")
    for i in test:
        for s in ("-right", "-wrong"):
            v = [abs((s == "-wrong") - rejects(a, i + s)) for a in arms]
            if any(v): print(f"   {i + s:10s} {items[i]['kind']:10s} " + "  ".join(f"{a} {x:.1f}" for a, x in zip(arms, v) if x))
