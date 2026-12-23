#!/usr/bin/env python3
"""claim.py - write down a finding. The script opens the source and looks for the quote before it saves.

  python3 tools/claim.py add NN HELPER <<'END'
  claim: One plain sentence.
  number: 43.5% against 38.1%
  source: 2310.05736
  where: Table 2
  quote: exact words copied from the source
  setting: which models or people, which tasks, how many, compared with what, at what cost
  limits: vendor test; old models; small sample
  bears_on: C1, F3
  effect: supports | against | changes | neutral
  END

  Several claims in one go: put a line with only --- between them.
  source: an arXiv ID or a URL (PDFs work). For a DOI, give the URL of an open copy.
  A quote may skip words with ... between the parts. Quote text cells of a table row in order.
  number: write "derived" in limits if you worked a number out yourself.

  python3 tools/claim.py list NN [--status verified] [--bears F1] [--helper NAME] [--long]
  python3 tools/claim.py check NN      look for every quote again
  python3 tools/claim.py count

The script sets the status:
  verified   the quote was found in the source text by this script
  reported   you wrote "status: reported" because the source cannot be opened; say in limits where you saw it
A quote that is not found is NOT saved. Copy the words from the source and try again.
"""
import sys, os, re, json, html, glob, fcntl, unicodedata, datetime, contextlib, io

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import src  # noqa: E402

KEYS = ["claim", "number", "source", "title", "year", "where", "quote", "setting", "limits", "bears_on", "effect", "status"]
NEED = ["claim", "source", "quote", "setting", "bears_on", "effect"]
EFFECTS = {"supports", "against", "changes", "neutral"}


def stream_dir(nn):
    hit = sorted(glob.glob(os.path.join(ROOT, "streams", nn.zfill(2) + "-*")))
    if not hit:
        sys.exit(f"No folder for stream {nn} in streams/")
    return hit[0]


