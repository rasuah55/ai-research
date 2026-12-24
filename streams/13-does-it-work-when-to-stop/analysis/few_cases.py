"""What can 7, 15 or 30 paired cases show? Plain simulation, no model calls. Run: python3 few_cases.py
Each case has its own difficulty. Both ways of working run on the same cases. The new way adds a gain to each case's chance of passing."""
import numpy as np
from math import comb
R=np.random.default_rng(11); S=20000
def sign_p(w,l):                       # two-sided exact sign test on the cases that differ
    n=w+l; k=max(w,l); return min(1,2*sum(comb(n,i) for i in range(k,n+1))/2**n) if n else 1
P=np.array([[sign_p(w,l) for l in range(41)] for w in range(41)])
def draw(n,gain,runs,p=.6,r=.4):       # r: how alike two runs of one case are
    k=1/r-1; q=R.beta(p*k,(1-p)*k,(S,n)); q2=np.clip(q+gain,0,1)
    return R.binomial(runs,q),R.binomial(runs,q2)
def rates(n,gain,runs):
    a,b=draw(n,gain,runs); w=(b>a).sum(1); l=(b<a).sum(1)
    return ((P[w,l]<=.05)&(w>l)).mean(),(w-l>=2).mean(),(w>l).mean()
print("share of times the new way is adopted; starting pass rate 60%")
print("cases | runs each | real gain | strict test (p<=.05) | net 2 wins | any net win")
for n in (7,15,30):
    for runs in (1,3):
        for g in (0,.1,.2,.3): x=rates(n,g,runs); print(f"{n} | {runs} | {g:+.0%} | "+" | ".join(f"{v:.0%}" for v in x))
print("\nsmallest real gain the strict test finds 80% of the time")
for n in (7,15,30,60):
    out=[]
    for runs in (1,3):
        g=next((g for g in np.arange(.05,1.01,.05) if n<=40 and rates(n,g,runs)[0]>=.8),None) if n<=40 else None
        out.append("none" if g is None else f"{g:.0%}")
    if n<=40: print(n,"cases: one run",out[0],"| three runs",out[1])
print("\ngraded scores: smallest gain found 80% of the time, in units of the case-to-case spread of the difference")
T={7:2.447,15:2.145,30:2.045}
for n,t in T.items():
    for d in np.arange(.2,3,.05):
        x=R.normal(d,1,(S,n))
        if (x.mean(1)/(x.std(1,ddof=1)/n**.5)>=t).mean()>=.8: print(n,"cases:",round(float(d),2)); break
a=R.beta(7,2,400000); b=R.beta(6,3,400000)
print("\n6 of 7 against 5 of 7, no view beforehand: chance the first is really better",f"{(a>b).mean():.0%}","| paired, one case apart: p =",sign_p(1,0))
print("needs, with no losses: 6 wins, p =",round(sign_p(6,0),3),"| 5 wins, p =",round(sign_p(5,0),3),"| 8 wins 1 loss, p =",round(sign_p(8,1),3))
print("\nbest of k variants that change nothing, 7 cases: chance at least one shows net 2 wins")
f=rates(7,0,1)[1]
for k in (1,3,5): print(k,f"{1-(1-f)**k:.0%}")
