import json,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/tmp/s41/test')
from new_look import ask
src=open('/home/user/ai-research/run/packets/round-2/step4/answers/G4/test-A/hit.py').read()
exec(src[src.index('SYS='):src.index('R={')])
m=sys.argv[1]; R=json.load(open(f'/tmp/s41/test/n_{m}.json'))
cs=[c for c in json.load(open('/tmp/s41/data/cases.json')) if R.get(c['id'],{}).get('type','none')!='none']
def run(c):
    p=[(f['kind'],f['work'][:200]+' :: '+f['why']+' :: fix: '+f['fix']) for f in R[c['id']]['out']['findings']]
    if not p: return p,{},0
    r,k,e=ask(SYS,f"END OF THE REPLY\n{c['reply'][-1200:]}\n\nTHE OBJECTION\n{c['next'][:1200]}\n\nPOINTS\n"+"\n".join(f"{i}. {t}" for i,(a,t) in enumerate(p)),SCH,'sonnet','low')
    return p,{x['n']:x['v'] for x in (r or {'points':[]})['points']},k
with ThreadPoolExecutor(12) as ex: out=list(ex.map(run,cs))
print(m,'cost',round(sum(o[2] for o in out),2),'same',sum('same' in o[1].values() for o in out),'near',sum(bool({'same','near'}&set(o[1].values())) for o in out),'of',len(cs))
print('same by kind',[o[0][i][0] for o in out for i,v in o[1].items() if v=='same' and i<len(o[0])])
json.dump({c['id']:[(k,o[1].get(i)) for i,(k,t) in enumerate(o[0])] for c,o in zip(cs,out)},open(f'/tmp/s41/test/hits_{m}.json','w'))
