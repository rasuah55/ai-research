"""run.py DOCUMENTS ARM...   Test 2: 40 questions, each on one document of about 15,000 tokens. ARMS: haiku-low, haiku-high, sonnet-low, opus-low.
With the documents of the second set (made by harder.py), it runs those 200 questions and writes to answers-harder.jsonl. There, haiku-high only gets
the questions that haiku-low got wrong at least once: they are the only ones that say anything about stepping up.

The documents aren't in this public folder, only where they start and end (questions.json). DOCUMENTS is the private file with the full text.
The runs of one model on one document go one after the other, so that the document is paid for once and re-read cheaply.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from ask import Log, number, run

CAP = {"questions": 6.0, "harder": 3.0}   # $9 in all. The tenth dollar went to test 1
SYSTEM = "You answer questions about a document."
ASK = "<document>\n{d}\n</document>\n\nQuestion: {q}\n\nReply with the number only."
RUNS = {"haiku-low": 10, "haiku-high": 5, "sonnet-low": 5, "opus-low": 5}

if __name__ == "__main__":
    docs = {x["id"]: x["doc"] for x in json.load(open(sys.argv[1]))}; which = "harder" if "h001" in docs else "questions"
    Q = json.load(open(f"{HERE}/{which}.json")); log = Log(f"{HERE}/answers{'-harder' if which == 'harder' else ''}.jsonl", CAP[which])
    if which == "harder" and "haiku-low" not in sys.argv[2:]:
        by = {x["id"]: x for x in Q}; wrong = {r["item"] for r in log.rows if r["arm"] == "haiku-low" and "error" not in r and not (abs((number(r["answer"]) or 0) - by[r["item"]]["exact"]) <= .5 * 10 ** -by[r["item"]]["places"] + 1e-9)}
        Q = [x for x in Q if x["id"] in wrong]; print(len(Q), "questions that haiku-low got wrong at least once")
    run([[(arm, x["id"], k, *arm.split("-"), SYSTEM, ASK.format(d=docs[x["id"]], q=x["question"]), True) for k in range(1, RUNS[arm] + 1)] for arm in sys.argv[2:] for x in Q], log)
