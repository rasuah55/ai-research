"""python3 tests/tracker/test_plan.py [seed] [random runs]   checks tools/plan.py in a throwaway copy; the real status is never touched"""
import os, sys, shutil, tempfile, random, io, contextlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = tempfile.mkdtemp(); os.makedirs(T + "/run"); os.environ["PLAN_ROOT"] = T
for f in ("intent.md", "steps.json"): shutil.copy(f"{ROOT}/run/{f}", T + "/run/" + f)
sys.path.insert(0, ROOT + "/tools"); import plan as P


def do(*a):
    """returns (allowed, text)"""
    o = io.StringIO()
    try:
        with contextlib.redirect_stdout(o): P.run([str(x) for x in a])
        return True, o.getvalue().strip()
    except SystemExit as e: return e.code in (None, 0, False), str(e.code)
def ok(*a):
    y, t = do(*a); assert y, (a, t); return t
def refuse(word, *a):
    y, t = do(*a); assert not y and word in t, (a, y, t)
def fresh():
    for x in ("status.json",):
        if os.path.exists(f"{T}/run/{x}"): os.remove(f"{T}/run/{x}")
    for x in ("work", "rounds"): shutil.rmtree(f"{T}/run/{x}", ignore_errors=True)
    shutil.copy(f"{ROOT}/run/intent.md", T + "/run/intent.md"); P.save(P.load())
def write(s, t="x"):
    os.makedirs(f"{T}/run/work/{s}", exist_ok=True); open(f"{T}/run/work/{s}/notes.md", "a").write(t)
def sess(*a):
    s = ok("open", *a); write(s); ok("in", s); return s
def setup():
    fresh(); ok("open", "A1", "coordinator", "opus")
    for x in ("A1", "A3", "A4", "A2"):
        ok("start", x)
        if x == "A2": sess("A2", "blind check", "haiku")
        ok("done", x, "shown")
def to_gaps(n):
    setup(); ok("start", "1"); sess("1", "fresh draft", "opus"); refuse("not in yet", "done", "1", "x"); sess("1", "building draft", "opus"); ok("done", "1", "x")
    ok("start", "2"); sess("2", "analyst", "opus"); [ok("gap", f"q{i}", "c") for i in range(n)]; sess("2", "gatekeeper", "opus"); ok("done", "2", "x")
def first_pass(n):
    to_gaps(n); ok("start", "3")
    for i in range(1, n + 1): sess("3", "blind team", "sonnet", f"G{i}"); sess("3", "ideas team", "sonnet", f"G{i}")
    ok("done", "3", "x"); ok("start", "4"); sess("4", "analyst", "opus"); ok("done", "4", "x"); ok("start", "5")
def trial():
    ok("done", "A5", "three picked"); ok("start", "6"); sess("6", "task picker", "opus"); [sess("6", "trial", "opus") for _ in range(12)]; sess("6", "gatekeeper", "opus"); ok("done", "6", "said")
count = lambda: len(P.load()["sessions"])

# 1. the usual run, the longest run, and the run without gaps
first_pass(3); refuse("gatekeeper has handed in", "settle", "G1", "a"); sess("5", "gatekeeper", "opus"); refuse("settled or parked", "done", "5", "x")
[ok("settle", f"G{i}", "a") for i in (1, 2, 3)]; ok("done", "5", "x"); refuse("comes after A5", "start", "6"); trial(); assert count() == 28, count()
assert "finished" in ok("next"); ok("change", "x"); refuse("once already", "change", "y"); sess("after", "change", "opus")
first_pass(3); sess("5", "gatekeeper", "opus"); ok("again", "G1", "G2", "G3", "new evidence"); ok("start", "3"); refuse("pass 1", "open", "3", "blind team", "sonnet", "G1")
[sess("3", "second look", "opus", f"G{i}") for i in (1, 2, 3)]; ok("done", "3", "x"); ok("start", "4"); sess("4", "analyst", "opus"); ok("done", "4", "x"); ok("start", "5"); sess("5", "gatekeeper", "opus")
refuse("last", "again", "G1", "more"); [ok("park", f"G{i}", "a") for i in (1, 2, 3)]; ok("done", "5", "x"); trial(); assert count() == 33, count()
to_gaps(0); trial(); assert P.load()["steps"]["4"]["is"] == "skip"; zero = count()

