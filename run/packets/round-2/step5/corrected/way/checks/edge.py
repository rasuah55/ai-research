"""python3 edge.py /full/path/to/way.py CASE   One awkward case with a stand-in model, in a temporary folder.
The gatekeeper's, adapted twice as the limits and parts changed. The small readings of messages are answered apart; they aren't looks.
CASE: heading, control, two, one, pause, stale, conflict, perm"""
import glob,json,os,re,subprocess,sys,tempfile,time
W=sys.argv[1]; only=sys.argv[2]; HERE=os.path.dirname(W)
T=tempfile.mkdtemp(); H=T+"/h"; os.makedirs(T+"/bin")
sh=lambda c: subprocess.run(c,shell=True,check=True,capture_output=True,text=True).stdout
sh(f"""cd {T}; git init -q --bare -b main r.git; git clone -q r.git seed; cd seed; git checkout -q -b main; cp {W} {HERE}/CLAUDE.md .; cp -r {HERE}/.claude .; : > wishes.md; git add -A; git -c user.name=t -c user.email=t@t commit -qm s; git push -q origin main; mkdir {H}; git clone -q {T}/r.git {H}/store""")
env={**os.environ,"WAY_HOME":H,"PATH":T+"/bin:"+os.environ["PATH"],"HOME":T,**{f"GIT_{w}_{k}":"t@t" for w in("AUTHOR","COMMITTER") for k in("NAME","EMAIL")}}
env.pop("WAY_OFF",None)
def standin(delay=0,find=()):
    open(T+"/bin/claude","w").write(f"""#!/usr/bin/env python3
import sys,json,time; t=sys.stdin.read(); a=' '.join(sys.argv)
if '"wishes"' in a: print(json.dumps({{"structured_output":{{"wishes":["From now on always give me prices with VAT."] if "VAT" in t else []}}}})); sys.exit()
if '"objects"' in a: print(json.dumps({{"structured_output":{{"objects":False,"again":False,"about":""}}}})); sys.exit()
time.sleep({delay}); open('{T}/calls','a').write('x\\n'); open('{T}/asked','w').write(t)
o={{"after":"a","findings":{list(find)!r},"open":[]}}
print(json.dumps({{"structured_output":o,"total_cost_usd":.02}}))"""); os.chmod(T+"/bin/claude",0o755)
calls=lambda: open(T+"/calls").read().count("x") if os.path.exists(T+"/calls") else 0
def hook(k,sid,**x):
    r=subprocess.run([sys.executable,W],input=json.dumps({"hook_event_name":k,"session_id":sid,"transcript_path":f"{T}/{sid}.jsonl",**x}),capture_output=True,text=True,env=env)
    if r.stderr: print("STDERR",r.stderr)
    return json.loads(r.stdout) if r.stdout.strip() else {}
n=0
def turn(sid,usage,content=(),res=None):
    global n; n+=1
    with open(f"{T}/{sid}.jsonl","a") as f:
        f.write(json.dumps({"type":"assistant","message":{"id":f"m{n}","model":"claude-opus-5-6","usage":usage,"content":list(content)}})+"\n")
def tool(sid,d,cmd="x",calls_=None):
    turn(sid,{"output_tokens":int(d/20e-6)},[{"type":"tool_use","id":f"t{n}","name":"Bash","input":{"command":cmd}}]); return hook("PostToolBatch",sid,tool_calls=calls_ or [{"tool_input":{"command":cmd}}])
say=lambda t,s: hook("UserPromptSubmit",s,prompt=t); stop=lambda t,s: hook("Stop",s,last_assistant_message=t,stop_hook_active=False)
rec=lambda s:(glob.glob(f"{H}/store/work/*-{s[:4]}.md") or [""])[0]
def wait(f):
    for _ in range(100):
        if f(): return True
        time.sleep(.1)
standin(); os.makedirs(H+"/store/work",exist_ok=True)
if only in("heading","control"):
    s="aaaa1"; say(("Rework this plan.\n## Budget\nNever above 500.\n## Style\nOnly in blue." if only=="heading" else "Rework this plan.\nBudget\nNever above 500.\nStyle\nOnly in blue."),s); tool(s,.6); tool(s,.2); stop("ok",s)
    say("Also no plastic.",s); stop("ok",s)
    m="bbbb2"; say("go on",m); tool(m,.01,"cat "+rec(s)); tool(m,.6); stop("ok",m); a=open(T+"/asked").read()
    print(only,": second sitting's look sees 500:", "Never above 500" in a,"| blue:", "Only in blue" in a,"| no plastic:", "no plastic" in a)
if only in("two","one"):
    for s in("aaaa1","bbbb2"): say(f"wish of {s}",s); tool(s,.6); stop("ok",s)
    m="cccc3"; say("go on with the first",m); tool(m,.6,"two",[{"tool_input":{"file_path":rec("aaaa1")}},{"tool_input":{"file_path":rec("bbbb2") if only=="two" else "/x"}}]); tool(m,.6); stop("ok",m)
    print(only,"record(s) opened in one step: earlier words in the look:", "wish of aaaa1" in open(T+"/asked").read())
if only=="pause":
    for ctx in (25000,40000,100000):
        s=f"p{ctx}"; c=calls(); say("What is a good soup?",s); turn(s,{"input_tokens":3,"cache_creation_input_tokens":ctx,"output_tokens":400}); stop("Leek.",s)
        say("And a dessert?",s); turn(s,{"input_tokens":3,"cache_creation_input_tokens":ctx+500,"output_tokens":300}); stop("Pears.",s)
        print(f"PAUSE: plain second question after the cache expired, {ctx} tokens of context: looks =",calls()-c)
if only=="stale":
    standin(delay=3,find=[{"kind":"missing","person":"poster","work":"","why":"OLD FAULT","fix":"f"}]); s="aaaa1"; say("a poster, green",s); tool(s,2.1); r=stop("Done",s); print("STALE stop:",r.get("decision")); standin(); 
    hook("Stop",s,last_assistant_message="Fixed",stop_hook_active=True); time.sleep(1); say("Now something else: what time is it in Lima",s); print("STALE: old finding delivered in the next task:", "OLD FAULT" in json.dumps(tool(s,.01)))
if only=="conflict":
    other=T+"/o"; sh(f"git clone -q {T}/r.git {other}; cd {other}; echo '- \"A\"' > wishes.md; git add -A; git -c user.name=t -c user.email=t@t commit -qm o; git push -q origin main")
    open(H+"/store/wishes.md","w").write('- "B"\n')
    for i in(1,2): print("CONFLICT start",i,hook("SessionStart",f"z{i}",source="startup").get("systemMessage"))
    say("a job",  "qqqq1"); tool("qqqq1",.6); stop("ok","qqqq1"); time.sleep(14); print("CONFLICT: later record reached the repository:", "work/" in sh(f"git -C {T}/r.git ls-tree -r --name-only main"), "| kept locally:", bool(rec("qqqq1")))
if only=="perm":
    subprocess.run([sys.executable,W,"install"],env=env,capture_output=True); print("PERM computer:",json.load(open(T+"/.claude/settings.json"))["permissions"]["ask"]); print("PERM cloud:",json.load(open(HERE+"/.claude/settings.json"))["permissions"]["ask"])
