"""What our own helpers cost and how much they found, from this repository's logs. Run again at any time.

1. Findings and cost per model.  2. Two helpers on the same question: how much do they overlap, and how many
sources are probably still unseen (Chapman's capture-recapture estimate)?  3. How many sources more than one topic found.
"""
import collections, glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
claims = []
for p in sorted(glob.glob(ROOT + "/streams/*/claims/*.jsonl")):
    for l in open(p):
        if l.strip():
            c = json.loads(l); c["stream"] = p.split("/")[-3][:2]; c["who"] = os.path.basename(p)[:-6]; claims.append(c)


def model(c):
    w = c["who"].lower()
    if w.startswith("lead"): return "opus"
    if w.startswith(("read", "skept", "dig")) or w.endswith("-s"): return "sonnet"
    return "haiku"


def key(c):
    s = str(c.get("source") or c.get("url") or "")
    m = re.search(r"\d{4}\.\d{4,5}", s)
    return m.group(0) if m else re.sub(r"^https?://(www\.)?|[?#].*$|/$", "", s.lower())


usd, runs = collections.Counter(), collections.Counter()
costed = set()
for p in glob.glob(ROOT + "/streams/*/cost.json"):
    c = json.load(open(p)); costed.add(p.split("/")[-2][:2])
    for part in c["parts"].values():
        for h in part["helpers"]: usd[h["model"]] += h["usd"]; runs[h["model"]] += 1
print("1. Findings and cost per model (topics with a cost record: %s)" % ", ".join(sorted(costed)))
for m in ("haiku", "sonnet"):
    cs = [c for c in claims if model(c) == m and c["stream"] in costed]
    if cs and usd[m]:
        v = sum(c["status"] == "verified" for c in cs); src = len({key(c) for c in cs})
        print(f"   {m:7} {runs[m]:3} helpers  ${usd[m]:6.2f}  {len(cs):5} findings  {100*v/len(cs):3.0f}% with a checked quote  {src:4} sources  "
              f"{100*usd[m]/len(cs):5.1f} cents a finding  {100*usd[m]/max(src,1):5.1f} cents a source")

print("2. The same question, asked twice")
by = collections.defaultdict(set)
for c in claims: by[c["stream"], c["who"]].add(key(c))
for (s, w), a in sorted(by.items()):
    if w.endswith("-h") and (s, w[:-2] + "-s") in by:
        b = by[s, w[:-2] + "-s"]; m = len(a & b); n = (len(a) + 1) * (len(b) + 1) / (m + 1) - 1
        print(f"   {s} {w[:-2]:14} Haiku {len(a):3} sources, Sonnet {len(b):3}, both {m:3}; probably about {n:4.0f} exist, together they saw {100*len(a|b)/max(n,1):3.0f}%")

print("3. Sources found by more than one topic")
t = collections.defaultdict(set)
for c in claims: t[key(c)].add(c["stream"])
print("   sources %d, in two or more topics %d; the most shared:" % (len(t), sum(len(v) > 1 for v in t.values())),
      ", ".join(f"{k} ({len(v)})" for k, v in sorted(t.items(), key=lambda x: -len(x[1]))[:12]))
