#!/usr/bin/env python3
"""track.py - builds the front page, README.md. Each research stream keeps its own state.json; the table of topics comes from those.

  python3 tools/track.py set NN --status running --step "scouting" --next "read the five decisive papers" --headline "one finding, one sentence"
  python3 tools/track.py show [NN]
  python3 tools/track.py build

status is one of: waiting, running, paused, done. Give only the fields that changed. Nobody edits README.md by hand.
"""
import sys, os, json, glob, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORD = {"waiting": "Waiting", "running": "**Running**", "paused": "Paused", "done": "Done"}


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")


def states():
    return [(d, json.load(open(os.path.join(d, "state.json"), encoding="utf8")))
            for d in sorted(glob.glob(os.path.join(ROOT, "streams", "[0-9][0-9]-*"))) if os.path.exists(os.path.join(d, "state.json"))]


def claims(d):
    v = t = 0
    for p in glob.glob(os.path.join(d, "claims", "*.jsonl")):
        for l in open(p, encoding="utf8"):
            if l.strip():
                t += 1; v += '"status": "verified"' in l
    return v, t


def put(nn, a):
    d, s = next((x for x in states() if x[1]["id"] == nn.zfill(2)), (None, None))
    if not d:
        sys.exit(f"No stream {nn}")
    for k in ("status", "step", "next", "headline"):
        if "--" + k in a:
            s[k] = a[a.index("--" + k) + 1].strip()
    if s["status"] not in WORD:
        sys.exit("status must be one of: " + ", ".join(WORD))
    if s["status"] == "running":
        s.setdefault("started", now())
    if s["status"] == "done":
        s["finished"] = now()
    s["updated"] = now()
    if os.path.isdir(os.path.join(ROOT, ".git")):
        open(os.path.join(ROOT, ".git", "stream"), "w").write(s["id"])          # tells cost.py which stream this session works on
        open(os.path.join(ROOT, ".git", "readme_due"), "w").close()                      # tells save.sh to rebuild the tracker page once
    p = os.path.join(d, "state.json")
    json.dump(s, open(p + ".tmp", "w", encoding="utf8"), indent=1, ensure_ascii=False); os.replace(p + ".tmp", p)
    print(f"{s['id']} {s['status']}: {s.get('step', '')} | next: {s.get('next', '')}")


def cell(x):
    return str(x or "").replace("|", "/").replace("\n", " ")


def build():
    st = states(); n = {k: sum(s["status"] == k for _, s in st) for k in WORD}
    tv = tt = 0; rows = []
    for d, s in st:
        v, t = claims(d); tv += v; tt += t; b = os.path.basename(d)
        rep = f"[report](streams/{b}/report.md)" if os.path.exists(os.path.join(d, "report.md")) else ""
        rows.append(f"| {s['id']} | [{cell(s['title'])}](streams/{b}/) | {WORD[s['status']]} | {cell(s.get('step'))} | {f'{v} of {t}' if t else ''} | {rep} | {s.get('updated', '')} |")
    usd = lambda q: sum(x["usd"] for x in [q["lead"], *q["helpers"]] if x)
    once = {}                                                                             # a session that worked on several topics is in several files, each time with its running total: count it once
    for p in glob.glob(os.path.join(ROOT, "streams", "*", "cost.json")):
        for sid, q in json.load(open(p))["parts"].items():
            if sid not in once or usd(q) > usd(once[sid]): once[sid] = q
    cost = list(once.values())
    spent = f" So far {sum(len(q['helpers']) for q in cost)} helpers have worked on it. At list price the cloud work would have cost ${sum(map(usd, cost)):.0f}; the look-ups done in Claude Duet and the test runs ($14) are not in that." if cost else ""
    out = ["# AI research", "",
           "Building a way of working with AI that gets the best judgment for the least cost, on whatever it is given, and corrects itself.", "",
           "**Where it stands and what comes next:** [handover](kitchen/handover.md)", "",
           "## The kitchen", "", "Six parts. They get defined one at a time.", "",
           "| Part | Where |", "|---|---|",
           "| Intent | [intent](kitchen/intent.md) |", "| Problems | [problems](kitchen/problems.md) |", "| Ideas | [ideas](kitchen/ideas.md) |",
           "| Research | [what we have](kitchen/research.md), and [the topics below](#the-research) |", "| Domains | For now a [section of the hypothesis](kitchen/hypothesis.md#fields-to-learn-from) |",
           "| Hypothesis | [hypothesis](kitchen/hypothesis.md) |", "",
           "## What is in each folder", "",
           "| Folder | What it holds |", "|---|---|",
           "| `kitchen/` | The parts above, the handover, and pictures that explain them |",
           "| `streams/` | The research: a folder for each topic, with its findings and report |",
           "| `checks/` | Second readings of the reports, and what they corrected |",
           "| `evidence/` | Two small tests and our own sums |",
           "| `tools/` | Scripts for saving, for checking quotes and for this page |",
           "| `archive/` | Earlier plans, designs, verdicts and working files. A record, not in use |", "",
           "## The research", "",
           f"{n['done']} of {len(st)} topics done, {n['running']} running, {n['paused']} paused, {n['waiting']} waiting. {tt} findings saved, {tv} with the quote found in its source by a script.{spent} Times are UTC.", "",
           "| # | Topic | Status | Step | Verified findings | Report | Last change |", "|---|---|---|---|---|---|---|", *rows, "",
           "This page is built by `tools/track.py`. Do not edit it by hand.", ""]
    p = os.path.join(ROOT, "README.md"); new = "\n".join(out)
    if not os.path.exists(p) or open(p, encoding="utf8").read() != new:
        open(p, "w", encoding="utf8").write(new)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["set"] and len(a) > 2:
        put(a[1], a[2:])
    elif a[:1] == ["show"]:
        for d, s in states():
            if len(a) < 2 or s["id"] == a[1].zfill(2):
                print(json.dumps(s, ensure_ascii=False))
    elif a[:1] == ["build"]:
        build()
    else:
        print(__doc__)
