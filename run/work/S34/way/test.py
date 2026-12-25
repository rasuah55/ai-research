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
import sys,json,os; t=sys.stdin.read(); a=sys.argv; m=a[a.index('--model')+1]
if '"wishes"' in ' '.join(a):                   # the reading for lasting wishes: copies the sentence with "from now on", and one nobody wrote
    if os.path.exists('{T}/limit'): sys.exit('limit')
    print(json.dumps({{"structured_output":{{"wishes":[x for x in t.replace("\\n",".").split(".") if "rom now on" in x]+["they never wrote this one"]}},"total_cost_usd":0}})); sys.exit()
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
o = step(.2, L); ok("first look starts without the session waiting", o == {} and wait(lambda: os.path.exists(f"{H}/run/{L}/mid-0.json.out")))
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
Q = "abab6666"; say("Fix the gate, keep the old hinge", Q); answer(); step(.3, Q); wait(lambda: os.path.exists(f"{H}/run/{Q}/mid-0.json.out")); o1 = ctx(step(.01, Q)); step(1.1, Q); wait(lambda: os.path.exists(f"{H}/run/{Q}/mid-0.json.out"))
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
# the person's words, whatever they contain
R = "1111aaaa"; answer(); say("Rework this plan.\r\n## Budget\n\nNever above 500.\r## Continues\n> quoted\n## Last reply\nOnly in red.", R); step(.2, R); stop("ok", R); say("## Also\nno plastic", R); stop("ok", R)
R2 = "2222aaaa"; say("go on with the plan", R2); step(.2, R2, inp={"command": "cat " + rec(R)}); stop("ok", R2); a = open(T + "/asked").read().split("# Steps")[0]
ok("headings in their words cut nothing off, in several messages", all(x in a for x in ("\n## Budget\n\nNever above 500.\n## Continues\n> quoted\n## Last reply\nOnly in red.", "## Also\nno plastic")))
R3 = "3333aaaa"; say("go on with that", R3); step(.2, R3, inp={"command": f"cd {H}/store/work && cat {os.path.basename(rec(R))} {os.path.basename(rec(Q))}"}); stop("ok", R3); a = open(T + "/asked").read()
ok("two records opened in one step: both reach the look, each under its name", all(x in a for x in ("Never above 500", "old hinge", f"(record {os.path.basename(rec(R))})")))
o = ctx(hook("SessionStart", "4444", source="startup")); ok("opened side by side, a record stays listed; gone on with, it doesn't", rec(Q) in o and rec(R) not in o)
# storing the same conversation again after a pause
def call(sid, new=0, stored=0, again=0):
    global n; n += 1; open(f"{T}/{sid}.jsonl", "a").write(json.dumps({"type": "assistant", "message": {"id": f"m{n}", "model": "claude-opus-x", "usage": {"input_tokens": new, "cache_creation_input_tokens": stored, "cache_read_input_tokens": again, "output_tokens": 300}, "content": []}}) + "\n")
for size in (25000, 100000):
    s = f"5555{size}"; k = len(calls()); say("What is a good soup?", s); call(s, 3, size); stop("Leek.", s); say("And a dessert?", s); call(s, 3, size + 500); stop("Pears.", s)
    ok(f"a plain follow-up after a pause, {size} tokens stored again: silent", len(calls()) == k)
