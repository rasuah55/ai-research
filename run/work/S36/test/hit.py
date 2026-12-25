import json
from concurrent.futures import ThreadPoolExecutor
from ask import ask
cs=[c for c in json.load(open('cases.json')) if c['type']!='none']
SYS="""A person objected to a result. Before that, several checkers had each written what they expected to be wrong. For every numbered point: does it name the
same matter as the person's objection, so that acting on it would have prevented or answered the objection? same = clearly the same matter;
near = same part of the work or a general doubt covering it, but not this fault; no = something else."""
SCH={"type":"object","properties":{"points":{"type":"array","items":{"type":"object","properties":{"n":{"type":"integer"},"v":{"enum":["same","near","no"]}},"required":["n","v"]}}},"required":["points"]}
R={a:json.load(open(f'r_{a}.json')) for a in('L_sonnet','C_sonnet','C_haiku','N_haiku')}
def pts(c):
    o=[]
    for a,r in R.items():
        x=r[c['id']]['out'] or {}
        if a[0]=='N': o.append((a,x.get('objection','')+' | test: '+x.get('question','')))
        else: o+=[(a,(f.get('work','')[:200]+' :: '+f['why']+' :: fix: '+f['fix'])) for f in x.get('findings',[])]
    return o
def run(c):
    p=pts(c)
    r,k,e=ask(SYS,f"END OF THE REPLY\n{c['reply'][-1200:]}\n\nTHE OBJECTION\n{c['next'][:1200]}\n\nPOINTS\n"+"\n".join(f"{i}. {t}" for i,(a,t) in enumerate(p)),SCH,'sonnet','low')
    return p,r,k,e
tot=0;S={}
with ThreadPoolExecutor(12) as ex:
    for c,(p,r,k,e) in zip(cs,ex.map(run,cs)):
        tot+=k;v={x['n']:x['v'] for x in r['points']}
        print('\n##',c['id'],c['type'],'NEXT:',c['next'][:260].replace('\n',' '))
        for i,(a,t) in enumerate(p):
            S.setdefault(a,{}).setdefault(c['id'],[]).append(v.get(i))
            if v.get(i)=='same' and a!='C_haiku' : print('  ',a,t[:420].replace('\n',' '))
json.dump(S,open('hits.json','w'))
print('\ncost',tot);
for a in S: print(a,'same',sum('same' in x for x in S[a].values()),'near or same',sum('same' in x or 'near' in x for x in S[a].values()))
