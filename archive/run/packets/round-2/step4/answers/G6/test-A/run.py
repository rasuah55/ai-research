"""Runs one way of dividing the job. Usage: run.py JOBSDIR JOB WAY. Appends to results.jsonl beside JOBSDIR."""
import json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
base, job, way = sys.argv[1:4]; files = f"{base}/{job}/files"; names = sorted(os.listdir(files))
ASK = ("Small faults were planted in Python files: one comparison, 'and'/'or', or plus/minus in a line was changed, so the code no longer does what it should. "
       "The number is unknown. Find them. Use only what is in this folder. {how}\nEnd with only the list, one per line, as: file.py:LINE  the faulty line. Leave out anything you do not believe is a planted fault.\n")
def call(prompt, model, effort, tools="", cwd=None):
    cwd = cwd or tempfile.mkdtemp(dir=os.path.dirname(base))
    r = subprocess.run(["claude", "-p", "--safe-mode", "--tools", tools, "--model", model, "--effort", effort, "--no-session-persistence", "--output-format", "json"],
                       input=prompt, capture_output=True, text=True, cwd=cwd, timeout=1500)
    d = json.loads(r.stdout); return d["result"], d["total_cost_usd"], {m: round(u["costUSD"], 4) for m, u in d["modelUsage"].items()}, d["num_turns"], len(d.get("permission_denials") or [])
def numbered(f): return "\n".join(f"{i} {l}" for i, l in enumerate(open(f"{files}/{f}").read().split("\n"), 1))
def found(text): return sorted({(a, int(b)) for a, b in re.findall(r"(part\d+\.py):(\d+)", text)})
def split(model, effort):
    with ThreadPoolExecutor(5) as p:
        return list(p.map(lambda f: call(ASK.format(how="The whole file follows, with line numbers.") + f"\n{f}\n{numbered(f)}", model, effort), names))
HELP = ("Do not read the files yourself. Hand the reading to helpers with the Agent tool (subagent_type general-purpose, model {m}), one per file, side by side; "
        "tell each what kind of fault to look for and have it quote suspicious lines with their number. Then judge what they bring, and look at single lines yourself where in doubt.")
t = time.time(); kind, model, effort = way.split("-")
if kind == "whole": runs = [call(ASK.format(how="Read every file in full."), model, effort, "Read,Grep,Glob", files)]
elif kind.startswith("help"): runs = [call(ASK.format(how=HELP.format(m=kind[4:])), model, effort, "Read,Grep,Glob,Agent", files)]
elif kind == "split": runs = split(model, effort)
elif kind == "sift":
    first = [json.loads(l) for l in open(f"{base}/../results.jsonl")]; first = [r for r in first if r["job"] == job and r["way"] == "split-haiku-medium"][-1]
    bits = []
    for f, n in first["reported"]:
        L = numbered(f).split("\n"); bits.append(f"--- {f}, reported line {n}\n" + "\n".join(L[max(0, n - 13):n + 12]))
    runs = [call(ASK.format(how="A weaker reader reported the lines below; many reports are wrong. Judge each from the lines around it.") + "\n".join(bits), model, effort)]
    runs.append(("", first["cost"], first["by_model"], 0, 0))
text = "\n".join(r[0] for r in (runs[:1] if kind == "sift" else runs)); got = found(text)
key = [(f, x["line"]) for f, v in json.load(open(f"{base}/{job}-key.json")).items() for x in v["faults"]]
hit = [k for k in key if any(k[0] == g[0] and abs(k[1] - g[1]) <= 2 for g in got)]
false = [g for g in got if not any(k[0] == g[0] and abs(k[1] - g[1]) <= 2 for k in key)]
by = {}
for r in runs:
    for m, c in r[2].items(): by[m] = round(by.get(m, 0) + c, 4)
row = dict(job=job, way=way, found=len(hit), of=len(key), false=len(false), cost=round(sum(r[1] for r in runs), 4), by_model=by, seconds=round(time.time() - t), turns=sum(r[3] for r in runs), denied=sum(r[4] for r in runs), reported=got, missed=[k for k in key if k not in hit])
open(f"{base}/../results.jsonl", "a").write(json.dumps(row) + "\n"); print({k: v for k, v in row.items() if k != "reported"}, flush=True)
