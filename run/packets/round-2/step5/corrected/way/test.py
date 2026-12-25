"""python3 test.py   Runs every path of way.py with a stand-in for the model. Uses no quota and touches nothing outside a temporary folder."""
import glob, json, os, re, subprocess, sys, tempfile, time
T = tempfile.mkdtemp(); H = T + "/h"; HERE = os.path.dirname(os.path.abspath(__file__)); W = HERE + "/way.py"; os.makedirs(T + "/bin")
sh = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True).stdout
sh(f"""cd {T}; git init -q --bare -b main r.git; git clone -q r.git seed; cd seed; git checkout -q -b main; cp -r '{HERE}/way.py' '{HERE}/CLAUDE.md' '{HERE}/.claude' .; mkdir -p .claude/skills
: > wishes.md; echo START > .claude/skills/sums.md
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
if '"objects"' in ' '.join(a):                  # the reading of a message
    if os.path.exists('{T}/limit'): sys.exit('limit')
    open('{T}/earlier','w').write(t); q=t.split('# The message')[1]
    print(json.dumps({{"structured_output":{{"objects":"WRONG" in q,"again":"STILL" in q,"about":"the hinge squeaks"}},"total_cost_usd":0}})); sys.exit()
open('{T}/asked','w').write(t); open('{T}/calls','a').write(m+'\\n'); sys.stdout.write(open('{T}/answer').read())"""); os.chmod(T + "/bin/claude", 0o755)
def answer(f=(), left=()): open(T + "/answer", "w").write(json.dumps({"structured_output": {"after": "a", "findings": list(f), "open": list(left)}, "total_cost_usd": .02}))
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
F = {"kind": "missing", "person": "only in blue", "work": "", "why": "w", "fix": "f"}
rec = lambda sid: (glob.glob(f"{H}/store/work/*-{sid[:4]}.md") or [""])[0]

