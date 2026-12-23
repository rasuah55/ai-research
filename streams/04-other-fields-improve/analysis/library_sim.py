"""How does a small library of written procedures drift under different ways of changing it?
Made-up world, real arithmetic. Run: python3 library_sim.py   (standard library only, about a minute)

World: a library passes a task with chance q (log-odds scale, starts at 70%). Each proposed edit has a
hidden true effect on log-odds: helps (+s), does nothing (0) or hurts (-s). Policies differ in what they keep.
"""
import math, random
from math import comb
R = random.Random(4)
sig = lambda x: 1/(1+math.exp(-x))
L0 = math.log(.7/.3)

def mcnemar(b, c):                      # exact two-sided test on pairs that disagree
    n = b+c
    if n == 0: return 1.0
    return min(1, 2*sum(comb(n, i) for i in range(max(b, c), n+1))/2**n)

print("1. The trial: 6 of 7 with the library, 5 of 7 without. One pair disagrees: p =", mcnemar(1, 0))
print("   Fewest one-sided wins with no losses for p<0.05:", next(n for n in range(1, 20) if mcnemar(n, 0) < .05))

def power(n, pw, pl, sims=20000):       # pw: new way alone passes, pl: old way alone passes
    k = 0
    for _ in range(sims):
        b = c = 0
        for _ in range(n):
            u = R.random()
            b += u < pw; c += pw <= u < pw+pl
        k += b > c and mcnemar(b, c) < .05
    return k/sims
print("2. Chance that a paired trial notices a real gain (rescues 20% of cases, breaks 5%):")
for n in (7, 20, 40, 60, 80, 120): print(f"   {n:4d} cases: {power(n, .20, .05):.0%}")

def draw(mix, s):
    u = R.random(); h, z = mix
    return s if u < h else 0 if u < h+z else -s

def paired(q0, q1, n):                  # shared difficulty: one uniform draw per case, so pairs are correlated
    b = c = 0
    for _ in range(n):
        u = R.random(); a0, a1 = u < q0, u < q1
        if R.random() < .15: a1 = R.random() < q1     # run-to-run noise
        b += a1 and not a0; c += a0 and not a1
    return b, c

def run(policy, mix, s, edits=60, n=10):
    L = L0; rules = 0
    for _ in range(edits):
        e = draw(mix, s)
        if policy == "keep every edit": keep = True
        else:
            b, c = paired(sig(L), sig(L+e), n)
            if policy == "keep if not worse": keep = b >= c
            elif policy == "keep if better": keep = b > c
            elif policy == "keep if 2+ better": keep = b >= c+2
            elif policy == "2+ better, none broken": keep = b >= 2 and c == 0
        if keep: L += e; rules += 1
    return sig(L), rules

print("3. Pass rate after 60 proposed edits (start 70%), mean and worst tenth, and edits kept")
for name, mix in (("a third help, a third flat, a third hurt", (1/3, 1/3)), ("15% help, 65% flat, 20% hurt", (.15, .65))):
    for s in (.15, .5):
        print(f"  Edits: {name}; each real effect {s} log-odds (about {sig(L0+s)-.7:+.0%} at the start)")
        for n in (10, 40):
            for p in ("keep every edit", "keep if not worse", "keep if better", "keep if 2+ better", "2+ better, none broken"):
                if p == "keep every edit" and n == 40: continue
                r = [run(p, mix, s, n=n) for _ in range(1500)]
                q = sorted(x for x, _ in r)
                print(f"    {n:3d} cases per edit  {p:24s} mean {sum(q)/len(q):.0%}  worst tenth below {q[len(q)//10]:.0%}  kept {sum(k for _, k in r)/len(r):4.1f}")

print("4. The funnel: aim corrected after every single result (true aim is right, noise sd 1)")
def funnel(rule, T=20000, k=1.0):
    aim = 0; tot = 0
    for _ in range(T):
        x = aim+R.gauss(0, 1); tot += x*x
        if rule == "adjust": aim -= k*x
    return tot/T
print(f"   leave alone: variance {funnel('none'):.2f}; full correction: {funnel('adjust'):.2f}; correct by a fifth: {funnel('adjust', k=.2):.2f} (theory 2/(2-k) = {2/1.8:.2f})")

print("5. Same card tried on k picks, best one kept: how much the winner's score flatters it (true rate 70% for all, 10 cases)")
for k in (1, 3, 6, 12):
    print(f"   best of {k:2d}: looks like {sum(max(sum(R.random()<.7 for _ in range(10)) for _ in range(k)) for _ in range(5000))/50000:.0%}")
