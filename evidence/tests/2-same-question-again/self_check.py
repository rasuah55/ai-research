"""self_check.py DOCS HARDER_DOCS - extra, added after the first results: does Haiku catch its own mistakes?

Every question that Haiku at low effort got wrong at least once, in both sets, gives a real wrong answer (its most common one). Haiku then sees the document,
the question and a proposed answer, and says whether that answer is right. The right answers, plus those of all 40 hand-written questions, show the false alarms.
"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path[:0] = [HERE, os.path.dirname(HERE)]
from ask import Log, number, run, verdict
ASK = "<document>\n{d}\n</document>\n\nQuestion: {q}\n\nProposed answer: {a}\n\nIs the proposed answer right, according to the document? Answer with one word: yes or no."
SETS = [("answers.jsonl", "questions.json"), ("answers-harder.jsonl", "harder.json")]
SKIP = {"q39", "h017"}   # q39: "15.8" is a fair second reading of the question (relative fall). h017: "600" is only a lost decimal point


def cases():
    out = []
    for af, qf in SETS:
        Q = json.load(open(f"{HERE}/{qf}")); wrong = collections.defaultdict(collections.Counter)
        by = {x["id"]: x for x in Q}
        for r in map(json.loads, open(f"{HERE}/{af}")):
            if r["arm"] != "haiku-low" or "error" in r: continue
            x, n = by[r["item"]], number(r["answer"]); near = .5 * 10 ** -x["places"] + 1e-9
            ok = n is not None and (abs(n - x["exact"]) <= near or (0 < x["exact"] < 1 and x["places"] >= 2 and abs(n - 100 * x["exact"]) <= 100 * near))
            if not ok and n is not None and r["item"] not in SKIP: wrong[r["item"]][n] += 1
        for x in Q:
            if x["id"] in wrong: n, times = wrong[x["id"]].most_common(1)[0]; out.append((x["id"] + "-wrong", x, f"{n:.10g}", sum(wrong[x["id"]].values())))
            if x["id"] in wrong or x["id"][0] == "q": out.append((x["id"] + "-right", x, f"{x['answer']:.10g}", 0))
    return out


if __name__ == "__main__":
    C = cases()
    if len(sys.argv) > 2:
        docs = {x["id"]: x["doc"] for f in sys.argv[1:3] for x in json.load(open(f))}; log = Log(f"{HERE}/answers-self-check.jsonl", 0.6)
        run([[(f"check-{e}", i, k, "haiku", e, "You check answers against a document.", ASK.format(d=docs[x["id"]], q=x["question"], a=a), True) for e in ("low", "high") for k in (1, 2, 3)] for i, x, a, _ in C], log)
    got = collections.defaultdict(list)
    for r in map(json.loads, open(f"{HERE}/answers-self-check.jsonl")):
        if "error" not in r: got[r["arm"], r["item"]].append(verdict(r["answer"]))
    W = [c for c in C if c[0].endswith("wrong")]; G = [c for c in C if c[0].endswith("right")]; print(f"{len(W)} real wrong answers, {len(G)} right ones, three runs each")
    for e in ("check-low", "check-high"):
        c = [sum(v is False for v in got[e, i]) / len(got[e, i]) for i, *_ in W]; f = [sum(v is False for v in got[e, i]) / len(got[e, i]) for i, *_ in G]
        often = [x for x, w in zip(c, W) if w[3] >= 3]; heavy = sum(x * w[3] for x, w in zip(c, W)) / sum(w[3] for w in W)
        print(f"   {e}: wrong answers caught {100 * sum(c) / len(c):.0f}% (weighted by how often the mistake was made {100 * heavy:.0f}%; the {len(often)} stubborn ones {100 * sum(often) / len(often):.0f}%), right answers rejected {100 * sum(f) / len(f):.0f}%")
        print("      wrong answers it let through at least once: " + ", ".join(f"{w[0][:-6]} ({w[2]}, {sum(v is not False for v in got[e, w[0]])} of 3)" for x, w in zip(c, W) if x < 1))
