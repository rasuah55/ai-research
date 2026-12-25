"""run.py DATA OUT [from:to | id,id,...]: runs the arms of plan.md through `claude -p`. DATA holds one.csv and test.csv of MedCalc-Bench Verified."""
import csv, json, os, random, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
csv.field_size_limit(10**9)
data, out = sys.argv[1], sys.argv[2]; pick = sys.argv[3] if len(sys.argv) > 3 else "0:55"
MODEL = os.environ.get("ARM_MODEL", "sonnet"); ARMS = os.environ.get("ARMS", "none,generic,fit,misfit,late_fit,late_check").split(",")
one = {r["Calculator ID"]: r for r in csv.DictReader(open(f"{data}/one.csv"))}
rnd = random.Random(38); by = {}
for r in csv.DictReader(open(f"{data}/test.csv")): by.setdefault(r["Calculator ID"], []).append(r)
ids = sorted(by, key=int); items = {i: rnd.choice(by[i]) for i in ids}
def neighbour(i):                                   # the next calculation of the same category, round the end
    same = [j for j in ids if one[j]["Category"] == one[i]["Category"]]
    return same[(same.index(i) + 1) % len(same)]
SYS = "You work out clinical values from patient notes. Think it through, then end with one line: ANSWER: <the value alone>. Use a number without unit; a date as MM/DD/YYYY; a gestational age as (weeks, days)."
GENERIC = """From our library, a procedure for careful work:
1. Say exactly which formula or criteria the question calls for, and write all of them down before using any.
2. Go through them one by one. For each, find the passage in the note that decides it. Don't skip any and don't add any.
3. What the note doesn't mention counts as absent or normal.
4. Check units, and which moment in the note each value belongs to.
5. Add up or calculate again from the parts before you answer."""
def example(i): return "From our library, a worked example. It may or may not fit this case; the patient is another one.\nQuestion: " + one[i]["Question"] + "\nSolution: " + one[i]["Ground Truth Explanation"]
def task(r): return "Patient note:\n" + r["Patient Note"] + "\n\nQuestion: " + r["Question"]
def call(prompt, resume=None):
    cmd = ["claude", "-p", "--model", MODEL, "--effort", "medium", "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands", "--output-format", "json", "--system-prompt", SYS]
    if resume: cmd += ["--resume", resume, "--fork-session"]
    for _ in range(3):
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=os.path.join(out, "empty"), timeout=600)
        try:
            d = json.loads(p.stdout)
            if not d.get("is_error"): return d
        except ValueError: pass
    return {"result": "", "error": (p.stdout + p.stderr)[-300:]}
def right(text, r):
    m = re.findall(r"ANSWER:\s*\**\s*(.+)", text or "")
    if not m: return None
    a, g = m[-1].strip().strip("*. "), r["Ground Truth Answer"].strip()
    if r["Output Type"] == "date":
        nums = lambda s: [int(x) for x in re.findall(r"\d+", s)]
        return nums(a) == nums(g)
    x = re.search(r"-?\d+(?:\.\d+)?", a.replace(",", ""))
    if not x: return False
    lo, hi = sorted((float(r["Lower Limit"]), float(r["Upper Limit"])))
    return lo - 1e-6 <= float(x.group()) <= hi + 1e-6
def one_item(i):
    r = items[i]; res = {"id": i, "name": r["Calculator Name"], "category": r["Category"], "model": MODEL, "arms": {}}
    def keep(arm, d):
        u = d.get("usage") or {}
        res["arms"][arm] = {"right": right(d.get("result"), r), "answer": (re.findall(r"ANSWER:\s*(.+)", d.get("result") or "") or [""])[-1][:40], "truth": r["Ground Truth Answer"], "cost": d.get("total_cost_usd"), "out": u.get("output_tokens"), "error": d.get("error")}
        return d
    first = keep("none", call(task(r)))
    if "generic" in ARMS: keep("generic", call(GENERIC + "\n\n" + task(r)))
    if "fit" in ARMS: keep("fit", call(example(i) + "\n\n" + task(r)))
    if "misfit" in ARMS: keep("misfit", call(example(neighbour(i)) + "\n\n" + task(r)))
    s = first.get("session_id")
    if s and "late_fit" in ARMS: keep("late_fit", call(example(i) + "\n\nGo over your answer once more with this and correct it if needed. End with the ANSWER line.", s))
    if s and "late_check" in ARMS: keep("late_check", call("Go over your answer once more and correct it if needed. End with the ANSWER line.", s))
    return res
os.makedirs(os.path.join(out, "empty"), exist_ok=True)
todo = ids[slice(*map(int, pick.split(":")))] if ":" in pick else pick.split(",")
with ThreadPoolExecutor(6) as ex, open(f"{out}/results-{MODEL}-{pick.replace(':', '_').replace(',', '_')}.jsonl", "w") as f:
    for res in ex.map(one_item, todo):
        f.write(json.dumps(res) + "\n"); f.flush()
