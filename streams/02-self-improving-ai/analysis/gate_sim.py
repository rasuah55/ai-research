"""What do accept rules do when a process library is tested on 7 to 30 cases?
Invented population, not data: each case has a pass chance (Beta(2.4,1.0), mean about 0.7; many cases near 1).
Each candidate edit has a true effect on the log-odds of every case, plus case-by-case scatter:
60% do nearly nothing, 20% help, 20% hurt. Scores come from simulated pass/fail runs.
Truth is measured on 400 fresh cases. Run: python3 gate_sim.py PART [MIX]  with PART 1, 2 or 3 and MIX even (20% help, 20% hurt) , harsh (5% help, 25% hurt) or measured (50% help, 42% hurt, directions as in arXiv 2611.06444, claim 02-read-skill-loops-11; effect sizes invented and larger than there)"""
import sys
import numpy as np
from math import comb
PART=sys.argv[1] if len(sys.argv)>1 else '1'
MIX={'even':[.6,.2,.2],'harsh':[.7,.05,.25],'measured':[.08,.5,.42]}[sys.argv[2] if len(sys.argv)>2 else 'even']
rng=np.random.default_rng(7)
def logit(p): return np.log(p/(1-p))
def sig(x): return 1/(1+np.exp(-x))
def cases(T,n): return logit(np.clip(rng.beta(2.4,1.0,(T,n)),.02,.98))
def edits(T):
    k=rng.choice(3,T,p=MIX); return np.where(k==0,rng.normal(0,.1,T),np.where(k==1,rng.normal(.8,.3,T),rng.normal(-.8,.3,T)))
SC=.6  # scatter of the effect between cases: an edit helps some cases and hurts others
signp=lambda w,l: sum(comb(w+l,i) for i in range(w,w+l+1))/2**(w+l) if w+l else 1.
PT=np.array([[signp(w,l) for l in range(31)] for w in range(31)])
def once(T,n,k):
    z=cases(T,n); e=edits(T)
    d=e[:,None]+rng.normal(0,SC,(T,n))
    a=rng.binomial(k,sig(z))/k; b=rng.binomial(k,sig(z+d))/k
    Z=cases(T,400); D=e[:,None]+rng.normal(0,SC,(T,400))
    true=(sig(Z+D)-sig(Z)).mean(1)
    maj=lambda x:x>.5
    w=(maj(b)&~maj(a)).sum(1); l=(~maj(b)&maj(a)).sum(1)
    return a.mean(1),b.mean(1),w,l,true
if PART=='1':
    print("PART 1. One edit at a time. 'good' = true gain above 2 points, 'bad' = true loss above 2 points")
    print(f"{'n':>3}{'runs':>5} {'rule':<28}{'accept%':>8}{'bad among accepted%':>21}{'good edits kept%':>18}{'seen gain':>11}{'true gain':>11}")
    for n in (7,15,30):
      for k in (1,3):
        a,b,w,l,t=once(40000,n,k); g=b-a
        R={"any better score":g>1e-9,"2+ net wins":(w-l)>=2,"2+ net wins, 0 new breaks":(w-l>=2)&(l==0),"sign test p<0.05":PT[w,l]<.05,"keep unless worse":g>=-1e-9}
        for name,ok in R.items():
          if ok.sum()<50: print(f"{n:>3}{k:>5} {name:<28}{100*ok.mean():>8.1f}   (almost never fires)");continue
          print(f"{n:>3}{k:>5} {name:<28}{100*ok.mean():>8.1f}{100*(t[ok]<-.02).mean():>21.1f}{100*ok[t>.02].mean():>18.1f}{100*g[ok].mean():>11.1f}{100*t[ok].mean():>11.1f}")
if PART=='2':
    print("\nPART 2. Pick the best of K rewrites on n cases (one run each): seen gain against true gain, points")
    for n in (7,15,30):
      for K in (1,5,10,20):
        T=4000; z=cases(T,n); base=rng.binomial(1,sig(z)).mean(1)
        e=edits(T*K).reshape(T,K); d=e[:,:,None]+rng.normal(0,SC,(T,K,n))
        s=rng.binomial(1,sig(z[:,None,:]+d)).mean(2); i=s.argmax(1)
        Z=cases(T,400); tt=(sig(Z+e[np.arange(T),i][:,None]+rng.normal(0,SC,(T,400)))-sig(Z)).mean(1)
        sh=s[np.arange(T),i]-base
        print(f"n={n:<3} K={K:<3} seen {100*sh.mean():6.1f}   true {100*tt.mean():6.1f}   true gain is negative in {100*(tt<-.005).mean():4.0f}%")
if PART=='3':
    print("\nPART 3. Twenty edits in a row, one library. True change in pass rate after 20 tries (points), and share of libraries that end worse")
def chain(n,k,rule,T=3000,steps=20,fresh=None,pr=.2):
    z=cases(T,n); Z=cases(T,300); z0=Z.copy(); acc=np.zeros(T)
    for _ in range(steps):
        e=edits(T)
        d=e[:,None]+rng.normal(0,SC,(T,n)); D=e[:,None]+rng.normal(0,SC,(T,300))
        a=rng.binomial(k,sig(z))/k; b=rng.binomial(k,sig(z+d))/k
        w=((b>.5)&(a<=.5)).sum(1); l=((b<=.5)&(a>.5)).sum(1)
        ok={"all":np.ones(T,bool),"better":b.mean(1)>a.mean(1)+1e-9,"2net":w-l>=2,"2net0":(w-l>=2)&(l==0)}[rule]
        z=np.where(ok[:,None],z+d,z); Z=np.where(ok[:,None],Z+D,Z); acc+=ok
    c=(sig(Z)-sig(z0)).mean(1); seen=0
    return 100*c.mean(),100*(c<0).mean(),acc.mean()
if PART=='3':
    for n in (7,15,30):
      for k in (1,3):
        for r in ("all","better","2net","2net0"):
          c,bad,ac=chain(n,k,r); print(f"n={n:<3} runs={k} {r:<7} change {c:6.1f}   ends worse {bad:4.0f}%   edits kept {ac:4.1f} of 20")
