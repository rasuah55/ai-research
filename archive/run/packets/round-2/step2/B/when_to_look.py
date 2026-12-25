"""When should an outside reader look at running work? Simulation, own assumptions (all can be changed below).
Work is a row of steps. In each step it may go off course with chance h; from then on every step is wasted until someone notices.
A look costs money and misses some; a false alarm costs a correction. The last look comes at the end. What is missed there reaches the person, priced at P."""
import random
STEP,LOOK,NOTE,P=0.05,0.015,0.08,5.0        # dollars: one step of the worker, one look, one correction, one fault reaching the person
CATCH,FALSE=0.8,0.10                        # share of faults a look catches; share of sound work it flags
def run(n,h,looks,r):
    cost=0; off=None; i=done=0
    while done<n:
        i+=1; cost+=STEP
        if off is None:
            if r.random()<h: off=done
            done+=1
        else: done+=1
        if i in looks or done==n:
            if looks=={0}: break             # nobody looks
            cost+=LOOK
            if off is not None and r.random()<CATCH: cost+=NOTE; done=off; off=None
            elif off is None and r.random()<FALSE: cost+=NOTE
    return cost+(P if off is not None else 0),off is not None
plans={'never':{0},'only at the end':set(),'every step':set(range(1,3000)),'every 5':set(range(5,3000,5)),'every 10':set(range(10,3000,10)),'every 30':set(range(30,3000,30)),
 'at 3, 9, 27, 81, ...':{3**k for k in range(1,8)},'at 5, 10, 20, 40, ...':{5*2**k for k in range(9)}}
for h in (0.002,0.01,0.03):
    print(f"\nchance of going off course per step: {h}\n{'':24}"+''.join(f"{str(n)+' steps':>18}" for n in (5,30,150)))
    for name,l in plans.items():
        out=''
        for n in (5,30,150):
            r=random.Random(1); x=[run(n,h,l,r) for _ in range(4000)]
            out+=f"{sum(c for c,_ in x)/len(x):>10.2f} ({sum(b for _,b in x)/len(x):>4.0%})"
        print(f"{name:24}{out}")
print("\nDollars per job, with a fault that reaches the person counted as $5; in brackets the share of jobs that end with one.")
