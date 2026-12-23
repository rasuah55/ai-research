"""Accepting or rejecting changes to a process on few test cases.
A change fixes a share f of failing cases and breaks a share b of passing ones."""
import random, math, statistics as S
random.seed(5)
def binom(n,p): return sum(random.random()<p for _ in range(n))
def signp(w,l):
    n=w+l
    return sum(math.comb(n,i) for i in range(w,n+1))/2**n if n else 1
rules={"better by 1+":lambda w,l:w>l,"a win, no loss":lambda w,l:w>=1 and l==0,"2 wins, no loss":lambda w,l:w>=2 and l==0,"sign test 5%":lambda w,l:signp(w,l)<=.05}
kinds={"useless (fixes 10%, breaks 4.3%)":(.10,.0429),"harmful -5 pts":(.05,.0929),"helps +5 pts":(.25,.0357),"helps +10 pts":(.40,.0286),"helps +20 pts":(.70,.0143)}
print("A. Chance that a change is accepted; process now passes 70% of cases; paired comparison; one run each")
print("change | rule | n=7 n=15 n=30 n=100")
for k,(f,b) in kinds.items():
  for r,fn in rules.items():
    out=[]
    for n in (7,15,30,100):
      t=0
      for _ in range(6000):
        fail=binom(n,.3); t+=fn(binom(fail,f),binom(n-fail,b))
      out.append(f"{t/6000:.2f}")
    print(f"{k} | {r} | "+" ".join(out))
print("\nB. Best of K versions that are in truth all equally good (70%): score the winner shows on n cases")
print("K | n=7 n=15 n=30 n=100")
for K in (2,5,10,20,50):
    print(K,"|"," ".join(f"{S.mean(max(binom(n,.7) for _ in range(K))/n for _ in range(1500)):.2f}" for n in (7,15,30,100)))
def loop(n,mode,rounds=40,N=1500,good=.2,bad=.3):
    """N = the real world of cases; the test is n of them. Each round one failing case is patched (works 70%).
    The patch also changes the rest of the world: 20% of patches generalise (fix 8% of failures), 30% harm (break 4% of passes), the rest change nothing.
    mode: reuse = same test and patches aimed at it; fresh = patches aimed at old cases, judged on n new ones; hold = accept on reused test, then veto by a second, untouched set of n"""
    W=[random.random()<.6 for _ in range(N)]; idx=list(range(N)); random.shuffle(idx); T=idx[:n]; H=idx[n:2*n]
    for r in range(rounds):
        fails=[i for i in T if not W[i]]
        if not fails: break
        new=W[:]; i=random.choice(fails)
        if random.random()<.7: new[i]=True
        u=random.random()
        for j in range(N):
            if j==i: continue
            if u<good and not W[j] and random.random()<.08: new[j]=True
            elif u>1-bad and W[j] and random.random()<.04: new[j]=False
        def d(X): return sum(new[j] for j in X)-sum(W[j] for j in X)
        if mode=="reuse": ok=d(T)>0
        elif mode=="fresh":
            F=random.sample([j for j in range(N) if j!=i],n); ok=d(F)>0
        elif mode=="hold": ok=d(T)>0 and d(H)>=0
        elif mode=="all": ok=True
        if ok: W=new
        if mode=="fresh": T=random.sample(range(N),n)
    return sum(W[j] for j in T)/n, sum(W)/N, r+1
print("\nC. Forty rounds of 'patch a failing case, keep the patch if the test improves'. Start: 60% of the real world")
print("n mode | score on own test, true score, spread of true score")
for n in (7,15,30,100):
  for m in ("all","reuse","hold","fresh"):
    X=[loop(n,m) for _ in range(150)]
    print(n,m,"|",f"{S.mean(x[0] for x in X):.2f} {S.mean(x[1] for x in X):.3f} {S.pstdev([x[1] for x in X]):.3f}")
