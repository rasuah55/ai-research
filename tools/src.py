#!/usr/bin/env python3
"""src.py - open a source and check a number or quote in it. Standard library + bs4 + pdftotext.

  python3 tools/src.py meta ID [ID ...]            arXiv metadata, many IDs in one call (does the ID exist? right title?)
  python3 tools/src.py find "words" [--n 15] [--from 2025]   arXiv search, newest first
  python3 tools/src.py get  ID|URL                 download as text, print size and headings
  python3 tools/src.py grep ID|URL "regex" [--c 300] [--m 8]  show each match with context and its section
  python3 tools/src.py tables ID|URL [N]           list table captions, or print table N
  python3 tools/src.py show ID|URL START [LEN]     print LEN characters from position START
  python3 tools/src.py oa   "words" [--n 10] [--from YEAR]  OpenAlex search, any field: year, venue, citations, DOI, link
  python3 tools/src.py doi  DOI                    OpenAlex record with abstract
  python3 tools/src.py pm   "words" [--n 10]       PubMed search
  python3 tools/src.py hn   "words" [--n 10]       Hacker News stories by points
ID is an arXiv id such as 2609.24972 (a version suffix such as v2 is fine). Text is cached, so repeat calls are free.
"""
import sys, os, re, json, time, fcntl, hashlib, subprocess, html, urllib.parse, urllib.request, urllib.error

CACHE = os.environ.get("SRC_CACHE") or os.path.join(os.path.expanduser("~"), ".src_cache")
os.makedirs(CACHE, exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"
AID = re.compile(r"^(?:arxiv:)?(\d{4}\.\d{4,5})(v\d+)?$", re.I)


def polite(host, gap):
    """Space out calls to one host across every agent in this container."""
    with open(os.path.join(CACHE, "lock_" + re.sub(r"\W", "_", host)), "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        last = float((f.read() or "0").strip() or 0)
        wait = last + gap - time.time()
        if 0 < wait <= gap:
            time.sleep(wait)
        f.seek(0); f.truncate(); f.write(str(time.time())); f.flush()


def fetch(url, tries=4, timeout=45, accept=None):
    host = urllib.parse.urlsplit(url).netloc
    gap = {"export.arxiv.org": 3.0, "arxiv.org": 0.7, "api.openalex.org": 0.3, "eutils.ncbi.nlm.nih.gov": 0.4}.get(host, 0)
    err = None
    for k in range(tries):
        if gap:
            polite(host, gap)
        try:
            h = {"User-Agent": UA}
            if accept:
                h["Accept"] = accept
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as r:
                body = r.read()
                if body:
                    return body, r.headers.get("Content-Type", ""), r.geturl()
                err = "empty body"
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}"
            if e.code in (400, 401, 403, 404, 410):
                break
        except Exception as e:
            err = type(e).__name__ + ": " + str(e)[:120]
        time.sleep(min(2 ** k * 2, 12))
    raise SystemExit(f"FAILED {url} -> {err}")


def html_text(raw):
    from bs4 import BeautifulSoup
    s = BeautifulSoup(raw, "lxml")
    title = s.title.get_text(" ", strip=True) if s.title else ""
    h1 = s.find("h1", class_="ltx_title_document")
    if h1:
        title = re.sub(r"\s+", " ", h1.get_text(" ", strip=True))
    for t in s(["script", "style", "noscript", "svg", "nav", "footer", "form"]):
        t.decompose()
    for m in s.find_all("math"):
        m.replace_with(" " + (m.get("alttext") or m.get_text("", strip=True)) + " ")
    tables = []
    for tb in s.find_all("table"):
        if tb.find_parent("table"):
            continue
        rows = []
        for tr in tb.find_all("tr"):
            c = [re.sub(r"\s+", " ", x.get_text(" ", strip=True)) for x in tr.find_all(["td", "th"])]
            if any(c):
                rows.append(" | ".join(c))
        if not rows:
            continue
        cap = tb.find("caption")
        fig = tb.find_parent("figure")
        if not cap and fig:
            cap = fig.find("figcaption")
        ct = re.sub(r"\s+", " ", cap.get_text(" ", strip=True)) if cap else ""
        tables.append((ct, "\n".join(rows)))
        tb.replace_with("\n\n[TABLE %d] %s\n%s\n\n" % (len(tables), ct, "\n".join(rows)))
    for h in s.find_all(re.compile(r"^h[1-6]$")):
        h.replace_with("\n\n## " + re.sub(r"\s+", " ", h.get_text(" ", strip=True)) + "\n\n")
    for b in s.find_all(["p", "li", "div", "section", "br", "figcaption", "blockquote", "pre", "dt", "dd"]):
        b.append("\n")
    txt = html.unescape(s.get_text(" "))
    txt = re.sub(r"[ \t\xa0]+", " ", txt)
    txt = re.sub(r" *\n *", "\n", txt)
    return title, re.sub(r"\n{3,}", "\n\n", txt).strip(), tables


def pdf_text(raw):
    p = os.path.join(CACHE, hashlib.sha1(raw).hexdigest()[:16] + ".pdf")
    open(p, "wb").write(raw)
    out = subprocess.run(["pdftotext", "-layout", "-q", p, "-"], capture_output=True, timeout=120).stdout.decode("utf8", "ignore")
    os.remove(p)
    first = next((l.strip() for l in out.splitlines() if len(l.strip()) > 12), "")
    return first, out


def load(ref):
    m = AID.match(ref.strip())
    key = (m.group(1) + (m.group(2) or "")) if m else hashlib.sha1(ref.encode()).hexdigest()[:20]
    path = os.path.join(CACHE, key + ".json")
    if os.path.exists(path):
        return json.load(open(path))
    urls = [f"https://arxiv.org/html/{key}", f"https://arxiv.org/pdf/{key}"] if m else [ref]
    d = None
    for i, u in enumerate(urls):
        try:
            raw, ct, final = fetch(u)
        except SystemExit:
            if i == len(urls) - 1:
                raise
            continue
        if raw[:5] == b"%PDF-" or "pdf" in ct.lower():
            t, x = pdf_text(raw); d = dict(ref=ref, url=final, title=t, text=x, tables=[], kind="pdf")
        elif "json" in ct or ct.startswith("text/plain"):
            d = dict(ref=ref, url=final, title=final, text=raw.decode("utf8", "ignore"), tables=[], kind="text")
        else:
            t, x, tb = html_text(raw); d = dict(ref=ref, url=final, title=t, text=x, tables=tb, kind="html")
        if len(d["text"]) > 3000 or i == len(urls) - 1:
            break
    tmp = path + f".{os.getpid()}"
    json.dump(d, open(tmp, "w")); os.replace(tmp, path)
    return d


def section(txt, pos):
    k = txt.rfind("\n## ", 0, pos)
    if k < 0:
        return ""
    return txt[k + 4: txt.find("\n", k + 4)][:90]


def opt(args, name, default):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]
        return v
    return default


