#!/usr/bin/env python3
"""A blind second reading: how often does each model misread a source?

  python3 tools/sample.py draw ROUND [--streams 01,02] [--packets 8] [--seed 1]   write packets of 10 findings and a hidden key
  python3 tools/sample.py report NN [--per 10]  packets from every line of a topic's report.md that cites a source; the round is called NN-report
  python3 tools/sample.py add ROUND PACKET      save verdicts, JSON lines on stdin:
        {"n": 3, "verdict": "right", "found": "the exact words in the source", "why": "", "fix": ""}
        verdict is one of: right, overstated, wrong, not there
  python3 tools/sample.py score ROUND           error rate per model, planted mistakes caught, corrections

A packet mixes the models' findings in random order and does not say who wrote them, nor which quote they rest on.
Each packet hides one planted mistake (two numbers swapped, or one changed), so we also learn how much the checkers miss.
"""
import collections, glob, json, math, os, random, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERDICTS = ("right", "overstated", "wrong", "not there")
MIX = {"haiku": 5, "sonnet": 3, "opus": 2}  # findings of each model in a packet of 10


def opt(a, k, d): return a[a.index(k) + 1] if k in a else d


def model(who):
    w = who.lower()
    if w.startswith("lead"): return "opus"
    if w.startswith(("read", "skept", "dig")) or w.endswith("-s"): return "sonnet"
    return "haiku"


def pool(streams):
    out = collections.defaultdict(list)
    for p in sorted(glob.glob(ROOT + "/streams/*/claims/*.jsonl")):
        if streams and p.split("/")[-3][:2] not in streams: continue
        for l in open(p):
            if l.strip():
                c = json.loads(l)
                if c.get("status") == "verified" and str(c.get("url", "")).startswith("http"):
                    out[model(os.path.basename(p)[:-6])].append(c)
    return out


def swap(text):
    """Swap the first two different numbers, or None if there are not two that look alike. The two ends of a range don't count."""
    m = [x for x in re.finditer(r"(?<![\w.:])\d+(?:\.\d+)?(?=%| points| of | times|x\b)", text)]
    for a, b in zip(m, m[1:]):
        gap, before = re.sub(r"^(%| points)", "", text[a.end():b.start()]).strip(), text[:a.start()].rstrip().lower()
        if a.group() == b.group() or gap in ("to", "-", "\u2013") and not before.endswith("from") or gap == "and" and before.endswith("between"): continue
        return text[:a.start()] + b.group() + text[a.end():b.start()] + a.group() + text[b.end():]
    return None


def plant(c):
    """A finding with one mistake in it: two numbers swapped, else one number changed by about half. None if it holds no number."""
    text = c["claim"] + (f" ({c['number']})" if c.get("number") else ""); s = swap(text)
    if s: return s
    m = re.search(r"(?<![\w.:,/-])\d+(?:\.\d+)?(?=%| points| times)", text)
    if not m: return None
    n = m.group(); d = len(n.split(".")[1]) if "." in n else 0; x = float(n)
    return text[:m.start()] + f"{x * 1.5 if x * 1.5 < 100 else x * 0.6:.{d}f}" + text[m.end():]


def draw(rnd, a):
    n, r = int(opt(a, "--packets", 8)), random.Random(int(opt(a, "--seed", 1)))
    s = opt(a, "--streams", ""); by = pool(set(s.split(",")) - {""}); d = f"{ROOT}/checks/{rnd}"; os.makedirs(d, exist_ok=True)
    if os.path.exists(d + "/key.json"): sys.exit("This round was already drawn.")
    used, key = set(), {}
    for v in by.values(): r.shuffle(v)

    def take(m, ok=lambda c: True):
        for c in by[m]:
            if c["id"] not in used and ok(c): used.add(c["id"]); return c
    for p in range(1, n + 1):
        items = [(m, c, None) for m, k in MIX.items() for c in (take(m) for _ in range(k)) if c]
        bad = take(r.choice(["haiku", "sonnet"]), plant)
        if bad: items.append(("planted", bad, plant(bad)))
        r.shuffle(items); out = [f"# Packet {p}\n"]
        for i, (m, c, t) in enumerate(items, 1):
            key[f"{p}.{i}"] = {"id": c["id"], "by": m}
            out.append(f"## {i}\n**Finding:** {t or c['claim']}\n**Source:** {c.get('title','')} {c['url']}\n**Place:** {c.get('where','not given')}\n**Setting given:** {c.get('setting','none')}\n**Limits given:** {c.get('limits','none')}\n")
        open(f"{d}/packet-{p}.md", "w").write("\n".join(out))
    json.dump(key, open(d + "/key.json", "w"), indent=0)
    print(f"{n} packets in checks/{rnd}/, {len(key)} findings:", dict(collections.Counter(k["by"] for k in key.values())))


