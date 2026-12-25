"""chain.py - what comes out if Haiku answers, Haiku checks, and a stronger setting takes over what the check rejects?

No model calls. It puts together the measured answers to the 40 hand-written questions, question by question, so that shared weak spots count.
"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path[:0] = [HERE, os.path.dirname(HERE)]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): sys.argv = ["score.py"]; from score import R, Q, money
from ask import verdict
mean = lambda v: sum(v) / len(v); ids = list(Q); first = {a: mean([m[1] for a_ in [a] for m in money[a_] if not m[0]] or [0]) for a in ("haiku-low", "haiku-high", "sonnet-low", "opus-low")}
first["haiku-high"] = first["haiku-low"] + mean([m[1] for m in money["haiku-high"]]) - mean([m[1] for m in money["haiku-low"] if m[0]])   # it always re-read the text that low had paid for
check = collections.defaultdict(list); each = collections.defaultdict(list)
for r in map(json.loads, open(f"{HERE}/answers-self-check.jsonl")):
    if "error" not in r: check[r["arm"], r["item"]].append(verdict(r["answer"]) is False); each[r["arm"]].append((r["reread"] > 0, r["usd"]))
price = mean([u for again, u in each["check-low"] if not again]); price = {"check-low": price, "check-high": price + mean([u for a, u in each["check-high"]]) - mean([u for a, u in each["check-low"] if a])}
caught = {c: mean([mean(v) for (a, i), v in check.items() if a == c and i.endswith("wrong")]) for c in price}   # used where a wrong answer was not in the self-check


def alone(a): return mean([mean(list(R[a, q].values())) for q in ids]), first[a]
def chain(a, c, b):
    right = cost = up = 0
    for q in ids:
        p = mean(list(R[a, q].values())); f = mean(check[c, q + "-right"]); k = mean(check[c, q + "-wrong"]) if check.get((c, q + "-wrong")) else caught[c]; send = p * f + (1 - p) * k
        right += p * (1 - f) + send * mean(list(R[b, q].values())); up += send; cost += first[a] + price[c] + send * first[b]
    return right / len(ids), cost / len(ids), up / len(ids)


print("40 look-ups, each in about 15,000 tokens. Every step reads the text afresh.\n")
print(f"{'':62s}{'right':>7s}{'cost each':>12s}{'sent up':>10s}")
for a, n in (("haiku-low", "Haiku, low effort"), ("haiku-high", "Haiku, high effort"), ("sonnet-low", "Sonnet, low effort"), ("opus-low", "Opus, low effort")): r, c = alone(a); print(f"{n:62s}{100 * r:6.1f}%{c:11.4f}$")
for a, c, b, n in (("haiku-low", "check-low", "haiku-high", "Haiku low, checked by Haiku low, rejects to Haiku high"), ("haiku-low", "check-high", "haiku-high", "Haiku low, checked by Haiku high, rejects to Haiku high"), ("haiku-high", "check-high", "sonnet-low", "Haiku high, checked by Haiku high, rejects to Sonnet low"), ("haiku-high", "check-high", "opus-low", "Haiku high, checked by Haiku high, rejects to Opus low")):
    r, k, u = chain(a, c, b); print(f"{n:62s}{100 * r:6.1f}%{k:11.4f}${100 * u:9.1f}%")