say("Read these 40 pages", s); call(s, 3, 30000, size + 500); stop("Read.", s); ok("material that really is new still counts", len(calls()) == k + 1)
# too much
E = {**F, "kind": "enough", "person": "", "work": "do", "why": "ALREADY THERE"}; s = "6666aaaa"; answer([E]); say("Which is cheaper?", s); step(.3, s); wait(lambda: os.path.exists(f"{H}/run/{s}/mid-0.json.out"))
ok("a look during the work can say that the answer is there", "ALREADY THERE" in ctx(step(.01, s))); ok("once the answer is given, that sends nothing back", (step(.2, s), stop("This one.", s))[1] == {})
# a look that ends after the answer
s = "7777aaaa"; say("A poster, only in blue", s); real = open(T + "/bin/claude").read(); answer([{**F, "why": "OLD FAULT"}]); open(T + "/bin/claude", "w").write(real.replace("open('", "import time; time.sleep(2); open('", 1))
step(.3, s); late = lambda: os.path.exists(f"{H}/run/{s}/mid-0.json.out"); early = late(); subprocess.run("sleep 0.5", shell=True); open(T + "/bin/claude", "w").write(real); answer(); stop("Done", s)
wait(late); say("What time is it in Lima?", s); ok("a finding older than the last answer isn't handed to the next task", not early and late() and "OLD FAULT" not in json.dumps(step(.01, s)))
# lasting wishes, without any look; a reading that fails loses nothing
W_ = lambda: open(H + "/store/wishes.md").read(); left = lambda: glob.glob(H + "/store/unread/*"); wait(lambda: not left())
s = "8888aaaa"; k = len(calls()); say("What is a stock?", s); stop("A share.", s); say("From now on give me prices with VAT. And a bond?", s); say("<task-notification> from now on use red", s); stop("A loan.", s)
ok("a lasting wish is kept within seconds, without a look, and only if they wrote it", wait(lambda: "with VAT" in W_()) and "never wrote" not in W_() and "use red" not in W_() and len(calls()) == k)
ok("the person hears of it at the next start", wait(lambda: not left()) and "with VAT" in hook("SessionStart", "8889", source="startup").get("systemMessage", ""))
open(T + "/limit", "w"); s = "9999aaaa"; say("a", s); stop("b", s); say("From now on be brief.", s); stop("c", s); wait(lambda: "limit" in open(H + "/errors.log").read() or "JSON" in open(H + "/errors.log").read()); time.sleep(1)
ok("the reading fails: the words wait, also in the private repository", left() and "be brief" not in W_() and wait(lambda: "unread/" in sh(f"git -C {T}/r.git ls-tree -r --name-only main")))
os.remove(T + "/limit"); hook("SessionStart", "9998", source="startup"); ok("and are read at the next start", wait(lambda: "be brief" in W_() and not left()))
# the same files changed in two places
time.sleep(1); wait(lambda: not os.path.exists(H + "/sync.lock")); subprocess.run([sys.executable, W, "sync"], env=env)
def website(c): sh(f"rm -rf {T}/web; git clone -q {T}/r.git {T}/web; cd {T}/web; {c}; git add -A; git -c user.name=t -c user.email=t@t commit -qm web; git push -q origin main")
old = rec(R); website(f"sed -i '/VAT/d' wishes.md; echo '- \"FROM THE WEBSITE\"' >> wishes.md; echo THERE > cards/sums.md; git rm -q work/{os.path.basename(old)}")
open(H + "/store/wishes.md", "a").write('- "FROM HERE"\n'); open(H + "/store/cards/sums.md", "w").write("HERE\n"); open(old, "a").write("more\n"); open(H + "/store/work/new.md", "w").write("Status: closed\n")
subprocess.run([sys.executable, W, "sync"], env=env); there = lambda f: sh(f"git -C {T}/r.git show main:{f}"); w = there("wishes.md")
ok("two places changed the wishes: added lines stay, the deleted one stays gone, records get through", w == W_() and "WEBSITE" in w and "HERE" in w and "brief" in w and "VAT" not in w and there("work/new.md"))
o = hook("SessionStart", "9997", source="startup").get("systemMessage", ""); c = (o.split("git -C ")[1:] or [""])[0].split(". ")[0].split(" cards")[0]
ok("any other file: the website's version counts, and the person hears where the other one is", there("cards/sums.md") == "THERE\n" and "cards/sums.md was changed both" in o and sh("git -C " + c).strip() == "HERE" and not os.path.exists(old))
os.remove(H + "/store/work/new.md"); open(H + "/store/lessons.md", "w").write("- old lesson\n")
ok("rubbish on stdin: no harm", subprocess.run([sys.executable, W], input="{", capture_output=True, text=True, env=env).returncode == 0)
wait(lambda: not os.path.exists(H + "/sync.lock"))
# learning: a stand-in that flags GREEN only when the new lesson is there
open(H + "/store/learned", "w").write("0")
def week(noisy=False):
    open(T + "/bin/claude", "w").write(f'''#!/usr/bin/env python3
import sys,json; t=sys.stdin.read(); f=[]
if '"case"' in " ".join(sys.argv): open({T!r}+"/asked","w").write(t); o={{"lesson":"When a colour is given: is it that colour?","case":"bad.json"}}
else:
    if "is it that colour" in t and ("GREEN" in t or {noisy}): f=[{{"kind":"added","person":"","work":"the work","why":"w","fix":"f","lesson":"When a colour is given"}}]
    o={{"after":"","findings":f,"open":[],"cards":[]}}
print(json.dumps({{"structured_output":o,"total_cost_usd":0}}))''')
    for p in glob.glob(H + "/store/cases/*"): os.remove(p)
    # "again": the same mistake, missed by the look and corrected by the person in the next turn, so not good work
    for name, q, w in (("bad", False, "GREEN"), ("g1", True, "is blue"), ("g2", True, "is blue"), ("g3", True, "is blue"), ("againxxx-turn-1", True, "GREEN"), ("againxxx-turn-2", True, "is blue")):
        json.dump({"person": "blue", "work": "the work " + w, "quiet": q}, open(f"{H}/store/cases/{name}.json", "w"))
    return subprocess.run([sys.executable, W, "learn"], capture_output=True, text=True, env=env).stdout
