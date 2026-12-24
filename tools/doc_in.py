#!/usr/bin/env python3
"""doc_in.py - bring the result of a look-up or checking job into the repository.

  python3 tools/doc_in.py FILE [--topic NN]

FILE is the exported document: .docx, plain text, or a saved tool result (JSON) that holds either.
Findings go through claim.py, which looks for every quote in its source. Verdicts go through sample.py, which scores them.
Prints only what needs a decision: findings that were refused, and statements that were not judged right.
"""
import base64, collections, concurrent.futures as cf, html, io, json, os, re, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = "claim number source title year where quote setting limits bears_on effect status".split()


def docx(b):
    x = zipfile.ZipFile(io.BytesIO(b)).read("word/document.xml").decode("utf8")
    x = re.sub(r"<w:(br|cr)\b[^>]*/>|</w:p>", "\n", x)
    return html.unescape(re.sub(r"<[^>]+>", "", x))


def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict): yield from (s for v in o.values() for s in strings(v))
    elif isinstance(o, list): yield from (s for v in o for s in strings(v))


def text_of(b):
    """The longest readable text in the file, whatever wraps it."""
    if b[:2] == b"PK": return docx(b)
    t = b.decode("utf8", "replace")
    try: o = json.loads(t)
    except ValueError: return t
    best = ""
    for s in strings(o):
        c = s
        if len(s) > 200 and re.fullmatch(r"[A-Za-z0-9+/=\s]+", s):
            try: raw = base64.b64decode(s)
            except ValueError: raw = b""
            c = docx(raw) if raw[:2] == b"PK" else raw.decode("utf8", "ignore")
        elif s.lstrip()[:1] in "[{" and s != t:
            try: c = text_of(s.encode())
            except ValueError: pass
        best = max(best, c, key=len)
    return best


def tidy(t):
    t = html.unescape(t).replace("\u00a0", " ").replace("\r", "")
    t = re.sub(r"<br\s*/?>|</(p|li|code|pre|div)>", "\n", t); t = re.sub(r"</?(p|li|ul|ol|code|pre|div|span|b|i|strong|em)\b[^>]*>", "", t)
    return re.sub(r"\\([_*\[\]#`~|<>-])", r"\1", t)


def findings(t):
    out, cur, key = [], {}, None
    for l in t.split("\n"):
        l = l.strip().strip("`").strip(); m = re.match(r"\**(" + "|".join(KEYS) + r")\**\s*:\**\s*(.*)", l)
        if m and m.group(1) == "claim" or re.fullmatch(r"-{3,}|\*{3,}", l) or l.startswith("#"):
            if cur.get("claim"): out.append(cur)
            cur, key = {}, None
        if m: key = m.group(1); cur[key] = m.group(2)
        elif l and key and not re.fullmatch(r"-{3,}|\*{3,}|#.*", l): cur[key] += " " + l
    return out + ([cur] if cur.get("claim") else [])


def verdicts(t):
    t = t.translate({0x201c: '"', 0x201d: '"', 0x2018: "'", 0x2019: "'"}); out = []
    for m in re.finditer(r'\{\s*"id"\s*:.*?\}(?=\s*(?:\{|$|`|\n))', t, re.S):
        s = re.sub(r"\s*\n\s*", " ", m.group(0))
        try: out.append(json.loads(s)); continue
        except ValueError: pass
        v = {}                              # quote marks inside a value break the JSON: cut at the known field names
        f = list(re.finditer(r'"(id|verdict|found|why|fix)"\s*:\s*"', s))
        for a, b in zip(f, f[1:] + [None]): v[a.group(1)] = re.sub(r'"\s*[,}]?\s*$', "", s[a.end():b.start() if b else len(s)].strip())
        if v.get("id") and v.get("verdict"): out.append(v)
    return out


def run(args, stdin=""):
    return subprocess.run([sys.executable, *args], input=stdin, capture_output=True, text=True, cwd=ROOT)


def main():
    a = sys.argv[1:]; t = tidy(text_of(open(a[0], "rb").read()))
    m = re.search(r"AI research (\d\d) (?:findings|check)", t); nn = a[a.index("--topic") + 1] if "--topic" in a else m and m.group(1)
    if not nn: sys.exit("No topic number found. Add --topic NN.")
    v, f = verdicts(t), findings(t)
    if v:
        packs = collections.defaultdict(list)
        for x in v:
            p, _, n = str(x.pop("id")).partition(".")
            if n.isdigit(): x["n"] = int(n); x["verdict"] = x["verdict"].strip().lower(); packs[p].append(x)
        for p, xs in sorted(packs.items()): print(f"packet {p}:", run(["tools/sample.py", "add", f"{nn}-report", p], "\n".join(json.dumps(x, ensure_ascii=False) for x in xs)).stdout.strip())
        print(run(["tools/sample.py", "score", f"{nn}-report"]).stdout)
    if f:
        with cf.ThreadPoolExecutor(6) as ex:      # open all sources at once, so that saving one by one is quick
            list(ex.map(lambda s: run(["tools/src.py", "get", s]), {x["source"].split()[0] for x in f if x.get("source")}))
        r = run(["tools/claim.py", "add", nn, "duet"], "\n---\n".join("\n".join(f"{k}: {x[k]}" for k in KEYS if x.get(k)) for x in f))
        print(f"{len(f)} findings read"); print((r.stdout + r.stderr).strip()[-6000:])
    n = re.search(r"(?mi)^#*\s*notes\s*:?\s*$(.*)", t, re.S)
    if n: print("NOTES", n.group(1).strip()[:3000])
    if not v and not f: sys.exit("Found neither findings nor verdicts in this file.")


if __name__ == "__main__":
    main()
