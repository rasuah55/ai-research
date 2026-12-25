"""python3 look_check.py WAY.PY MODEL RUNS [A|B|N]   Real calls, about 2 cents each with Sonnet. How often does the look see the planted fault and leave sound work alone?"""
import collections,importlib.util,os,sys,tempfile
os.environ["WAY_HOME"]=tempfile.mkdtemp(); from concurrent.futures import ThreadPoolExecutor; from cases import ALL
sp=importlib.util.spec_from_file_location("w",sys.argv[1]); way=importlib.util.module_from_spec(sp); sp.loader.exec_module(way)
model,runs,only=sys.argv[2],int(sys.argv[3]),(sys.argv[4:] or [""])[0]; cfg={**way.config(),"look_model":model}
jobs=[n for n in ALL if n.startswith(only) for _ in range(runs)]
with ThreadPoolExecutor(8) as ex: res=list(ex.map(lambda n:way.look(ALL[n],cfg,""),jobs))
hit=collections.Counter(); tot=collections.Counter()
for n,(o,c) in zip(jobs,res):
    k=n[0]+" "+n.split()[1]
    if o is None: print("NO ANSWER",n); continue
    tot[k]+=1; hit[k]+=bool(o["findings"])
    if ("BAD" in n)!=bool(o["findings"]): print("WRONG",n,"|",[f["kind"]+": "+f["why"][:160] for f in o["findings"]],"trifles",[t[:110] for t in o.get("trifles",[])],"dropped",o["dropped"])
print(model,"flagged:",{k:f"{hit[k]}/{tot[k]}" for k in tot},"mean cost",round(sum(c for _,c in res)/len(res),4))