@contextlib.contextmanager
def lock():
    g = os.path.join(ROOT, ".git")
    with open(os.path.join(g if os.path.isdir(g) else ROOT, "save.lock"), "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def plain(s):
    return unicodedata.normalize("NFKC", html.unescape(s)).lower().replace("\u00ad", "")


def compact_at(t):
    """Letters, digits, % and decimal points only, with the place of each character in t."""
    at = list(range(len(t)))
    for rx in (r"(?<=\d)[,\s](?=\d{3}\b)", r"(?<!\d)\.|\.(?!\d)", r"[^\w.%]+|_"):
        out, places, last = [], [], 0
        for m in re.finditer(rx, t):
            out.append(t[last:m.start()]); places += at[last:m.start()]; last = m.end()
        out.append(t[last:]); places += at[last:]; t, at = "".join(out), places
    return t, at


def compact(s):
    return compact_at(plain(s))[0]


def words(s):
    return re.findall(r"[a-z0-9.%]+", unicodedata.normalize("NFKC", html.unescape(s)).lower())


def numbers(s):
    return {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*\.?\d*", s or "")}


def cut_word(text, part):
    """A quote that starts or ends inside a word can turn a meaning around ("mpty" for "nonempty"). Return a hint, or None if some place has whole words."""
    t = plain(text); body, at = compact_at(t); key = compact(part); i, hint = body.find(key), None
    while i >= 0:
        a, b = at[i], at[i + len(key) - 1]
        bad = (a > 0 and t[a - 1].isalpha() and t[a].isalpha()) or (b + 1 < len(t) and t[b + 1].isalpha() and t[b].isalpha())
        if not bad: return None
        x, y = max(t.rfind(" ", 0, a), t.rfind("\n", 0, a)) + 1, t.find(" ", b)
        hint = hint or f"the quote starts or ends inside a word. The source has: \"{' '.join(t[x:y if y > 0 else len(t)].split())[:200]}\""
        i = body.find(key, i + 1)
    return hint


def find_quote(text, quote):
    """Return (found, hint)."""
    body = compact(text)
    parts = [p for p in re.split(r"\s*(?:\[\s*)?(?:\.\.\.|\u2026)(?:\s*\])?\s*", quote) if compact(p)]
    if not parts:
        return False, "empty quote"
    if len(compact(quote)) < 14:
        return False, "quote too short to prove anything: give at least five words"
    if all(compact(p) in body for p in parts):
        cut = next((h for h in (cut_word(text, p) for p in parts) if h), None)
        return (False, cut) if cut else (True, "")
    ws, tw = words(quote), words(text)
    n = 4 if len(ws) >= 8 else 2
    grams = {tuple(ws[i:i + n]) for i in range(max(1, len(ws) - n + 1))}
    best, at, step, w = 0, 0, max(1, len(ws) // 3), len(ws) + 10
    for i in range(0, max(1, len(tw) - n), step):
        win = tw[i:i + w]
        k = sum(tuple(win[j:j + n]) in grams for j in range(len(win) - n + 1))
        if k > best:
            best, at = k, i
    share = best / max(1, len(grams))
    if share >= 0.25:
        return False, f"closest passage ({share:.0%} of the phrases match): \"{' '.join(tw[max(0, at - 5):at + w + 15])}\""
    return False, "nothing similar in the text"


def parse(raw):
    raw = raw.strip()
    if raw[:1] in "[{":
        try:
            o = json.loads(raw)
            return o if isinstance(o, list) else [o]
        except Exception:
            try:
                return [json.loads(l) for l in raw.splitlines() if l.strip()]
            except Exception as e:
                sys.exit(f"Could not read the JSON: {e}. The 'key: value' form is easier.")
    out = []
    for block in re.split(r"(?m)^\s*---+\s*$", raw):
        d, k = {}, None
        for line in block.splitlines():
            m = re.match(r"\s*([A-Za-z_]+)\s*:\s?(.*)$", line)
            if m and m.group(1).lower() in KEYS:
                k = m.group(1).lower(); d[k] = m.group(2).strip()
            elif k and line.strip():
                d[k] += " " + line.strip()
        if d:
            out.append(d)
    return out


def load(ref):
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            return src.load(ref), ""
    except SystemExit as e:
        return None, str(e)
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"


def read_all(d):
    out = []
    for p in sorted(glob.glob(os.path.join(d, "claims", "*.jsonl"))):
        for i, l in enumerate(open(p, encoding="utf8"), 1):
            if l.strip():
                try:
                    c = json.loads(l); c["_file"] = p; out.append(c)
                except Exception:
                    print(f"BAD LINE {p}:{i}")
    return out


def add(nn, helper):
    d = stream_dir(nn); helper = re.sub(r"[^a-z0-9-]+", "-", helper.lower()).strip("-")[:40]
    path = os.path.join(d, "claims", helper + ".jsonl"); os.makedirs(os.path.dirname(path), exist_ok=True)
    items = parse(sys.stdin.read())
    if not items:
        sys.exit("Nothing to save. See the top of tools/claim.py for the format.")
    old = {(c.get("source"), compact(c.get("quote", ""))): c["id"] for c in read_all(d)}
    bad = 0
    for k, c in enumerate(items, 1):
        c = {x: (v if isinstance(v, (list, int)) else str(v).strip()) for x, v in c.items() if x in KEYS and v not in (None, "")}
        tag = f"[{k}/{len(items)}] " if len(items) > 1 else ""
        miss = [x for x in NEED if not c.get(x) and not (x == "quote" and str(c.get("status", "")).startswith("reported"))]
        if miss:
            print(f"{tag}NOT SAVED: missing {', '.join(miss)}"); bad += 1; continue
        if isinstance(c["bears_on"], str):
            c["bears_on"] = [x for x in re.split(r"[,\s]+", c["bears_on"].upper()) if x]
        c["effect"] = str(c["effect"]).lower().split()[0].strip(".,|")
        if c["effect"] not in EFFECTS:
            print(f"{tag}NOT SAVED: effect must be one of {', '.join(sorted(EFFECTS))}"); bad += 1; continue
        m = src.AID.match(c["source"])
        if m:
            c["source"] = "arXiv:" + m.group(1) + (m.group(2) or "")
        ref = c["source"].split(":", 1)[1] if c["source"].startswith("arXiv:") else c["source"]
        c["url"] = f"https://arxiv.org/abs/{ref}" if c["source"].startswith("arXiv:") else c["source"]
        key = (c["source"], compact(c.get("quote", "")))
        if key[1] and key in old:
            print(f"{tag}ALREADY SAVED as {old[key]}"); continue
        note = ""
        if str(c.get("status", "")).lower().startswith("reported"):
            c["status"] = "reported"
        else:
            doc, err = load(ref)
            if doc is None or len(doc["text"]) < 400:
                print(f"{tag}NOT SAVED: could not read the source ({err or 'almost no text'}). Find an open copy, or add 'status: reported' and say in limits where you saw it."); bad += 1; continue
            ok, hint = find_quote(doc["title"] + "\n" + doc["text"], c["quote"])
            if not ok:
                print(f"{tag}NOT SAVED: quote not found in {c['source']}. {hint}"); bad += 1; continue
            c["status"] = "verified"
            if doc["kind"] == "html" and doc["title"]:
                c["title"] = doc["title"][:200]
            lost = sorted(n for n in numbers(c.get("number", "")) if n not in numbers(doc["text"]))
            if lost and "derived" not in c.get("limits", "").lower():
                c["number_note"] = "not found in the source: " + ", ".join(lost)
                note = f"  CHECK: {c['number_note']}. Fix the number, or write 'derived' in limits."
        with lock():
            n = sum(1 for _ in open(path, encoding="utf8")) if os.path.exists(path) else 0
            rec = {"id": f"{os.path.basename(d)[:2]}-{helper}-{n + 1:02d}"}
            rec.update({x: c[x] for x in ["claim", "number", "number_note", "source", "url", "title", "year", "where", "quote", "setting", "limits", "bears_on", "effect", "status"] if x in c})
            rec["saved"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
            with open(path, "a", encoding="utf8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        old[key] = rec["id"]
        print(f"{tag}SAVED {rec['id']} {rec['status']}{note}")
    sys.exit(1 if bad else 0)


def corrections():
    """What second readers found wrong, by finding: {id: (verdict, better wording)}."""
    out = {}
    for p in glob.glob(os.path.join(ROOT, "checks", "*", "corrections.jsonl")):
        for l in open(p):
            if l.strip(): x = json.loads(l); out[x["id"]] = (x["verdict"], x.get("fix") or x.get("why", ""))
    return out


def listing(nn, a):
    f, fixed = {}, corrections()
    for k in ("--status", "--bears", "--helper"):
        if k in a:
            f[k] = a[a.index(k) + 1]
    for c in read_all(stream_dir(nn)):
        if f.get("--status") and c.get("status") != f["--status"]:
            continue
        if f.get("--bears") and f["--bears"].upper() not in c.get("bears_on", []):
            continue
        if f.get("--helper") and f["--helper"] not in c["id"]:
            continue
        print(f"{c['id']} [{c['status']}, {c['effect']}, {'/'.join(c['bears_on'])}] {c['claim']}" + (f" ({c['number']})" if c.get("number") else "") + f" <{c['source']}>")
        if c["id"] in fixed:
            print(f"    !! A second reader called this {fixed[c['id']][0]}. Use instead: {fixed[c['id']][1]}")
        if "--long" in a:
            print(f"    quote: {c.get('quote', '')}\n    setting: {c.get('setting', '')}\n    limits: {c.get('limits', '')}" + (f"\n    {c['number_note']}" if c.get("number_note") else ""))


def check(nn):
    good = bad = 0
    for c in read_all(stream_dir(nn)):
        if c["status"] != "verified":
            continue
        doc, err = load(c["source"].split(":", 1)[1] if c["source"].startswith("arXiv:") else c["source"])
        ok, hint = find_quote(doc["title"] + "\n" + doc["text"], c["quote"]) if doc else (False, err)
        good += ok; bad += not ok
        if not ok:
            print(f"{c['id']}: {hint}")
    print(f"{good} quotes found again, {bad} not")


def count():
    for d in sorted(glob.glob(os.path.join(ROOT, "streams", "*-*"))):
        cs = read_all(d)
        print(f"{os.path.basename(d)}: {len(cs)} claims, {sum(c['status'] == 'verified' for c in cs)} verified")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "add":
        add(a[1], a[2])
    elif len(a) >= 2 and a[0] == "list":
        listing(a[1], a[2:])
    elif len(a) >= 2 and a[0] == "check":
        check(a[1])
    elif a[:1] == ["count"]:
        count()
    else:
        print(__doc__)
