import json,os
cs=json.load(open('cases.json'));pos=[c for c in cs if c['type']!='none'];neg=[c for c in cs if c['type']=='none']
for a in ('L_sonnet','C_sonnet','C_haiku','N_haiku','N_sonnet'):
    if not os.path.exists(f'r_{a}.json'): continue
    r=json.load(open(f'r_{a}.json'))
    if a[0]=='N':
        s=lambda c:(r[c['id']]['out'] or {}).get('percent',0)
        P=[s(c) for c in pos];N=[s(c) for c in neg]
        auc=sum((p>n)+.5*(p==n) for p in P for n in N)/len(P)/len(N)
        print(a,'AUC',round(auc,2),'>=50: obj',sum(p>=50 for p in P),'none',sum(n>=50 for n in N),'means',sum(P)/24,sum(N)/24)
    else:
        f=lambda c:len((r[c['id']]['out'] or {}).get('findings',[]))
        print(a,'flagged obj',sum(f(c)>0 for c in pos),'none',sum(f(c)>0 for c in neg),'findings',sum(map(f,pos)),sum(map(f,neg)),{t:sum(f(c)>0 for c in pos if c['type']==t) for t in('world','words')})
    print('  cost',round(sum(x['cost'] for x in r.values()),2))
