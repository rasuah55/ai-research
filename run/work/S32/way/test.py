"""python3 test.py   Runs every path of way.py with a stand-in for the model. Uses no quota and touches nothing outside a temporary folder."""
import glob, json, os, subprocess, sys, tempfile, time
T = tempfile.mkdtemp(); H = T + "/h"; HERE = os.path.dirname(os.path.abspath(__file__)); W = HERE + "/way.py"; os.makedirs(T + "/bin")
sh = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True).stdout
sh(f"""cd {T}; git init -q --bare -b main r.git; git clone -q r.git seed; cd seed; git checkout -q -b main; cp -r '{HERE}/way.py' '{HERE}/CLAUDE.md' '{HERE}/.claude' .; mkdir cards
echo '- old lesson' > lessons.md; : > wishes.md; printf 'When: sums matter\\nWork them out again.' > cards/sums.md
git add -A; git -c user.name=t -c user.email=t@t commit -qm s; git push -q origin main; mkdir {H}; git clone -q {T}/r.git {H}/store""")
env = {**os.environ, "WAY_HOME": H, "PATH": T + "/bin:" + os.environ["PATH"], "HOME": T, **{f"GIT_{w}_{k}": "t@t" for w in ("AUTHOR", "COMMITTER") for k in ("NAME", "EMAIL")}}
env.pop("WAY_OFF", None); bad = 0
def ok(name, c):
    global bad; bad += not c; print("ok  " if c else "FAIL", name)
# the stand-in: keeps what it was asked and by which model, and answers what the test wants
open(T + "/bin/claude", "w").write(f"""#!/usr/bin/env python3
import sys,json; t=sys.stdin.read(); a=sys.argv; m=a[a.index('--model')+1]
open('{T}/asked','w').write(t); open('{T}/calls','a').write(m+'\\n'); sys.stdout.write(open('{T}/answer').read())"""); os.chmod(T + "/bin/claude", 0o755)
def answer(f=(), cards=(), left=()): open(T + "/answer", "w").write(json.dumps({"structured_output": {"after": "a", "findings": list(f), "open": list(left), "cards": list(cards)}, "total_cost_usd": .02}))
calls = lambda: open(T + "/calls").read().split() if os.path.exists(T + "/calls") else []
def wait(f):
    for _ in range(80):
        if f(): return True
        time.sleep(.1)
def hook(kind, sid="aaaa1111", **k):
    r = subprocess.run([sys.executable, W], input=json.dumps({"hook_event_name": kind, "session_id": sid, "transcript_path": f"{T}/{sid}.jsonl", **k}), capture_output=True, text=True, env=env)
    assert not r.stderr, r.stderr; return json.loads(r.stdout) if r.stdout.strip() else {}
