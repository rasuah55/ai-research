"""run.py DOCUMENTS ARM...   Test 2: 40 questions, each on one document of about 15,000 tokens. ARMS: haiku-low, haiku-high, sonnet-low, opus-low.

The documents aren't in this public folder, only where they start and end (questions.json). DOCUMENTS is the private file with the full text.
The runs of one model on one document go one after the other, so that the document is paid for once and re-read cheaply.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from ask import Log, run

CAP = 10.0
SYSTEM = "You answer questions about a document."
ASK = "<document>\n{d}\n</document>\n\nQuestion: {q}\n\nReply with the number only."
RUNS = {"haiku-low": 10, "haiku-high": 5, "sonnet-low": 5, "opus-low": 5}

if __name__ == "__main__":
    docs = {x["id"]: x["doc"] for x in json.load(open(sys.argv[1]))}; Q = json.load(open(f"{HERE}/questions.json")); log = Log(f"{HERE}/answers.jsonl", CAP)
    run([[(arm, x["id"], k, *arm.split("-"), SYSTEM, ASK.format(d=docs[x["id"]], q=x["question"]), True) for k in range(1, RUNS[arm] + 1)] for arm in sys.argv[2:] for x in Q], log)