o = week(True); ok("a lesson that alarms on good work stays out", "alarm on good work" in o)
ok("a lesson that catches only its mistake gets in, once", "lesson: in" in week() and open(H + "/store/lessons.md").read().count("that colour") == 1)
ok("the person hears of the lesson too", "learned from" in hook("SessionStart", "hhhh", source="startup").get("systemMessage", ""))
RULES = lambda p: json.load(open(p))["permissions"]["ask"]
# only what was read counts as read
for i in range(20): open(f"{H}/store/work/2020-01-01-0000{i:02d}-job-{i:04d}.md", "w").write(f"Status: closed\n## Their words\n> JOB{i}.\n")
open(H + "/store/learned", "w").write("0"); seen = lambda: {i for i in range(20) if f"JOB{i}." in open(T + "/asked").read()}
good = open(T + "/bin/claude").read(); open(T + "/bin/claude", "w").write("#!/bin/sh\necho limit\n"); subprocess.run([sys.executable, W, "learn"], env=env, capture_output=True); ok("a weekly reading that fails counts nothing as read", open(H + "/store/learned").read() == "0")
open(T + "/bin/claude", "w").write(good.replace('"lesson":"When a colour is given: is it that colour?"', '"lesson":""')); first = (subprocess.run([sys.executable, W, "learn"], env=env, capture_output=True), seen())[1]; day = open(H + "/store/learned").read()[:2]
second = (subprocess.run([sys.executable, W, "learn"], env=env, capture_output=True), seen())[1]; ok("more records than fit: the rest comes next, and only then is the week done", len(first) == 15 and first | second == set(range(20)) and not first & second and day == "0\n")
subprocess.run([sys.executable, W, "install"], env=env); one = open(T + "/.claude/settings.json").read(); subprocess.run([sys.executable, W, "install"], env=env)
ok("installing twice changes nothing", one == open(T + "/.claude/settings.json").read() and open(T + "/.claude/CLAUDE.md").read().count("store/CLAUDE.md") == 1)
ok("the same acts ask first here and in the cloud, a plain rm too", RULES(T + "/.claude/settings.json") == RULES(HERE + "/.claude/settings.json") and "Bash(rm *)" in RULES(T + "/.claude/settings.json"))
print("errors logged:", open(H + "/errors.log").read() if os.path.exists(H + "/errors.log") else "none"); sys.exit(bool(bad))