def arx(query):
    raw, _, _ = fetch("https://export.arxiv.org/api/query?" + query)
    import xml.etree.ElementTree as ET
    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
    out = []
    for e in ET.fromstring(raw).findall("a:entry", ns):
        g = lambda t: re.sub(r"\s+", " ", (e.findtext(t, "", ns) or "")).strip()
        out.append(dict(id=g("a:id").rsplit("/abs/", 1)[-1], title=g("a:title"), date=g("a:published")[:10], updated=g("a:updated")[:10],
                        authors=[a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)],
                        comment=g("x:comment"), journal=g("x:journal_ref"), abstract=g("a:summary")))
    return out


def main(a):
    if len(a) < 2:
        print(__doc__); return
    cmd = a.pop(0)
    if cmd == "meta":
        ids = [AID.match(x).group(1) if AID.match(x) else x for x in a]
        got = {}
        for i in range(0, len(ids), 50):
            for r in arx("max_results=60&id_list=" + ",".join(ids[i:i + 50])):
                got[re.sub(r"v\d+$", "", r["id"])] = r
        for x in ids:
            r = got.get(x)
            if not r or not r["title"] or r["title"] == "Error":
                print(f"{x}  NOT FOUND on arXiv"); continue
            n = len(r["authors"])
            print(f"{r['id']}  {r['title']}\n   {n} author{'s' if n != 1 else ''}: {', '.join(r['authors'][:4])}{' ...' if n > 4 else ''} | first {r['date']}, latest {r['updated']}"
                  + (f" | {r['comment']}" if r["comment"] else "") + (f" | {r['journal']}" if r["journal"] else ""))
            if len(ids) <= 4:
                print("   ABSTRACT: " + r["abstract"])
    elif cmd == "find":
        n = int(opt(a, "--n", 15)); y = opt(a, "--from", None)
        q = " AND ".join("all:" + (f'"{w}"' if " " in w else w) for w in re.findall(r'"([^"]+)"|(\S+)', " ".join(a)) for w in w if w)
        if y:
            q += f" AND submittedDate:[{y}01010000 TO 203001010000]"
        for r in arx(urllib.parse.urlencode(dict(search_query=q, max_results=n, sortBy="submittedDate" if y else "relevance", sortOrder="descending"))):
            print(f"{r['id']}  {r['date']}  {r['title']}  [{len(r['authors'])} authors] {r['comment'][:80]}\n   {r['abstract'][:260]}")
    elif cmd in ("get", "grep", "show", "tables"):
        ref = a.pop(0); c = int(opt(a, "--c", 300)); mx = int(opt(a, "--m", 8)); d = load(ref); t = d["text"]
        head = f"{d['title'][:140]} | {d['url']} | {d['kind']}, {len(t)} chars, {len(d['tables'])} tables"
        if cmd == "get":
            print(head)
            print("\n".join(f"  @{m.start()} {m.group(1)[:110]}" for m in list(re.finditer(r"\n## ([^\n]+)", t))[:70]))
        elif cmd == "show":
            s = int(a[0]); L = int(a[1]) if len(a) > 1 else 3000; print(head); print(t[s:s + L])
        elif cmd == "tables":
            if a:
                cap, body = d["tables"][int(a[0]) - 1]; print(cap); print(body[:9000])
            else:
                print(head); [print(f"  [{i}] {cap[:200]}") for i, (cap, _) in enumerate(d["tables"], 1)]
        else:
            print(head); flat = re.sub(r"(\w)-\n\s*(\w)", r"\1\2", t) if d["kind"] == "pdf" else t
            sec = flat; search = re.sub(r"\s", " ", flat); k = 0; last = -10 ** 9
            for m in re.finditer(a[0], search, re.I):
                if m.start() < last:
                    continue
                k += 1; s = max(0, m.start() - c); e = min(len(search), m.end() + c); last = e
                print(f"--- match {k} at {100 * m.start() // max(1, len(search))}% @{m.start()} in: {section(sec, m.start())}\n" + re.sub(r" {2,}", "  ", search[s:e]).strip())
                if k >= mx:
                    break
            if not k:
                print("NO MATCH. Try a looser pattern (the number alone, or fewer words).")
    elif cmd == "oa":
        n = int(opt(a, "--n", 10)); y = opt(a, "--from", None)
        q = dict(search=" ".join(a), select="id,title,publication_year,primary_location,cited_by_count,doi,best_oa_location,type", **{"per-page": n})
        if y:
            q["filter"] = f"from_publication_date:{y}-01-01"
        for w in json.loads(fetch("https://api.openalex.org/works?" + urllib.parse.urlencode(q))[0])["results"]:
            v = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "?"
            print(f"{w['publication_year']}  {w['title']}\n   {v} | {w['type']} | cited {w['cited_by_count']} | {w.get('doi') or w['id']} | open: {((w.get('best_oa_location') or {}).get('pdf_url') or (w.get('best_oa_location') or {}).get('landing_page_url') or 'no')}")
    elif cmd == "doi":
        w = json.loads(fetch("https://api.openalex.org/works/doi:" + a[0].replace("https://doi.org/", ""))[0])
        inv = w.get("abstract_inverted_index") or {}
        ab = " ".join(x for _, x in sorted((p, k) for k, v in inv.items() for p in v))
        print(f"{w['title']} ({w['publication_year']}) cited {w['cited_by_count']} | {((w.get('primary_location') or {}).get('source') or {}).get('display_name')} | authors: {', '.join(x['author']['display_name'] for x in w['authorships'][:8])}\nretracted: {w.get('is_retracted')}\nopen copy: {(w.get('best_oa_location') or {}).get('pdf_url') or (w.get('best_oa_location') or {}).get('landing_page_url')}\nABSTRACT: {ab or 'none in OpenAlex'}")
    elif cmd == "pm":
        n = opt(a, "--n", 10); b = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        ids = json.loads(fetch(b + "esearch.fcgi?" + urllib.parse.urlencode(dict(db="pubmed", retmode="json", sort="relevance", retmax=n, term=" ".join(a))))[0])["esearchresult"]["idlist"]
        if not ids:
            print("no results"); return
        r = json.loads(fetch(b + "esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(ids))[0])["result"]
        for i in ids:
            print(f"{r[i]['pubdate'][:4]}  {r[i]['title']}\n   {r[i]['source']} | https://pubmed.ncbi.nlm.nih.gov/{i}/")
    elif cmd == "hn":
        n = opt(a, "--n", 10)
        for h in json.loads(fetch("https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode(dict(query=" ".join(a), tags="story", hitsPerPage=n)))[0])["hits"]:
            print(f"{h['created_at'][:10]}  {h['title']}  [{h.get('points')} points, {h.get('num_comments')} comments]\n   {h.get('url') or ''}  https://news.ycombinator.com/item?id={h['objectID']}")
    else:
        print(__doc__)


PAGE = 5000


def small_page(a):
    """Print at most PAGE characters: long output is what makes a helper expensive."""
    import io, contextlib
    page = PAGE
    if a and a[0] == "show": page = 16000   # a slice is as long as you asked for
    if "--page" in a: i = a.index("--page"); page = min(int(a[i + 1]), 16000); del a[i:i + 2]
    buf = io.StringIO(); code = None
    try:
        with contextlib.redirect_stdout(buf): main(a)
    except SystemExit as e: code = e.code
    t = buf.getvalue()
    print(t if len(t) <= page else t[:page] + f"\n[cut here: {len(t) - page} more characters. Use a narrower pattern, a smaller --m or --n, or show with a later START]", end="")
    if code not in (None, 0): sys.exit(code)


if __name__ == "__main__":
    small_page(sys.argv[1:])
