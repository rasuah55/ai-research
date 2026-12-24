#!/usr/bin/env python3
"""track.py - the tracker. The plan comes first (tools/plan.py). Each research stream keeps its own state.json; README.md is built from both.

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
    import plan                                                                          # the tracker of the plan comes first
    warn = ["**Don't build on the verdicts below yet.** Some judged a narrower version of the idea. Withdrawing them is the first step of the plan.", ""] if plan.load()["steps"]["A1"]["is"] != "done" else []
    out = ["# AI research", "",
           "Building a way of working with AI that gets the best judgment for the least cost, on whatever it is given, and corrects itself.", "",
           *plan.page(),
           "## The research so far", "", *warn, "<details>", "<summary>Topics, findings and reports</summary>", "",
           *(["[What the research said](results/Start-here.md)", ""] if os.path.exists(os.path.join(ROOT, "results", "Start-here.md")) else []),
           f"{n['done']} of {len(st)} topics done, {n['running']} running, {n['paused']} paused, {n['waiting']} waiting. {tt} findings saved, {tv} with the quote found in its source by a script.{spent} Times are UTC.", "",
           "| # | Topic | Status | Step | Verified findings | Report | Last change |", "|---|---|---|---|---|---|---|", *rows, ""]
    heads = [f"- **{s['title']}:** {s['headline']}" for _, s in st if s.get("headline")]
    if heads:
        out += ["### Latest finding per topic", "", *heads, ""]
    res = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "results", "*.md")))
    if res:
        out += ["### Results across topics", "", *[f"- [{r[:-3].replace('-', ' ')}](results/{r})" for r in res], ""]
    ana = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "analysis", "*.md")))
    if ana:
        out += ["### Own analysis", "", *[f"- [{r[:-3].replace('-', ' ')}](analysis/{r})" for r in ana], ""]
    out += ["### How it works", "",
            "- Each topic has a folder in `streams/` with its brief, notes, findings and report.",
            "- Cheap models search and copy quotes, stronger ones read hard papers and argue against, the strongest judge.",
            "- `tools/claim.py` saves a finding as verified only if it finds the quoted words in the source.",
            "- Work is saved here every few minutes, so a stopped session can be picked up where it left off.",
            "- The idea codes (H1, F3 and so on) are explained in [IDEAS.md](IDEAS.md). The rules are in [kit/protocol.md](kit/protocol.md).", "",
            "</details>", "", "This page is built by `tools/track.py` and `tools/plan.py`. Do not edit it by hand.", ""]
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
