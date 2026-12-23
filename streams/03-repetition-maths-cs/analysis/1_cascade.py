"""Cheap worker + imperfect check + rescue by a strong model.
p: worker right  q: strong model right  fa: check accepts a wrong answer  fr: check rejects a right one
R: strong call price in cheap calls  c: check price in cheap calls
Exact part (independent errors):
  accept rate A = p(1-fr)+(1-p)fa ; precision of accepted P = p(1-fr)/A
  accuracy = A*P+(1-A)*q  -> gap to strong-only = A*(q-P)
  cost = 1+c+(1-A)R      -> cheaper than strong-only iff A > (1+c)/R
Second part: tasks differ in difficulty, so retries fail together, and the check repeats its mistakes."""
import random, sys
def exact(p,q,fa,fr,R,c=0.1):
    A=p*(1-fr)+(1-p)*fa; P=p*(1-fr)/A
    return A,P,A*P+(1-A)*q,1+c+(1-A)*R
def fa_max(p,q,fr): return p*(1-fr)*(1-q)/(q*(1-p))
print("A. Largest false-accept rate at which the cascade still matches the strong model (false rejects 10%)")
print("worker  strong .85  .90  .95  .99")
for p in (.3,.5,.7,.8,.9): print(f"{p:.2f}   "+"  ".join(f"{100*min(1,fa_max(p,q,.1)):5.1f}%" for q in (.85,.9,.95,.99)))
print("\nB. One try, check, rescue. strong right 95%, check costs 0.1 cheap call. 'mix' = accuracy of sending tasks to the strong model at random for the same money")
print("worker false-acc false-rej ratio | accepted precision accuracy cost/strong mix")
for p in (.5,.7,.85):
  for fa,fr in ((0,0),(.05,.1),(.2,.1),(.4,.2)):
    for R in (3,10,50):
      A,P,acc,cost=exact(p,.95,fa,fr,R); m=min(.95,p+(.95-p)*(cost-1)/(R-1))
      print(f"{p:.2f} {fa:.2f} {fr:.2f} {R:3d} | {A:.2f} {P:.3f} {acc:.3f} {cost/R:.2f} {m:.3f}")
def beta(mean,k): return random.betavariate(mean*k,(1-mean)*k) if k<900 else mean
def sim(p,q,fa,fr,tries,k,sticky,n=60000):
    """k small = tasks very uneven (errors repeat). sticky = share of tasks on which the check judges any wrong answer the same way each time"""
    right=cheap=strong=acc=accright=0
    for _ in range(n):
        d=beta(p,k); fixed=random.random()<sticky; blind=random.random()<fa; done=False
        for _ in range(tries):
            cheap+=1; ok=random.random()<d
            a = random.random()>=fr if ok else (blind if fixed else random.random()<fa)
            if a: acc+=1; accright+=ok; right+=ok; done=True; break
        if not done: strong+=1; right+= random.random()< min(1,q)   # rescue
    return right/n,cheap/n,strong/n,accright/max(1,acc)
random.seed(3)
print("\nC. Retries before rescue. worker 60%, strong 95%, false accept 15%, false reject 10%")
print("tasks tries | accuracy precision cheap-calls strong-calls cost at 10x")
for name,k in (("equal",1000),("uneven",1.0)):
  for t in (1,2,3,5,10):
    a,ch,st,pr=sim(.6,.95,.15,.1,t,k,0.5); print(f"{name:7s} {t:2d} | {a:.3f} {pr:.3f} {ch:.2f} {st:.2f} {ch*1.1+st*10:.2f}")
