#!/usr/bin/env python3
"""Turns a page of the way of working into its real files.

    python3 tools/make_way.py run/board/whole.md /some/empty/folder
"""
import json, os, re, sys

FILES = ("CLAUDE.md", "lessons.md", ".claude/agents/fresh.md", ".claude/settings.json", ".claude/look.py")

def parts(page):
    found = {}
    for piece in re.split(r"^## (?=`)", page, flags=re.M)[1:]:
        name, body = piece.split("\n", 1)
        name = name.strip().strip("`")
        fence = re.search(r"^```\w*\n(.*?)^```", body, re.M | re.S)
        if name.endswith("CLAUDE.md"):
            lines = [l for l in body.strip().split("\n")]
            assert all(l.startswith(">") for l in lines), "CLAUDE.md has text outside the quote"
            found[name] = "\n".join(re.sub(r"^> ?", "", l) for l in lines) + "\n"
        elif name == "lessons.md":
            found[name] = ""  # starts empty; its form is explained on the page
        else:
            found[name] = fence.group(1)
    return found

if __name__ == "__main__":
    page, out = sys.argv[1:3]
    found = parts(open(page, encoding="utf-8").read())
    assert set(found) == set(FILES), f"expected {FILES}, found {tuple(found)}"
    json.loads(found[".claude/settings.json"])
    compile(found[".claude/look.py"], "look.py", "exec")
    assert not os.path.exists(out) or not os.listdir(out), "the folder isn't empty"
    page_text = open(page, encoding="utf-8").read()
    form = re.search(r"^## `lessons\.md`\n(.*?)^## ", page_text, re.M | re.S).group(1).strip()
    found["lessons.md"] = "<!-- " + re.sub(r"^> ?", "", form, flags=re.M).replace("\n\n", " ") + " -->\n"
    for name, text in found.items():
        path = os.path.join(out, name)
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        open(path, "w", encoding="utf-8").write(text)
    os.makedirs(os.path.join(out, "work"), exist_ok=True)
    print(f"{len(found)} files in {out}")
