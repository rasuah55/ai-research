"""Order of checks that can each stop the work. Rule: smallest cost / rejection chance first."""
import random, itertools, statistics as S
random.seed(7)
def cost(order,c,world):
    t=0
    for w in world:
        for i in order:
            t+=c[i]
            if w[i]: break
    return t/len(world)
def run(corr,k=5,m=400,reps=200):
    r1=[];r2=[];r3=[];r4=[]
    for _ in range(reps):
        c=[random.choice((1,2,5,10,20)) for _ in range(k)]; p=[random.uniform(.05,.6) for _ in range(k)]
        world=[]
        for _ in range(m):
            u=random.random(); world.append([ (u if random.random()<corr else random.random())<p[i] for i in range(k)])
        best=min(cost(o,c,world) for o in itertools.permutations(range(k)))
        rate=[sum(w[i] for w in world)/m for i in range(k)]
        ratio=sorted(range(k),key=lambda i:c[i]/max(rate[i],1e-9))
        left=world; order=[]; rem=set(range(k))      # greedy: rejection chance among what is still alive
        while rem:
            i=min(rem,key=lambda i:c[i]/max(sum(w[i] for w in left)/max(1,len(left)),1e-9)); order.append(i); rem.remove(i); left=[w for w in left if not w[i]]
        r1.append(cost(ratio,c,world)/best); r2.append(cost(order,c,world)/best)
        r3.append(cost(sorted(range(k),key=lambda i:c[i]),c,world)/best); r4.append(cost(sorted(range(k),key=lambda i:-rate[i]),c,world)/best)
    return [f"{S.mean(x):.3f}/{max(x):.2f}" for x in (r1,r2,r3,r4)]
print("cost against the best order, mean/worst | ratio rule | ratio rule on survivors | cheapest first | strictest first")
for corr in (0,.5,.9): print("overlap",corr,*run(corr))
