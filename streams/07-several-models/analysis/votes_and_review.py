"""When does a vote or a review pass pay? Plain sums, no model calls. Run: python3 votes_and_review.py"""
import random
random.seed(7); N=200_000
def rho(n,eff): return (n/eff-1)/(n-1)      # shared-mistake level implied by "n judges are worth eff votes"
def vote(p,r,n):                            # majority of n copies, accuracy p, correlation r (beta-binomial)
    k=1/r-1; ok=0
    for _ in range(N):
        q=random.betavariate(p*k,(1-p)*k); ok+= (q>.5) if n is None else sum(random.random()<q for _ in range(n))*2>n
    return ok/N
print("correlation implied: 9 judges worth 2.18 ->",round(rho(9,2.18),2),"| 10 worth 3.5 ->",round(rho(10,3.5),2))
print("\naccuracy of one | shared mistakes | 3 votes | 9 votes | endless votes")
for p in (.6,.7,.8,.9):
    for r in (.21,.39): print(f"{p:.0%} | {r} | "+" | ".join(f"{vote(p,r,n):.1%}" for n in (3,9,None)))
print("\nreview pass: share of false alarms the author may accept before the pass does net harm")
print("(a wrongly accepted alarm is taken to cost as much as a fixed mistake gains)")
for name,pr in (("fresh session",.315),("second family",.286)): print(f"{name}: precision {pr:.1%}, {(1-pr)/pr:.1f} false alarms per real error, may accept at most {pr/(1-pr):.0%}")
print("\ncheap draft checked by the strong model: cost against the strong model alone (accepted .20, rewritten 1.15)")
for a in (0,.16,.3,.5,.7,.9): print(f"accepted {a:.0%}: {a*.20+(1-a)*1.15:.2f}")
