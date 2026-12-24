"""our_lines.py LINES [ARM...] - extra for test 1: 200 lines from our own reports, as they stood before the second reading.

The 100 claims of test 1 were caught by every model, so they can't show where Haiku stops being good enough. Here nothing was picked by hand:
all 67 faulty lines whose evidence a script could place inside 15,000 tokens of the source, and 133 lines drawn from those the second reading found right.
LINES is the private file with the source texts. ARMS:
  haiku-high   three runs, 15,000 tokens of the source
  haiku-short  one run, only the passages that hold the evidence (about 1,900 characters, cut out by a script)
  opus-short   one run, the same passages, all 67 faulty lines and the first 63 right ones (the list is in random order)
"""
import collections, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(HERE))
from ask import Log, run, verdict
ASK = """<document>
{d}
</document>

<line>
{l}
</line>

The line comes from a report. The words in [square brackets] carry the link to the source, and the document above is a part of that source. Judge only what the line says about this source. Leave out the report's own verdicts and advice, and anything taken from elsewhere.

Does the document fully support it, with every number, direction, comparison and condition right, and nothing stated more broadly than the document allows? Answer with one word: yes or no."""
SYSTEM = "You check the lines of a report against their sources."
items = json.load(open(f"{HERE}/our_lines.json"))


def answers(arm):
    got = collections.defaultdict(list)
    for r in map(json.loads, open(f"{HERE}/answers-our-lines.jsonl")):
        if r["arm"] == arm and "error" not in r: got[r["item"]].append(verdict(r["answer"]) is False)
    return got


def score(arm):
    got = answers(arm)
    S = [x for x in items if x["id"] in got]; F = [x for x in S if x["verdict"] != "right"]; G = [x for x in S if x["verdict"] == "right"]
    if not F or not G: return
    n = min(map(len, got.values())); mean = lambda v: 100 * sum(v) / len(v); rng = random.Random(2)
    def spread(X, f): v = sorted(mean([f(got[rng.choice(X)["id"]]) for _ in X]) for _ in range(2000)); return f"{v[100]:.0f} to {v[1899]:.0f}"
    one = lambda v: sum(v) / len(v); print(f"\n{arm}: {len(F)} faulty lines, {len(G)} right ones, {n} run{'s' if n > 1 else ''}")
    for name, f in [("one answer", one)] + ([("any of three says no", lambda v: any(v)), ("two of three say no", lambda v: sum(v) >= 2), ("all three say no", lambda v: all(v))] if n >= 3 else []):
        print(f"   {name:22s} caught {mean([f(got[x['id']]) for x in F]):3.0f}% ({spread(F, f)}): said too much {mean([f(got[x['id']]) for x in F if x['verdict'] == 'overstated']):3.0f}%, plainly wrong {mean([f(got[x['id']]) for x in F if x['verdict'] == 'wrong']):3.0f}%   |   right lines rejected {mean([f(got[x['id']]) for x in G]):3.0f}% ({spread(G, f)})")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        full = {x["id"]: x for x in json.load(open(sys.argv[1]))}; log = Log(f"{HERE}/answers-our-lines.jsonl", 2.2)  # keeps both tests together under $14
        for arm in sys.argv[2:]:
            model, runs, cache, text = {"haiku-high": ("haiku", 3, True, "doc"), "opus-short": ("opus", 1, False, "short"), "haiku-short": ("haiku", 1, False, "short")}[arm]
            some = [x for x in items if x["verdict"] != "right"] + [x for x in items if x["verdict"] == "right"][:63] if model == "opus" else items
            run([[(arm, x["id"], k, model, "low" if model == "opus" else "high", SYSTEM, ASK.format(d=full[x["id"]][text], l=x["line"]), cache) for k in range(1, runs + 1)] for x in some], log)
    for arm in ("haiku-high", "haiku-short", "opus-short"): score(arm)
    H, O = answers("haiku-high"), answers("opus-short")
    if O:
        S = [x for x in items if x["id"] in O]; part = lambda faulty: [sum(H[x["id"]]) / len(H[x["id"]]) * O[x["id"]][0] for x in S if (x["verdict"] != "right") == faulty]
        up = [sum(H[x["id"]]) / len(H[x["id"]]) for x in S if x["verdict"] == "right"]; c, f = part(True), part(False)
        print(f"\nHaiku first (whole text), Opus decides what it rejects: caught {100 * sum(c) / len(c):.0f}%, right lines rejected {100 * sum(f) / len(f):.0f}% ({len(c)} faulty, {len(f)} right; {100 * sum(up) / len(up):.0f}% of the right ones go up)")
