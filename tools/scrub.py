#!/usr/bin/env python3
"""scrub.py - stops a save if a changed file holds something that could identify the person, or a secret.

  python3 tools/scrub.py --staged     check what is about to be committed
  python3 tools/scrub.py --all        check every tracked file

Extra private words can sit in .git/private_words.txt, one per line. That file is never part of the repository.
"""
import sys, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
git = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, errors="replace").stdout
RULES = [
    ("an email address", re.compile(r"(?i)\b(?!noreply@anthropic\.com)[a-z0-9._%+-]+@(?!example\.)[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}\b")),
    ("a private Claude link or session ID", re.compile(r"claude\.ai/(?:code|artifact|chat|share|project)|\bsession_0[0-9A-Za-z]{10,}|\benv_0[0-9A-Za-z]{10,}")),
    ("something that looks like a key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}|\bAIza[0-9A-Za-z_-]{35}|\bxox[baprs]-[0-9A-Za-z-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|VAULT_KEY")),
]
owner = re.search(r"[/:]([^/:]+)/[^/]+?(?:\.git)?$", git("remote", "get-url", "origin").strip())
if owner:
    RULES.append(("the repository owner's name", re.compile(r"(?i)\b" + re.escape(owner.group(1)) + r"\b")))
pw = os.path.join(ROOT, ".git", "private_words.txt")
if os.path.exists(pw):
    w = [x.strip() for x in open(pw, encoding="utf8") if x.strip() and not x.startswith("#")]
    if w:
        RULES.append(("a private word", re.compile("|".join(r"(?<!\w)" + re.escape(x) + r"(?!\w)" for x in w))))

files = git("ls-files") if "--all" in sys.argv else git("diff", "--cached", "--name-only", "--diff-filter=ACMR")
bad = 0
for f in files.split("\n"):
    p = os.path.join(ROOT, f)
    if not f or f == "tools/scrub.py" or not os.path.isfile(p) or os.path.getsize(p) > 5_000_000:
        continue
    for i, line in enumerate(open(p, encoding="utf8", errors="replace"), 1):
        for what, rx in RULES:
            m = rx.search(line)
            if m:
                bad += 1
                print(f"{f}:{i} holds {what}" + ("" if "key" in what else f": {m.group(0)[:60]}"))
sys.exit(1 if bad else 0)