n = 0
def step(dollars, sid="aaaa1111", err=False, inp=None, got="fine"):
    global n; n += 1
    with open(f"{T}/{sid}.jsonl", "a") as f:
        f.write(json.dumps({"type": "assistant", "message": {"id": f"m{n}", "model": "claude-opus-x", "usage": {"output_tokens": int(dollars / 20e-6)}, "content": [{"type": "tool_use", "id": f"t{n}", "name": "Bash", "input": inp or {"command": f"do {n}"}}]}}) + "\n")
        f.write(json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{n}", "is_error": err, "content": got}]}}) + "\n")
    return hook("PostToolBatch", sid, tool_calls=[{"tool_input": inp or {}}])
say = lambda t, sid="aaaa1111": hook("UserPromptSubmit", sid, prompt=t)
stop = lambda t, sid="aaaa1111", again=False: hook("Stop", sid, last_assistant_message=t, stop_hook_active=again)
ctx = lambda o: o.get("hookSpecificOutput", {}).get("additionalContext", "")
F = {"kind": "lost", "person": "only in blue", "work": "", "why": "w", "fix": "f", "lesson": ""}
rec = lambda sid: (glob.glob(f"{H}/store/work/*-{sid[:4]}.md") or [""])[0]

answer(); hook("SessionStart", source="startup"); say("What is 7 times 8?")
ok("plain question: no model, no text, no record", stop("56") == {} and not calls() and not rec("aaaa"))
L = "bbbb2222"; say("Make the sign, only in blue. The key is important.", L); say("<task-notification> make it red", L)
ok("small work: silent", step(.1, L) == {} and not calls())
answer([F, {**F, "person": "never said this"}], ["sums.md"], ["the frame"])
o = step(.2, L); ok("first look starts without the session waiting", o == {} and wait(lambda: os.path.exists(f"{H}/run/{L}/mid.json.out")))
a = open(T + "/asked").read(); ok("it sees the person's words, unharmed, and no machine message as theirs", "The key is important" in a.split("# Steps")[0] and "make it red" not in a)
o = ctx(step(.01, L)); ok("finding and card arrive; an invented quote doesn't", "only in blue" in o and "never said" not in o and "Work them out again" in o)
ok("a record exists before the work ends", wait(lambda: rec(L)) and "still at work" in open(rec(L)).read())
for _ in range(3): o = step(.001, L, err=True, got="no such file")
ok("three failures in a row name the fresh helper", "fresh" in ctx(o))
o = ctx(hook("SessionStart", L, source="compact")); ok("after shortening the exact words are back, with what is open", "only in blue" in o and "the frame" in o)
answer([F]); k = len(calls()); o = stop("Done, it is green.", L); ok("answer after more work: sent back with the finding", o.get("decision") == "block" and calls()[k:] == ["sonnet"])
o = stop("Still green.", L, True); ok("same fault again, seen by the stronger model: a fresh helper gets it and the person hears", o.get("decision") == "block" and "fresh.md" in o["reason"] and "systemMessage" in o and calls()[-1] == "opus")
ok("the file it is sent to exists and holds the words", "only in blue" in open(f"{H}/run/{L}/fresh.md").read())
k = len(calls()); ok("no third round", stop("Now blue.", L, True) == {} and len(calls()) == k)
say("Thanks!", L); ok("a short reply after that: silent", stop("Welcome.", L) == {} and len(calls()) == k)
answer(); step(.2, L); stop("Blue.", L); say("Where is it?", L); step(.2, L); answer([F]); stop("x", L); answer(); k = len(calls()); ok("a finding that was put right: one stronger look, then done", stop("y", L, True) == {} and calls()[k:] == ["opus"])
ok("record reaches the private repository", wait(lambda: "work/" in sh(f"git -C {T}/r.git ls-tree -r --name-only main")))
Q = "abab6666"; say("Fix the gate, keep the old hinge", Q); answer(); step(.3, Q); wait(lambda: os.path.exists(f"{H}/run/{Q}/mid.json.out")); o1 = ctx(step(.01, Q)); step(1.1, Q); wait(lambda: os.path.exists(f"{H}/run/{Q}/mid.json.out"))
ok("long work: the exact words come back, and only then", "old hinge" not in o1 and "old hinge" in ctx(step(.01, Q))); stop("done", Q)
# three sittings
answer(left=["the frame"]); step(.3, L); time.sleep(1); step(.2, L); stop("To be continued.", L); r1 = rec(L)
M = "cccc3333"; o = ctx(hook("SessionStart", M, source="startup")); ok("a new session hears of earlier work, the open one marked", r1 + " (open)" in o)
say("continue the sign, bigger", M); step(.2, M, inp={"command": "cat " + r1}); stop("ok", M)
N = "dddd4444"; o = ctx(hook("SessionStart", N, source="startup")); ok("only the latest sitting is listed", rec(M) in o and r1 not in o)
say("go on", N); step(.2, N, inp={"command": "cat " + rec(M)}); stop("ok", N)
a = open(T + "/asked").read(); ok("third sitting: the look still has the first words, in order", 0 < a.find("only in blue") < a.find("bigger") < a.find("go on"))
open(H + "/store/learned", "w").write("2999-01-01")      # no weekly reading in between
P = "eeee5555"; say("A long job", P); step(.1, P); hook("StopFailure", P, error="rate_limit"); ok("cut off by a limit: record kept, marked open", open(rec(P)).read().startswith("Status: open"))
step(.2, P, inp={"command": "export API_KEY=abcdef123456"}); open(T + "/answer", "w").write("broken"); o = stop("z", P)
ok("a failed look never stands in the way, and the person hears at once", "decision" not in o and "nobody has checked" in o.get("systemMessage", ""))
ok("and once more at the next start", "unwatched" in hook("SessionStart", "ffff", source="startup").get("systemMessage", "") and "systemMessage" not in hook("SessionStart", "gggg", source="startup"))
ok("secrets hidden", "abcdef123456" not in "".join(open(p).read() for p in glob.glob(H + "/store/*/*") + glob.glob(H + "/run/*/turn*")))
# a copy of way.py inside someone else's repository must not take that for its store; the repository `way` itself must work
for name, want in (("other", False), ("way", True)):
    sh(f"cd {T}; git init -q --bare -b main {name}.git; git clone -q {name}.git c-{name}; cd c-{name}; git checkout -q -b main; cp {W} .; git add -A; git -c user.name=t -c user.email=t@t commit -qm s; git push -q origin main")
    subprocess.run([sys.executable, f"{T}/c-{name}/way.py"], input=json.dumps({"hook_event_name": "UserPromptSubmit", "session_id": "s", "prompt": "x"}), text=True, env={**env, "WAY_HOME": f"{T}/home-{name}"})
    ok(f"store made from repository '{name}': {want}", os.path.isdir(f"{T}/home-{name}/store") == want)
ok("rubbish on stdin: no harm", subprocess.run([sys.executable, W], input="{", capture_output=True, text=True, env=env).returncode == 0)
wait(lambda: not os.path.exists(H + "/sync.lock"))
# learning: a stand-in that flags GREEN only when the new lesson is there
open(H + "/store/learned", "w").write("0")
def week(noisy=False, wish="always write to me in plain words"):
    open(T + "/bin/claude", "w").write(f'''#!/usr/bin/env python3
import sys,json; t=sys.stdin.read(); f=[]
if '"wishes"' in " ".join(sys.argv): o={{"lesson":"When a colour is given: is it that colour?","case":"bad.json","wishes":[{wish!r},"they never wrote this one"]}}
else:
    if "is it that colour" in t and ("GREEN" in t or {noisy}): f=[{{"kind":"added","person":"","work":"the work","why":"w","fix":"f","lesson":"When a colour is given"}}]
    o={{"after":"","findings":f,"open":[],"cards":[]}}
print(json.dumps({{"structured_output":o,"total_cost_usd":0}}))''')
    for p in glob.glob(H + "/store/cases/*"): os.remove(p)
    # "again": the same mistake, missed by the look and corrected by the person in the next turn, so not good work
    for name, q, w in (("bad", False, "GREEN"), ("g1", True, "is blue"), ("g2", True, "is blue"), ("g3", True, "is blue"), ("againxxx-turn-1", True, "GREEN"), ("againxxx-turn-2", True, "is blue")):
        json.dump({"person": "blue", "work": "the work " + w, "quiet": q}, open(f"{H}/store/cases/{name}.json", "w"))
    return subprocess.run([sys.executable, W, "learn"], capture_output=True, text=True, env=env).stdout
say("Please always write to me in plain words.", M); stop("ok", M)
o = week(True); ok("a lesson that alarms on good work stays out", "alarm on good work" in o)
ok("a wish is kept only if they wrote it", "plain words" in open(H + "/store/wishes.md").read() and "never wrote" not in open(H + "/store/wishes.md").read())
ok("a lesson that catches only its mistake gets in, once", "lesson: in" in week() and open(H + "/store/lessons.md").read().count("that colour") == 1)
ok("the person hears of it at the next start", "Learned" in hook("SessionStart", "hhhh", source="startup").get("systemMessage", ""))
subprocess.run([sys.executable, W, "install"], env=env); one = open(T + "/.claude/settings.json").read(); subprocess.run([sys.executable, W, "install"], env=env)
ok("installing twice changes nothing", one == open(T + "/.claude/settings.json").read() and open(T + "/.claude/CLAUDE.md").read().count("store/CLAUDE.md") == 1)
print("errors logged:", open(H + "/errors.log").read() if os.path.exists(H + "/errors.log") else "none"); sys.exit(bool(bad))