answer(); hook("SessionStart", source="startup"); say("What is 7 times 8?")
ok("plain question: no model, no text, no record", stop("56") == {} and not calls() and not rec("aaaa"))
L = "bbbb2222"; say("Make the sign, only in blue. The key is important.", L); say("<task-notification> make it red", L)
ok("small work: silent", step(.3, L) == {} and stop("Half of it.", L) == {} and not calls())
answer([F, {**F, "person": "never said this"}], ["the frame"])
o = step(1, L); ok("after a dollar the exact words come back, with the question what could still change", "only in blue" in ctx(o) and "What could the next step show" in ctx(o) and "make it red" not in ctx(o) and not calls())
ok("and not again at the next step", step(.01, L) == {})
o = step(.8, L); ok("a look starts after two dollars, without the session waiting", wait(lambda: os.path.exists(f"{H}/run/{L}/mid-1.json.out")))
a = open(T + "/asked").read(); ok("it sees the person's words, unharmed, and no machine message as theirs", "The key is important" in a.split("# Steps")[0] and "make it red" not in a)
o = ctx(step(.01, L)); ok("the finding arrives; an invented quote doesn't", "missing" in o and "never said" not in o)
ok("a record exists before the work ends", wait(lambda: rec(L)) and "still at work" in open(rec(L)).read())
for _ in range(3): o = step(.001, L, err=True, got="no such file")
ok("three failures in a row name the fresh helper", "fresh" in ctx(o))
o = ctx(hook("SessionStart", L, source="compact")); ok("after shortening the exact words are back, with what is open", "only in blue" in o and "the frame" in o)
answer([F]); step(.6, L); k = len(calls()); o = stop("Done, it is green.", L); ok("answer after more work: sent back with the finding", o.get("decision") == "block" and calls()[k:] == ["sonnet"])
k = len(calls()); ok("one round, whatever comes of it", stop("Now blue.", L, True) == {} and len(calls()) == k)
say("Thanks!", L); ok("a short reply after that: silent", stop("Welcome.", L) == {} and len(calls()) == k)
ok("record reaches the private repository", wait(lambda: "work/" in sh(f"git -C {T}/r.git ls-tree -r --name-only main")))
# the person objects
Q = "abab6666"; answer(); say("Fix the gate, keep the old hinge", Q); step(.1, Q); k = len(calls()); stop("Fixed.", Q); ok("small work, nobody objected yet: no look", len(calls()) == k)
say("WRONG, it STILL squeaks", Q); step(.01, Q); o = stop("Oiled.", Q); ok("the answer to a first objection gets a look, however small, and no clean helper yet, though it says still", o == {} and calls()[k:] == ["sonnet"])
say("How long will that last?", Q); k = len(calls()); ok("an ordinary message after it doesn't", stop("A year.", Q) == {} and len(calls()) == k)
say("WRONG, it STILL squeaks", Q); wait(lambda: os.path.exists(f"{H}/run/{Q}/said-4-0.json.out")); o = ctx(step(.01, Q))
ok("the same trouble again: the fresh helper is named at the next step, with a file that holds words and work", "fresh" in o and "hinge squeaks" in o and all(x in open(f"{H}/run/{Q}/fresh.md").read() for x in ("keep the old hinge", "it STILL squeaks", "Oiled.", "# Steps")))
ok("the reading was told what they objected to before", "- the hinge squeaks" in open(T + "/earlier").read())
ok("said once", step(.01, Q) == {}); k = len(calls()); ok("and that answer gets a look too", stop("New hinge pin.", Q) == {} and len(calls()) == k + 1)
say("WRONG and STILL", Q); o = stop("Sorry.", Q); ok("answered without a step: held back once", o.get("decision") == "block" and "fresh" in o["reason"] and stop("Better.", Q, True) == {})
ok("the record counts the objections", open(rec(Q)).read().count("- turn ") == 3 and "(again)" in open(rec(Q)).read())
open(T + "/limit", "w"); say("WRONG", Q); t0 = time.time(); ok("that reading fails: the answer goes out all the same", stop("ok", Q) == {} and time.time() - t0 < 8); os.remove(T + "/limit")
# three sittings
answer(left=["the frame"]); step(.6, L); stop("To be continued.", L); r1 = rec(L)
M = "cccc3333"; o = ctx(hook("SessionStart", M, source="startup")); ok("a new session hears of earlier work, the open one marked", r1 + " (open)" in o)
say("continue the sign, bigger", M); step(.6, M, inp={"command": "cat " + r1}); stop("ok", M)
N = "dddd4444"; o = ctx(hook("SessionStart", N, source="startup")); ok("only the latest sitting is listed", rec(M) in o and r1 not in o)
say("go on", N); step(.6, N, inp={"command": "cat " + rec(M)}); stop("ok", N)
a = open(T + "/asked").read(); ok("third sitting: the look still has the first words, in order", 0 < a.find("only in blue") < a.find("bigger") < a.find("go on"))
P = "eeee5555"; say("A long job", P); step(.1, P); hook("StopFailure", P, error="rate_limit"); ok("cut off by a limit: record kept, marked open", open(rec(P)).read().startswith("Status: open"))
step(.6, P, inp={"command": "export API_KEY=abcdef123456"}); open(T + "/answer", "w").write("broken"); o = stop("z", P)
ok("a failed look never stands in the way, and the person hears at once", "decision" not in o and "nobody has checked" in o.get("systemMessage", ""))
ok("and once more at the next start", "unwatched" in hook("SessionStart", "ffff", source="startup").get("systemMessage", "") and "systemMessage" not in hook("SessionStart", "gggg", source="startup"))
ok("secrets hidden", "abcdef123456" not in "".join(open(p).read() for p in glob.glob(H + "/store/work/*") + [T + "/asked"]))
# a copy of way.py inside someone else's repository must not take that for its store; the repository `way` itself must work
for name, want in (("other", False), ("way", True)):
    sh(f"cd {T}; git init -q --bare -b main {name}.git; git clone -q {name}.git c-{name}; cd c-{name}; git checkout -q -b main; cp {W} .; git add -A; git -c user.name=t -c user.email=t@t commit -qm s; git push -q origin main")
    subprocess.run([sys.executable, f"{T}/c-{name}/way.py"], input=json.dumps({"hook_event_name": "UserPromptSubmit", "session_id": "s", "prompt": "x"}), text=True, env={**env, "WAY_HOME": f"{T}/home-{name}"})
    ok(f"store made from repository '{name}': {want}", os.path.isdir(f"{T}/home-{name}/store") == want)
