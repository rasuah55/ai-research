import json,sys,re,subprocess,tempfile,os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/tmp/s41/test')
LOOK=open('/tmp/s41/test/look.txt').read()
S={"type":"string"}
def obj(**p): return {"type":"object","properties":p,"required":list(p),"additionalProperties":False}
def arr(x): return {"type":"array","items":x}
KINDS=["contradicted","missing","added","untested"]
FOUND=obj(after=S,findings=arr(obj(kind={"enum":KINDS},person=S,work=S,why=S,fix=S)),open=arr(S))
def ask(system,text,schema,model,effort='medium'):
    d=tempfile.mkdtemp(dir='/tmp/s41/test')
    try:
        p=subprocess.run(['claude','-p','--safe-mode','--tools','','--no-session-persistence','--model',model,'--effort',effort,'--system-prompt',system,'--json-schema',json.dumps(schema),'--output-format','json'],input=text,cwd=d,capture_output=True,encoding='utf-8',timeout=400)
        j=json.loads(p.stdout)
    except Exception as e: return None,0,str(e)[:200]
    finally: os.rmdir(d)
    return j.get('structured_output'),j.get('total_cost_usd',0),''
src=open('/home/user/ai-research/run/packets/round-2/step4/answers/G4/test-A/run.py').read()
exec(src[src.index('def cut('):src.index('ARMS=')])
if __name__=='__main__':
    model=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 48
    cs=json.load(open('/tmp/s41/data/cases.json'))
    if n<48: cs=[c for c in cs if c['type']=='none'][:n//2]+[c for c in cs if c['type']!='none'][:n//2]
    with ThreadPoolExecutor(12) as ex: R=list(ex.map(lambda o:ask(LOOK,show(o),FOUND,model),cs))
    json.dump({o['id']:dict(type=o['type'],out=r[0],cost=r[1]) for o,r in zip(cs,R)},open(f'/tmp/s41/test/n_{model}.json','w'))
    print(model,'cost',round(sum(r[1] for r in R),2),'failed',sum(not r[0] for r in R),[r[2] for r in R if not r[0]][:2])
    for g in('none','world','words'):
        ks=[{f['kind'] for f in r[0]['findings']} for o,r in zip(cs,R) if r[0] and o['type']==g]
        print(g,len(ks),'any',sum(map(bool,ks)),'back',sum(bool(k-{'untested'}) for k in ks),{k:sum(k in x for x in ks) for k in KINDS})
