# Free signs, countable by code, against the label of the next message (312 clear cases of 360 drawn)
import json,re,math
r=[x for x in json.load(open('labelled.json')) if x['label']!='doubtful']
EDIT=re.compile(r'edit|write|patch',re.I);TEST=re.compile(r'\b(pytest|test|tsc|build|lint|playwright|curl|npm run|vitest|jest|cargo|make)\b')
def f(x):
    t=x['tools'];e=[i for i,y in enumerate(t) if EDIT.search(str(y['t']))]
    run=lambda y:str(y['t']).lower().startswith('bash') and TEST.search(str(y['i']))
    after=bool(e) and any(run(y) for y in t[e[-1]+1:])
    done=bool(re.search(r'\b(done|fixed|works?|working|now|complete|all set|ready)\b',x['reply'][:400],re.I))
    return {'edited':bool(e),'edited, nothing run after':bool(e) and not after,'edited, something run after':after,'says done/fixed/now':done,
     'says done, edited, nothing run after':done and bool(e) and not after,'a step failed':any('error' in str(y['s']).lower() for y in t),
     '>=15 steps':len(t)>=15,'long reply >1500':len(x['reply'])>1500,'reply asks (ends with ?)':x['reply'].strip()[-3:].find('?')>=0,
     'person writes still/again/no/not':bool(re.search(r"\b(still|again|no|not|doesn'?t|isn'?t|wrong|why)\b",x['words'][-1][:400],re.I)),
     'late in session (>20 messages)':x['turn']>20}
F=[(f(x),x['label']=='object') for x in r];n=sum(o for _,o in F)
print(len(F),n,'base',round(n/len(F),3))
for k in F[0][0]:
    a=[o for g,o in F if g[k]];b=[o for g,o in F if not g[k]]
    p1,p2=sum(a)/len(a),sum(b)/len(b);p=n/len(F);z=(p1-p2)/math.sqrt(p*(1-p)*(1/len(a)+1/len(b)))
    print(f"{k:40s} with {sum(a)}/{len(a)} {p1:.0%}  without {sum(b)}/{len(b)} {p2:.0%}  z={z:.1f} caught {sum(a)/n:.0%}")
cs=json.load(open('cases.json'));L=json.load(open('r_L_sonnet.json'));C=json.load(open('r_C_sonnet.json'));N=json.load(open('r_N_haiku.json'));H=json.load(open('hits.json'))
import collections
for g in(0,1):
    c=[x for x in cs if (x['type']=='none')==bool(g)]
    print(['object','none'][g],'kinds',collections.Counter(y['kind'] for x in c for y in L[x['id']]['out']['findings']),
     'both L and C flag',sum(bool(L[x['id']]['out']['findings']) and bool(C[x['id']]['out']['findings']) for x in c),
     '>=2 findings L',sum(len(L[x['id']]['out']['findings'])>=2 for x in c),
     'L nonunproven',sum(any(y['kind']!='unproven' for y in L[x['id']]['out']['findings']) for x in c))
for a in H: print(a,'same by type',{t:sum('same' in H[a].get(x['id'],[]) for x in cs if x['type']==t) for t in('world','words')})
print('any of L,C,N same',sum(any('same' in H[a].get(x['id'],[]) for a in('L_sonnet','C_sonnet','N_haiku')) for x in cs if x['type']!='none'))
print('hit by L findings', sum(v=='same' for x in H['L_sonnet'].values() for v in x), 'of',sum(len(x) for x in H['L_sonnet'].values()))
# chance: difference of flag rates, Fisher
def fisher(a,b,c,d):
    from math import comb
    n=a+b+c+d;p=lambda x:comb(a+b,x)*comb(c+d,a+c-x)/comb(n,a+c);q=p(a)
    return sum(p(x) for x in range(max(0,a+c-c-d),min(a+b,a+c)+1) if p(x)<=q+1e-12)
print('fisher L',fisher(23,1,15,9),'C',fisher(21,3,15,9))