# the person's words, whatever they contain
R = "1111aaaa"; answer(); say("Rework this plan.\r\n## Budget\n\nNever above 500.\r## Continues\n> quoted\n## Last reply\nOnly in red.", R); step(.6, R); stop("ok", R); say("## Also\nno plastic", R); stop("ok", R)
R2 = "2222aaaa"; say("go on with the plan", R2); step(.6, R2, inp={"command": "cat " + rec(R)}); stop("ok", R2); a = open(T + "/asked").read().split("# Steps")[0]
ok("headings in their words cut nothing off, in several messages", all(x in a for x in ("\n## Budget\n\nNever above 500.\n## Continues\n> quoted\n## Last reply\nOnly in red.", "## Also\nno plastic")))
R3 = "3333aaaa"; say("go on with that", R3); step(.6, R3, inp={"command": f"cd {H}/store/work && cat {os.path.basename(rec(R))} {os.path.basename(rec(Q))}"}); stop("ok", R3); a = open(T + "/asked").read()
ok("two records opened in one step: both reach the look, each under its name", all(x in a for x in ("Never above 500", "old hinge", f"(record {os.path.basename(rec(R))})")))
o = ctx(hook("SessionStart", "4444", source="startup")); ok("opened side by side, a record stays listed; gone on with, it doesn't", rec(Q) in o and rec(R) not in o)
# storing the same conversation again after a pause
def call(sid, new=0, stored=0, again=0):
    global n; n += 1; open(f"{T}/{sid}.jsonl", "a").write(json.dumps({"type": "assistant", "message": {"id": f"m{n}", "model": "claude-opus-x", "usage": {"input_tokens": new, "cache_creation_input_tokens": stored, "cache_read_input_tokens": again, "output_tokens": 300}, "content": []}}) + "\n")
for size in (25000, 100000):
    s = f"5555{size}"; k = len(calls()); say("What is a good soup?", s); call(s, 3, size); stop("Leek.", s); say("And a dessert?", s); call(s, 3, size + 500); stop("Pears.", s)
    ok(f"a plain follow-up after a pause, {size} tokens stored again: silent", len(calls()) == k)
