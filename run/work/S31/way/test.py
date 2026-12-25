# Mechanics only, with a stand-in for the model. No quota used.
import json, os, subprocess, tempfile, time, glob, sys
T=tempfile.mkdtemp(); H=T+"/h"; os.makedirs(T+"/bin"); W=os.path.join(os.path.dirname(os.path.abspath(__file__)),"way.py")
sh=lambda c: subprocess.run(c,shell=True,check=True,capture_output=True,text=True)
sh(f"cd {T}&&git init -q --bare -b main r.git&&git clone -q r.git seed 2>/dev/null; cd {T}/seed&&git checkout -q -b main; cp {W} . && echo '- old lesson' > lessons.md&&mkdir cards&&printf 'When: sums matter\\nWork them out again.' > cards/sums.md&&git add -A&&git -c user.name=t -c user.email=t@t commit -qm s&&git push -q origin main; mkdir {H}; git clone -q {T}/r.git {H}/store")
open(T+"/bin/claude","w").write(f"#!/bin/sh\ncat > {T}/asked\necho x >> {T}/n\ncat {T}/answer\n"); os.chmod(T+"/bin/claude",0o755)
def answer(f,cards=[],open_=[]): open(T+"/answer","w").write(json.dumps({"structured_output":{"after":"a","findings":f,"open":open_,"cards":cards},"total_cost_usd":.04}))
env={**os.environ,"WAY_HOME":H,"PATH":T+"/bin:"+os.environ["PATH"],"HOME":T,"GIT_AUTHOR_NAME":"t","GIT_AUTHOR_EMAIL":"t@t","GIT_COMMITTER_NAME":"t","GIT_COMMITTER_EMAIL":"t@t"}
tr=T+"/t.jsonl"; open(tr,"w").close(); n=0
def hook(kind,sid="abcd1234",**k):
    r=subprocess.run([sys.executable,W],input=json.dumps({"hook_event_name":kind,"session_id":sid,"transcript_path":tr,**k}),capture_output=True,text=True,env=env); assert not r.stderr,r.stderr; return r.stdout.strip()
def step(out=1000,err=False,tool="Bash",inp=None,got="fine"):
    global n; n+=1
    with open(tr,"a") as f:
        f.write(json.dumps({"type":"assistant","message":{"id":f"m{n}","model":"claude-opus-x","usage":{"input_tokens":0,"output_tokens":out},"content":[{"type":"tool_use","id":f"t{n}","name":tool,"input":inp or {"command":f"do {n}"}}]}})+"\n")
        f.write(json.dumps({"type":"user","message":{"content":[{"type":"tool_result","tool_use_id":f"t{n}","is_error":err,"content":got}]}})+"\n")
calls=lambda: len(open(T+"/n").readlines()) if os.path.exists(T+"/n") else 0
def ok(name,c): print("ok  " if c else "FAIL",name); 
bad={"kind":"lost","person":"only in blue","work":"","why":"w","fix":"f"}; fake={**bad,"person":"never said this"}
answer([])
hook("UserPromptSubmit",prompt="What is 7 times 8?"); o=hook("Stop",last_assistant_message="56")
ok("plain question: no model call, no text, no record",calls()==0 and o=="" and not glob.glob(H+"/store/work/*"))
hook("UserPromptSubmit",sid="long1111",prompt="Make the sign, only in blue."); hook("UserPromptSubmit",sid="long1111",prompt="<task-notification> make it red")
step(); step(20000); ok("below the interval: silent",hook("PostToolBatch",sid="long1111",tool_calls=[])=="" and calls()==0)
answer([bad,fake],["sums.md"]); step(40000); o=hook("PostToolBatch",sid="long1111",tool_calls=[]); time.sleep(2)
ok("past it: look starts in the background",o=="" and calls()==1)
a=open(T+"/asked").read(); ok("look gets the words, not the machine message",("only in blue" in a) and "make it red" not in a)
step(); o=hook("PostToolBatch",sid="long1111",tool_calls=[]); ok("next step gets the finding, invented quote dropped, card added","only in blue" in o and "never said" not in o and "Work them out again" in o)
for i in range(3): step(err=True,got="no such file"); o=hook("PostToolBatch",sid="long1111",tool_calls=[])
ok("three failures in a row name the fresh helper","fresh" in o)
o=hook("SessionStart",sid="long1111",source="compact"); ok("after shortening: exact words back","only in blue" in o)
answer([bad],open_=["the frame"]); step(40000); o=hook("Stop",sid="long1111",last_assistant_message="Done, it is green."); ok("end of long work: blocked once with the finding",json.loads(o)["decision"]=="block")
o=hook("Stop",sid="long1111",stop_hook_active=True,last_assistant_message="Now blue."); ok("not a second time",o=="")
w=glob.glob(H+"/store/work/*"); ok("record written and pushed",len(w)==1 and "only in blue" in open(w[0]).read() and "work/" in sh(f"git -C {T}/r.git ls-tree -r --name-only main").stdout)
o=hook("SessionStart",sid="next2222",source="startup"); ok("a new session hears of open work","Unfinished" in o)
hook("UserPromptSubmit",sid="next2222",prompt="continue the sign"); hook("PostToolBatch",sid="next2222",tool_calls=[{"tool_input":{"command":"cat "+w[0]}}])
hook("Stop",sid="next2222",last_assistant_message="x"); c=json.load(open(H+"/run/next2222/turn-1.json")); ok("continuing carries the first ask along","only in blue" in c["person"])
open(T+"/answer","w").write("broken"); step(60000); o=hook("Stop",sid="next2222",last_assistant_message="y"); ok("a failed look never stands in the way",o=="")
ok("but the next session says so","unwatched" in hook("SessionStart",sid="third333",source="startup"))
step(5,inp={"command":"export API_KEY=abcdef123456"}); hook("Stop",sid="next2222",stop_hook_active=True,last_assistant_message="z"); ok("secrets hidden in records","abcdef123456" not in open(H+"/run/next2222/turn-1.json").read())
ok("no errors logged",not os.path.exists(H+"/errors.log")); print(open(H+"/errors.log").read() if os.path.exists(H+"/errors.log") else "")
# The gate for lessons: a stand-in that flags the faulty case only when the new lesson is present
def gate(noisy):
    open(T+"/bin/claude","w").write(f'''#!/usr/bin/env python3
import sys,json
t=sys.stdin.read(); f=[]
if '"lesson"' in " ".join(sys.argv): o={{"lesson":"When a colour is given: is it that colour?","case":"bad.json"}}
else:
    if "is it that colour" in t and ("GREEN" in t or {noisy}): f=[{{"kind":"added","person":"","work":"the work","why":"w","fix":"f"}}]
    o={{"after":"","findings":f,"open":[],"cards":[]}}
print(json.dumps({{"structured_output":o,"total_cost_usd":0}}))''')
    for p in glob.glob(H+"/store/cases/*"): os.remove(p)
    os.makedirs(H+"/store/cases",exist_ok=True)
    for name,q in (("bad",False),("g1",True),("g2",True)): json.dump({"person":"blue","work":"the work "+("GREEN" if not q else "is blue"),"quiet":q},open(f"{H}/store/cases/{name}.json","w"))
    return subprocess.run([sys.executable,W,"learn"],capture_output=True,text=True,env=env).stdout
ok("lesson that alarms on good work is refused","raises alarms" in gate(True)); ok("lesson that catches only its mistake gets in","added" in gate(False) and "that colour" in open(H+"/store/lessons.md").read())
