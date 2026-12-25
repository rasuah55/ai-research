"""harder.py TABLES DOCUMENTS OUT - the second set for test 2: 200 questions about 20 tables, written by this script, answers worked out by code.

Five kinds, two of each per table: count rows over a line, count rows that meet two conditions, add up four values, find the n-th highest value,
compare two averages. Needed because Haiku got too few of the 40 hand-written questions wrong to judge the retry formula.
"""
import json, random, re, sys

# paper, table number in our text version, what a row is, columns (index in the row: name), how to build rows
T = [("2603.00520", 15, "repositories", {1: "Instances", 2: "Strengthened", 3: "Rate"}, ""),
     ("2603.22455", 2, "models", {2: "E-Hit@1", 3: "H-Hit@1", 4: "A-Hit@1", 5: "A-MRR@10", 6: "A-R@20"}, ""),
     ("2507.09089", 20, "named repositories (leave out the anonymized rows)", {1: "Stars", 2: "Forks", 3: "Committers", 5: "Age", 6: "AI-allowed issues", 7: "AI-disallowed issues"}, "-Anonymized"),
     ("2609.24574", 9, "models", {1: "10 bins", 2: "15 bins (primary)", 3: "20 bins", 4: "15 equal-mass"}, ""),
     ("2609.33812", 13, "rows (one per agent and model)", {3: "List-price cost per run", 5: "Compliant mean", 6: "Best of 3, median"}, ""),
     ("2611.05548", 7, "writers (leave out the row 'All writers')", {1: "First round: Score", 2: "After three rounds: Without feedback", 3: "After three rounds: With feedback", 5: "Tool calls (of 140)", 6: "Minutes (of 100)"}, "-All writers"),
     ("2602.12670", 11, "rows (one per harness and model, leave out the row 'Mean')", {2: "No Sk.", 3: "With Sk.", 4: "Delta (pp)", 5: "g (%)"}, "two -Mean"),
     ("2512.08296", 12, "models", {1: "Index", 2: "AA-LCR", 4: "MMLU-Pro", 5: "GPQA Diamond", 6: "AIME 25", 7: "LiveCode", 8: "SciCode", 9: "IFBench"}, ""),
     ("2611.30243", 11, "rows (one per evidence and hint)", {2: "Qwen3.5", 3: "Nemotron", 4: "Gemma", 5: "gpt-oss", 6: "Pooled"}, "two carry"),
     ("2610.41025", 15, "models", {1: "Causal repair", 3: "Agreement with the consensus step"}, ""),
     ("2510.18254", 4, "models", {1: "Initial, M", 2: "Initial, SD", 3: "Post-reflection, M", 4: "Post-reflection, SD"}, ""),
     ("2610.06191", 2, "conditions", {1: "Qwen2.5 7B", 2: "Llama-3.1 8B", 3: "Qwen3 8B"}, ""),
     ("2604.03616", 9, "rows (formats and models, leave out the row 'All')", {1: "No GCD, Valid", 2: "No GCD, Acc", 3: "+GCD, Valid", 4: "+GCD, Acc"}, "-All"),
     ("2611.32946", 7, "rows (one per model and harness, leave out the rows 'Average')", {1: "Pass@1", 2: "Lowest effort", 3: "Middle effort", 4: "Highest effort", 5: "Pass 3"}, "group -Average"),
     ("2608.05212", 12, "rows (one per model and method)", {1: "FPS", 2: "Lat.", 3: "Calls", 4: "In K", 5: "Out K"}, "group"),
     ("2605.12978", 23, "rows (one per batch size, mode and condition)", {3: "Step 100", 4: "Step 200"}, "three"),
     ("2610.18522", 3, "rows (one per strategy and model)", {2: "0 added skills", 3: "10 added skills", 4: "100 added skills", 5: "1k added skills"}, "group -Model"),
     ("2604.24978", 1, "rows", {1: "HAA", 2: "Cov.", 3: "Read.", 4: "IIR"}, "group"),
     ("2611.14581", 10, "judges (the two reference rows included)", {4: "Overall", 5: "False pass (A1)", 6: "False fail (A1)", 8: "Human A3 fails caught"}, ""),
     ("2605.23899", 10, "rows (one per domain and target, leave out the row 'Average')", {2: "No Skill", 3: "Original", 4: "Plausibility (7-dim)", 5: "Validated (3-dim)"}, "two shift -Average")]


def num(c):
    c = c.replace("−", "-").split("\\pm")[0].split("[")[0].split("±")[0]; m = re.search(r"-?\s*\d[\d,]*\.?\d*|-?\s*\.\d+", c)
    return (float(m.group(0).replace(",", "").replace(" ", "")), len(m.group(0).split(".")[1]) if "." in m.group(0) else 0) if m else None