def report(nn, a):
    r, per, by = random.Random(int(nn) + 1), int(opt(a, "--per", 10)), pool({nn}); d = f"{ROOT}/checks/{nn}-report"; os.makedirs(d, exist_ok=True)
    text = open(glob.glob(f"{ROOT}/streams/{nn}-*/report.md")[0]).read().split("\n"); items = []; head = ""
    for no, l in enumerate(text, 1):
        if l.startswith("#"): head = l.strip("# ")
        urls = re.findall(r"\]\((https?://[^)\s]+)\)", l)
        if urls: items.append((no, head, re.sub(r"\[([^\]]*)\]\((https?://[^)\s]+)\)", r"[\1]", l.strip(" -*|")), list(dict.fromkeys(urls))))
    for f in glob.glob(d + "/*"): os.remove(f)
    r.shuffle(items); traps = [c for m in ("haiku", "sonnet", "opus") for c in by[m] if plant(c)]; r.shuffle(traps); key = {}
    packets = [items[i:i + per] for i in range(0, len(items), per)]
    if len(packets) > 1 and len(packets[-1]) < per / 2: last = packets.pop(); [packets[i % len(packets)].append(x) for i, x in enumerate(last)]
    for p, its in enumerate(packets, 1):
        rows = [(f"{nn} line {no}", "report", t, u, h) for no, h, t, u in its]
        if traps: c = traps.pop(); rows.append((c["id"], "planted", plant(c), [c["url"]], c.get("where", "")))
        r.shuffle(rows); out = [f"# Packet {p}\n"]
        for i, (cid, who, t, u, h) in enumerate(rows, 1):
            key[f"{p}.{i}"] = {"id": cid, "by": who}
            out.append(f"## {i}\n**Finding:** {t}\n**Sources:** {' '.join(u)}\n**Stands under:** {h}\n")
        open(f"{d}/packet-{p}.md", "w").write("\n".join(out))
    json.dump(key, open(d + "/key.json", "w"), indent=0); print(f"{len(items)} lines with sources in {len(packets)} packets: checks/{nn}-report/. Start one checker per packet: \"Round {nn}-report, packet P.\"")


def add(rnd, p):
    d = f"{ROOT}/checks/{rnd}"; key = json.load(open(d + "/key.json")); f = f"{d}/verdicts-{p}.jsonl"
    done = {json.loads(l)["n"] for l in open(f)} if os.path.exists(f) else set(); ok = 0
    with open(f, "a") as o:
        for l in sys.stdin:
            if not l.strip(): continue
            try: v = json.loads(l)
            except ValueError as e: print("not JSON, skipped:", l[:80], e); continue
            if f"{p}.{v.get('n')}" not in key: print("no such number in this packet:", v.get("n")); continue
            if v.get("verdict") not in VERDICTS: print(v["n"], "verdict must be one of", VERDICTS); continue
            if v["verdict"] != "right" and not v.get("why"): print(v["n"], "needs a why"); continue
            if v["n"] in done: print(v["n"], "was already judged"); continue
            o.write(json.dumps(v, ensure_ascii=False) + "\n"); done.add(v["n"]); ok += 1
    left = [k.split(".")[1] for k in key if k.split(".")[0] == str(p) and int(k.split(".")[1]) not in done]
    print(f"saved {ok}; still to judge in packet {p}: {', '.join(left) or 'none'}")


def wilson(k, n):
    if not n: return "-"
    z, q = 1.96, k / n; m = (q + z*z/(2*n)) / (1 + z*z/n); h = z * math.sqrt(q*(1-q)/n + z*z/(4*n*n)) / (1 + z*z/n)
    return f"{100*q:.0f}% ({100*max(0, m-h):.0f} to {100*(m+h):.0f})"


def score(rnd):
    d = f"{ROOT}/checks/{rnd}"; key = json.load(open(d + "/key.json")); t = collections.defaultdict(collections.Counter); fixes = []
    for f in sorted(glob.glob(d + "/verdicts-*.jsonl")):
        p = f.split("-")[-1][:-6]
        for l in open(f):
            v = json.loads(l); k = key[f"{p}.{v['n']}"]; t[k["by"]][v["verdict"]] += 1
            if k["by"] != "planted" and v["verdict"] != "right": fixes.append({**v, "id": k["id"], "by": k["by"]})
    out = [f"# Blind second reading, round {rnd}\n", "| Written by | Checked | Right | Overstated | Wrong or not there |", "|---|---|---|---|---|"]
    for m in ("haiku", "sonnet", "opus", "report"):
        c = t[m]; n = sum(c.values())
        if n: out.append(f"| {m} | {n} | {wilson(c['right'], n)} | {wilson(c['overstated'], n)} | {wilson(c['wrong'] + c['not there'], n)} |")
    c = t["planted"]; n = sum(c.values()); out.append(f"\nPlanted mistakes: {n - c['right']} of {n} caught. In brackets: the range the true rate probably lies in (95%).\n\n## Corrections\n")
    for x in sorted(fixes, key=lambda x: (VERDICTS.index(x["verdict"]) * -1, x["id"])): out.append(f"- `{x['id']}` ({x['by']}, {x['verdict']}): {x.get('why','')} {'Better: ' + x['fix'] if x.get('fix') else ''}")
    open(d + "/result.md", "w").write("\n".join(out) + "\n")
    with open(d + "/corrections.jsonl", "w") as o: o.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in fixes)
    print("\n".join(out))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    {"draw": lambda: draw(a[1], a), "report": lambda: report(a[1], a), "add": lambda: add(a[1], a[2]), "score": lambda: score(a[1])}[a[0]]()