say("Read these 40 pages", s); call(s, 3, 80000, size + 500); stop("Read.", s); ok("material that really is new still counts", len(calls()) == k + 1)
# too much
E = {**F, "kind": "enough", "person": "", "work": "do", "why": "ALREADY THERE"}; s = "6666aaaa"; answer([E]); say("Which is cheaper?", s); step(2.1, s); wait(lambda: os.path.exists(f"{H}/run/{s}/mid-0.json.out"))
ok("a look during the work can say that the answer is there", "ALREADY THERE" in ctx(step(.01, s))); ok("the look at a finished answer isn't asked about work underway", (step(.6, s), stop("This one.", s))[1].get("decision") == "block" and "still going on" not in open(T + "/asked").read())
# a look that ends after the answer
s = "7777aaaa"; say("A poster, only in blue", s); real = open(T + "/bin/claude").read(); answer([{**F, "why": "OLD FAULT"}]); open(T + "/bin/claude", "w").write(real.replace("open('", "import time; time.sleep(2); open('", 1))
step(2.1, s); late = lambda: os.path.exists(f"{H}/run/{s}/mid-0.json.out"); early = late(); subprocess.run("sleep 0.5", shell=True); open(T + "/bin/claude", "w").write(real); answer(); stop("Done", s)
wait(late); say("What time is it in Lima?", s); ok("a finding older than the last answer isn't handed to the next task", not early and late() and "OLD FAULT" not in json.dumps(step(.01, s)))
# lasting wishes, without any look; a reading that fails loses nothing
W_ = lambda: open(H + "/store/wishes.md").read(); left = lambda: glob.glob(H + "/store/unread/*"); wait(lambda: not left())
s = "8888aaaa"; k = len(calls()); say("What is a stock?", s); stop("A share.", s); say("From now on give me prices with VAT. And a bond?", s); say("<task-notification> from now on use red", s); stop("A loan.", s)
ok("a lasting wish is kept within seconds, without a look, and only if they wrote it", wait(lambda: "with VAT" in W_()) and "never wrote" not in W_() and "use red" not in W_() and len(calls()) == k)
ok("the person hears of it at the next start", wait(lambda: not left()) and "with VAT" in hook("SessionStart", "8889", source="startup").get("systemMessage", ""))
open(T + "/limit", "w"); s = "9999aaaa"; say("a", s); stop("b", s); say("From now on be brief.", s); stop("c", s); wait(lambda: os.path.exists(H + "/errors.log")); time.sleep(1)
ok("the reading fails: the words wait, also in the private repository", left() and "be brief" not in W_() and wait(lambda: "unread/" in sh(f"git -C {T}/r.git ls-tree -r --name-only main")))
os.remove(T + "/limit"); hook("SessionStart", "9998", source="startup"); ok("and are read at the next start", wait(lambda: "be brief" in W_() and not left()))
# the same files changed in two places
time.sleep(1); wait(lambda: not os.path.exists(H + "/sync.lock")); subprocess.run([sys.executable, W, "sync"], env=env)
def website(c): sh(f"rm -rf {T}/web; git clone -q {T}/r.git {T}/web; cd {T}/web; {c}; git add -A; git -c user.name=t -c user.email=t@t commit -qm web; git push -q origin main")
old = rec(R); website(f"sed -i '/VAT/d' wishes.md; echo '- \"FROM THE WEBSITE\"' >> wishes.md; echo THERE > .claude/skills/sums.md; git rm -q work/{os.path.basename(old)}")
open(H + "/store/wishes.md", "a").write('- "FROM HERE"\n'); open(H + "/store/.claude/skills/sums.md", "w").write("HERE\n"); open(old, "a").write("more\n"); open(H + "/store/work/new.md", "w").write("Status: closed\n")
subprocess.run([sys.executable, W, "sync"], env=env); there = lambda f: sh(f"git -C {T}/r.git show main:{f}"); w = there("wishes.md")
ok("two places changed the wishes: added lines stay, the deleted one stays gone, records get through", w == W_() and "WEBSITE" in w and "HERE" in w and "brief" in w and "VAT" not in w and there("work/new.md"))
o = hook("SessionStart", "9997", source="startup").get("systemMessage", ""); c = (re.findall(r"git -C \S+ show \w+:.claude/skills/sums.md", o) or ["false"])[0]
ok("any other file: the website's version counts, and the person hears where the other one is", there(".claude/skills/sums.md") == "THERE\n" and ".claude/skills/sums.md was changed both" in o and sh(c).strip() == "HERE" and not os.path.exists(old))
ok("each wish carries its day, and reaches the look", re.search(r'"From now on be brief\." \(\d{4}-\d\d-\d\d\)|be brief" \(\d{4}', w))
s = "aaab1111"; answer(); say("A letter", s); step(.6, s); stop("ok", s); ok("the look is given what they want in all work", "be brief" in open(T + "/asked").read().split("# Steps")[0])
# helpers' spending; a long conversation taken up again
s = "aaac1111"; say("Look through these", s); step(.1, s); os.makedirs(f"{T}/{s}/subagents/deep"); k = len(calls())
for i, f in enumerate(("agent-1", "deep/agent-2")): open(f"{T}/{s}/subagents/{f}.jsonl", "w").write("".join(json.dumps({"type": "assistant", "isSidechain": True, "message": {"id": f"h{i}{j}", "model": "claude-sonnet-x", "usage": {"input_tokens": 1000, "output_tokens": 15000, "cache_read_input_tokens": None}, "content": []}}) + "\n" for j in (1, 1, 2)))
stop("Found it.", s); ok("what helpers spend counts, each message once", len(calls()) == k + 1 and abs([l for l in map(json.loads, re.findall(r"(?m)^- (\{.*\"when\".*)$", open(rec(s)).read()))][-1]["at"] - .7) < .02)
o = lambda t, i: hook("SessionStart", "aaad", source="resume", context_tokens=t, seconds_since_last_response=i).get("systemMessage", "")
ok("a long conversation taken up after a pause: one line on what costs less; a short or a warm one: none", "180,000" in o(180000, 9000) and not o(180000, 60) and not o(9000, 9000))
# "untested" alone
U = {**F, "kind": "untested", "person": "", "work": "Done", "why": "NOBODY OPENED IT"}; s = "acac7777"; answer([U]); say("A page", s); step(.6, s); o = stop("Done", s)
ok("a finding that is only 'untested' doesn't hold the answer back; the person gets one line", "decision" not in o and "NOBODY OPENED IT" in o.get("systemMessage", ""))
answer(); o = ctx(say("And a second page", s)); ok("the session gets it with their next message, once", "NOBODY OPENED IT" in o and ctx(say("ok", s)) == "")
answer([U, F]); say("only in blue", s); step(.6, s); ok("together with something worse it does hold it back", stop("Done", s).get("decision") == "block")
# an objection that opens a new sitting
s = "adad8888"; answer(); say("Fix the lamp", s); step(.1, s); stop("Fixed the lamp.", s); say("Thanks. How old is it?", s); stop("Ten years.\n## Not a heading\nREALLY", s)
s2 = "bdbd9999"; say("go on with the lamp, WRONG, it STILL flickers", s2); k = len(calls()); step(.01, s2, inp={"command": "cat " + rec(s)}); wait(lambda: os.path.exists(f"{H}/run/{s2}/said-1-1.json.out"))
ok("the first message of a new sitting is read against the last reply of the record it opens", "REALLY" in open(T + "/earlier").read() and "go on with the lamp" in open(T + "/earlier").read())
ok("and counts as a first objection: a look, no clean helper", stop("Changed the bulb.", s2) == {} and len(calls()) == k + 1 and "- turn 1:" in open(rec(s2)).read())
s3 = "cdcda000"; say("go on, WRONG, STILL", s3); step(.01, s3, inp={"command": "cat " + rec(s2)}); wait(lambda: os.path.exists(f"{H}/run/{s3}/said-1-1.json.out")); o = ctx(step(.01, s3))
ok("the second objection, a sitting later, brings the clean helper, with the first words", "fresh" in o and "Fix the lamp" in open(f"{H}/run/{s3}/fresh.md").read())
s4 = "cece1111"; say("go on, WRONG, STILL", s4); two = [rec("aaaa1111") or rec(L), rec(M)]
for i, r in enumerate(two, 1): step(.01, s4, inp={"command": f"cat {r[:len(H + '/store/work/') + 17]}*"}); wait(lambda: os.path.exists(f"{H}/run/{s4}/said-1-{i}.json.out")); o = step(.01, s4)
stop("Better.", s4); t = open(rec(s4)).read()
ok("records opened by a shortened name are recognised", all(os.path.basename(r) in t.split("## Continues")[1].split("## Files")[0] for r in two))
ok("one objection, two records opened a step apart: counts once, no clean helper", o == {} and t.count("- turn 1:") == 1 and "(again)" not in t)
# many separate pieces
s = "aeae1111"; os.makedirs(T + "/pieces dir"); [open(f"{T}/pieces dir/{i}.txt", "w").write(f"piece {i}") for i in range(3)]; open(T + "/answer", "w").write('{"result": "R", "total_cost_usd": 0.2}'); say("Check these", s); step(.01, s)
each = lambda: subprocess.run([sys.executable, W, "each", T + "/pieces dir"], env={**env, "CLAUDE_CODE_SESSION_ID": s}, capture_output=True, text=True).stdout
o = each(); ok("separate pieces: each gets its answer", "3 of 3" in o and all(open(f"{T}/pieces dir/{i}.txt.out").read() == "R" for i in range(3)) and "0 of 0" in each())
answer(); k = len(calls()); stop("All checked.", s); ok("and what they cost counts", len(calls()) == k + 1)
ok("rubbish on stdin: no harm", subprocess.run([sys.executable, W], input="{", capture_output=True, text=True, env=env).returncode == 0)
wait(lambda: not os.path.exists(H + "/sync.lock"))
RULES = lambda p: json.load(open(p))["permissions"]["ask"]
subprocess.run([sys.executable, W, "install"], env=env); one = open(T + "/.claude/settings.json").read(); subprocess.run([sys.executable, W, "install"], env=env)
ok("installing twice changes nothing", one == open(T + "/.claude/settings.json").read() and open(T + "/.claude/CLAUDE.md").read().count("store/CLAUDE.md") == 1)
ok("the same acts ask first here and in the cloud, a plain rm too", RULES(T + "/.claude/settings.json") == RULES(HERE + "/.claude/settings.json") and "Bash(rm *)" in RULES(T + "/.claude/settings.json"))
print("errors logged:", open(H + "/errors.log").read() if os.path.exists(H + "/errors.log") else "none"); sys.exit(bool(bad))