# 2. what it must refuse
fresh(); refuse("comes after", "start", "1"); refuse("comes after", "start", "3"); refuse("isn't under way", "open", "1", "fresh draft", "opus"); refuse("for the person", "start", "A5")
to_gaps(2); refuse("step 2", "gap", "q", "c"); ok("start", "3"); refuse("runs on", "open", "3", "blind team", "haiku", "G1"); refuse("no gap", "open", "3", "blind team", "sonnet", "G9")
sess("3", "blind team", "sonnet", "G1"); refuse("had its", "open", "3", "blind team", "sonnet", "G1"); refuse("building sessions left", "cut", "x")
first_pass(1); sess("5", "gatekeeper", "opus"); ok("settle", "G1", "a"); ok("done", "5", "x"); ok("done", "A5", "x"); ok("start", "6"); sess("6", "trial", "sonnet"); refuse("one model", "open", "6", "trial", "opus"); refuse("sessions left", "cut", "x"); refuse("not in yet", "done", "6", "x")
setup(); ok("start", "1"); s = ok("open", "1", "fresh draft", "opus"); refuse("nothing is saved", "in", s); refuse("still working", "revise", "a", "b")
ok("stopped", s, "limit"); ok("resume", s); ok("stopped", s, "limit"); ok("resume", s); ok("stopped", s); ok("resume", s); write(s, "more"); ok("stopped", s); ok("resume", s); assert "person" in ok("stopped", s); refuse("is over", "resume", s)
refuse("answered first", "open", "1", "fresh draft", "opus"); ok("answered", "Q1", "again"); sess("1", "fresh draft", "opus")
to_gaps(1); refuse("judged first", "round", "x"); first_pass(1); sess("5", "gatekeeper", "opus"); ok("settle", "G1", "a"); ok("done", "5", "x"); ok("done", "A5", "x"); ok("start", "6")
[sess("6", "trial", "opus") for _ in range(4)]; refuse("judged first", "round", "x"); sess("6", "gatekeeper", "opus"); n = count(); ok("round", "learned"); st = P.load()                       # a second round: numbers go on, limits start again
assert st["steps"]["A3"]["is"] == "done" and st["steps"]["A5"]["is"] == st["steps"]["1"]["is"] == "no" and P.used(st) == (1, 0) and os.path.exists(T + "/run/rounds/1/status.json"); refuse("judged first", "round", "x")
ok("start", "1"); assert sess("1", "fresh draft", "opus") == f"S{n + 1}"; sess("1", "building draft", "opus"); ok("done", "1", "x"); ok("start", "2"); sess("2", "analyst", "opus"); assert ok("gap", "q", "c") == "G2"; assert "Round 2" in "\n".join(P.page())
fresh(); open(T + "/run/intent.md", "a").write("changed"); refuse("Only the person", "start", "A1"); assert "Stopped" in "\n".join(P.page()); ok("intent", "they said so"); ok("start", "A1")

# 3. random runs: limits always hold, it always ends, and it is never stuck
SEED, RUNS = (int(sys.argv[1]) if len(sys.argv) > 1 else 7), (int(sys.argv[2]) if len(sys.argv) > 2 else 100)
R = random.Random(SEED); most = longest = 0; ends = {}
def act(st, p):
    """one sensible or careless move; returns False when nothing is left to do"""
    L = [s for s in st["sessions"] if s["is"] in ("running", "stopped", "waiting") and s["role"] != "coordinator"]
    for q in st["questions"]:
        if not q["answer"]:
            sid = q["q"].split()[0]; ok("answered", q["id"], "x")
            if R.random() < .5: ok("without", sid, "x")
            return True
    if L:
        s = R.choice(L)
        if s["is"] != "running": ok("resume", s["id"]); return True
        x = R.random()
        if x < .25: ok("stopped", s["id"], *R.choice([[], [], ["limit"]]))
        elif x < .35: write(s["id"])
        else: write(s["id"]); ok("in", s["id"])
        return True
    for g in st["gaps"]:                                                             # a gap whose session gave up is parked
        if g["is"] == "open" and any(s["gap"] == g["id"] and s["is"] == "given up" for s in st["sessions"]): ok("park", g["id"], "x"); return True
    on = next((s["id"] for s in p["steps"] if st["steps"][s["id"]]["is"] == "on"), None)
    if on:
        for role, r in p["roles"].get(on, {}).items():
            for g in ([g["id"] for g in st["gaps"] if g["is"] == "open"] if r.get("per_gap") else [None]):
                y, t = do("open", on, role, r["models"][0], *([g] if g else []))
                if y: return True
                if "for building are used" in t:
                    [ok("park", g["id"], "x") for g in st["gaps"] if g["is"] == "open"]
                    if st["steps"]["2"]["is"] == "done": ok("cut", "x"); return True
                    return "early"
        if on == "6" and len(st["sessions"]) >= 34 and P.missing(st, p, "6"): ok("cut", "x")
        if on == "2" and not st["gaps"]: [ok("gap", "q", "c") for _ in range(R.randint(1, 3))]
        if on == "5":
            o = [g["id"] for g in P.load()["gaps"] if g["is"] == "open"]
            if o and R.random() < .6 and do("again", *o, "x")[0]: return True
            [ok(R.choice(["settle", "park"]), g, "x") for g in o]
        ok("done", on, "x"); return True
    if st["steps"]["A5"]["is"] == "no" and R.random() < .3: ok("done", "A5", "x"); return True
    for s in p["steps"]:
        if do("start", s["id"])[0]: return True
    return False if st["steps"]["6"]["is"] == "done" else (ok("done", "A5", "x") is not None)
for k in range(RUNS):
    fresh(); ok("open", "A1", "coordinator", "opus"); n = 0; p = P.plan()
    while True:
        r = act(P.load(), p); st = P.load(); n += 1; b, t = P.used(st)
        assert len(st["sessions"]) <= 34 and b <= 20 and st["pass"] <= 2 and len(st["gaps"]) <= 3, (b, t)
        assert n < 2000, "never ends"
        if r is False or r == "early": break
    e = "early" if r == "early" else "finished"; ends[e] = ends.get(e, 0) + 1; most = max(most, len(st["sessions"])); longest = max(longest, n)
print(f"All checks passed. Usual run 28 sessions, longest planned 33, without gaps {zero}. {RUNS} random runs, seed {SEED}: {ends}, at most {most} sessions, at most {longest} moves.")
shutil.rmtree(T)
