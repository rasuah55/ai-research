"""Puts the files' exact text under whole.txt and writes whole.md. python3 assemble.py [check]"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); W = H + "/way/"
page = open(H + "/whole.txt").read().rstrip() + "\n"
for f, k in ((".claude/agents/fresh.md", "markdown"), (".claude/settings.json", "json"), ("CLAUDE.md", "markdown"), ("way.py", "python")):
    t = open(W + f).read(); assert "````" not in t
    page += f"\n### `{f}`\n\n````{k}\n{t.rstrip(chr(10))}\n````\n"
if sys.argv[1:] == ["check"]: print("whole.md matches the files:", open(H + "/whole.md").read() == page)
else: open(H + "/whole.md", "w").write(page)