def table(text, cols, how):
    out, group, first = [], "", ""; need = max(cols); drop = [h[1:] for h in re.findall(r"-[A-Z][a-z]+(?: [a-z]+)?", how)]
    for l in text.split("\n"):
        r = [c.strip() for c in l.split(" | ")]; full = [c for c in r if c]
        if "group" in how and len(full) == 1: group = full[0]; continue
        if "shift" in how and len(r) == 7: r = [first] + r   # the domain stands only in the first of its three rows
        if len(r) <= need or any(num(r[c]) is None for c in cols): continue
        if any(re.search("[A-Za-z]{2}", r[c].replace("\\pm", "")) for c in cols): continue
        if "carry" in how: r[0] = r[0] or first
        first = r[0] or first
        if any(r[0].startswith(d) for d in drop): continue
        name = " / ".join(([group] if group else []) + r[:3 if "three" in how else 2 if "two" in how else 1])
        out.append((name, {c: num(r[c]) for c in cols}))
    assert len({n for n, _ in out}) == len(out), out
    return out


def questions(D):
    rng = random.Random(20261225); Q = []
    for paper, n, what, cols, how in T:
        cap, text = D[paper]["tables"][n - 1]; rows = table(text, cols, how); where = f'In the table "{" ".join(cap.split())[:90].strip()}"'; names = [a for a, _ in rows]; val = lambda a, c: dict(rows)[a][c][0]
        dp = {c: max(v[c][1] for _, v in rows) for c in cols}; made = set()
        def line(c, low, high):   # a line that falls between two values, so that nothing sits on it
            v = sorted({x[c][0] for _, x in rows}); ok = [(a + b) / 2 for a, b in zip(v, v[1:]) if low <= sum(x[c][0] > (a + b) / 2 for _, x in rows) <= high]
            if not ok: return None
            m = rng.choice(ok); near = [x for x in v]; r = round(m, dp[c]); return r if r not in near else round(m, dp[c] + 1)
        for kind in ("count", "both", "total", "rank", "average"):
            k = t = 0
            while k < 2:
                t += 1; assert t < 400, (paper, kind); c = rng.choice(list(cols)); x = None
                if kind == "count":
                    v = line(c, 3, max(3, len(rows) - 3)); up = rng.random() < .5
                    if v is None: continue
                    q = f"{where}, how many {what} have a value {'above' if up else 'below'} {v} in the column '{cols[c]}'?"; x = sum((val(a, c) > v) == up for a in names); p = 0
                if kind == "both":
                    d = rng.choice([z for z in cols if z != c]); v, w = line(c, 3, len(rows) - 2), line(d, 2, len(rows) - 3)
                    if v is None or w is None: continue
                    x = sum(val(a, c) > v and val(a, d) < w for a in names); p = 0
                    if x < 2: continue
                    q = f"{where}, how many {what} have a value above {v} in the column '{cols[c]}' and at the same time a value below {w} in the column '{cols[d]}'?"
                if kind == "total":
                    s = rng.sample(names, 4); q = f"{where}, add up the values in the column '{cols[c]}' for these four rows: {'; '.join(s)}. What is the total?"; x = sum(val(a, c) for a in s); p = dp[c]
                if kind == "rank":
                    v = sorted((val(a, c) for a in names), reverse=True); i = rng.randint(3, max(3, len(v) // 2 + 1))
                    if len(set(v[:i + 1])) < i + 1: continue
                    q = f"{where}, take the {what}. What is the {['', '', '', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth', 'thirteenth'][i]}-highest value in the column '{cols[c]}'?"; x = v[i - 1]; p = dp[c]
                if kind == "average":
                    s = rng.sample(names, 6); a, b = s[:3], s[3:]; x = sum(val(z, c) for z in a) / 3 - sum(val(z, c) for z in b) / 3; p = dp[c] + 1
                    if x <= 0: continue
                    q = f"{where}, take the column '{cols[c]}'. By how much is the average of {'; '.join(a)} higher than the average of {'; '.join(b)}? Give {p} decimal place{'s' if p > 1 else ''}."
                if (kind, q) in made: continue
                made.add((kind, q)); k += 1; Q.append(dict(id=f"h{len(Q) + 1:03d}", kind=kind, source=f"https://arxiv.org/abs/{paper}", question=q, answer=round(x, p) if p else int(round(x)), exact=x, places=p))
    return Q


if __name__ == "__main__":
    sys.path.insert(0, sys.argv[1]); from tabs import D
    docs = {x["source"]: x["doc"] for x in json.load(open(sys.argv[2]))}; Q = questions(D)
    json.dump([dict(x, doc=docs[x["source"]]) for x in Q], open(sys.argv[3], "w")); json.dump(Q, open(__file__.replace("harder.py", "harder.json"), "w"), indent=1, ensure_ascii=False); print(len(Q), "questions")
