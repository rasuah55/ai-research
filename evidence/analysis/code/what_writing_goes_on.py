#!/usr/bin/env python3
"""what_writing_goes_on.py - what does a strong model spend its writing on: thinking, or handiwork that cheap hands could do?

Reads the session logs of Claude Code on this machine (they never enter the repository) and prints only totals.
Usage: python3 analysis/code/what_writing_goes_on.py [LOG.jsonl ...] [--split 2026-12-24T10:19]
Thinking is not in the logs as text. It is worked out: tokens billed as written, minus the text, commands and files that can be seen.
Characters per token are assumed (3.8 for prose, 3.3 for code), so shares are good to a few points, not exact.
"""
import json, glob, os, sys, collections

args = [a for a in sys.argv[1:] if not a.startswith("--")]
split = sys.argv[sys.argv.index("--split") + 1] if "--split" in sys.argv else None
if split: args = [a for a in args if a != split]
logs = args or glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))
HAND = ("scripts written inside commands", "files and edits", "short commands", "other tool calls")
tot = collections.defaultdict(collections.Counter)
for f in logs:
    seen = {}
    for l in open(f, encoding="utf8"):
        try: d = json.loads(l)
        except ValueError: continue
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("id"): continue
        e = seen.setdefault(m["id"], {"out": 0, "model": m.get("model"), "t": d.get("timestamp", ""), "b": {}})
        e["out"] = max(e["out"], (m.get("usage") or {}).get("output_tokens") or 0)
        for b in m.get("content") or []:
            e["b"][b.get("id") or (b.get("type"), json.dumps(b, sort_keys=True)[:3000])] = b
    for e in seen.values():
        part = "" if not split else (" before " if e["t"] < split else " from ") + split
        c = tot[(e["model"] or "?") + part]; c["written"] += e["out"]; c["turns"] += 1; visible = 0
        for b in e["b"].values():
            if b.get("type") == "text": n, k = len(b.get("text", "")) / 3.8, "text to the person"
            elif b.get("type") == "tool_use":
                s, name = json.dumps(b.get("input") or {}, ensure_ascii=False), b.get("name", ""); n = len(s) / 3.3
                k = ("files and edits" if name in ("Write", "Edit") or "artifacts" in name else
                     "scripts written inside commands" if name == "Bash" and len(s) > 500 else
                     "short commands" if name == "Bash" else
                     "orders to helpers" if name in ("Agent", "SendMessage") or "create_session" in name or "send_message" in name else "other tool calls")
            else: continue
            c[k] += n; visible += n
        c["thinking"] += max(0, e["out"] - visible)
for k, c in sorted(tot.items(), key=lambda x: -x[1]["written"]):
    if c["written"] < 20000: continue
    print(f"{k}: {c['turns']} turns, {c['written']:,} tokens written")
    for n in ("thinking", *HAND, "orders to helpers", "text to the person"): print(f"   {n:34s}{c[n] / c['written']:5.0%}")
    print(f"   {'= handiwork in all':34s}{sum(c[h] for h in HAND) / c['written']:5.0%}")
