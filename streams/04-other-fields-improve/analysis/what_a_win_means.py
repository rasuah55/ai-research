"""what_a_win_means.py - a new rule won its test. How likely is it to be any good?

Start from how often new ideas really help in fields that measured it, then test each idea on n cases, old against new,
several runs per case. The outcome per case is the change in share passed. Exact sums, no simulation noise needed for the maths,
but tasks differ in difficulty, so we draw them.
"""
import random
random.seed(11)
MIX = {  # share of ideas that help / do nothing / harm
    "Microsoft: a third each": (1/3, 1/3, 1/3),
    "Google and Bing: about 15% help": (.15, .65, .20),
}
STEP = .10   # a good idea adds 10 points, a bad one takes 10
BASE = .70


def trial(effect, n, runs):
    """net change in passes, old against new, on n fresh cases"""
    d = 0
    for _ in range(n):
        q = random.betavariate(BASE * .67, (1 - BASE) * .67)      # uneven tasks: two runs of one task correlate 0.6
        q2 = min(1, max(0, q + effect * (4 * q * (1 - q)) / .336))  # the change bites on tasks in the middle, average = effect
        a = sum(random.random() < q for _ in range(runs)); b = sum(random.random() < q2 for _ in range(runs))
        d += b - a
    return d


N = 6000
print("Of the ideas you KEEP: share that truly help / do nothing / harm      (and share of truly good ideas you throw away)")
for name, mix in MIX.items():
    print("\n" + name)
    for n, runs in ((8, 1), (8, 3), (20, 3), (40, 3)):
        res = {e: [trial(e, n, runs) for _ in range(N)] for e in (STEP, 0, -STEP)}
        for label, bar in (("anything better", 1), ("clearly better", max(2, round(1.28 * (2 * n * runs * .084) ** .5)))):
            kept = [m * sum(x >= bar for x in res[e]) / N for m, e in zip(mix, (STEP, 0, -STEP))]
            tot = sum(kept)
            print(f"   {n:2d} cases x {runs} runs, keep if {label:15s} (+{bar}): "
                  + " / ".join(f"{100*k/tot:3.0f}%" for k in kept) + f"      lost {100*(1-kept[0]/mix[0]):3.0f}%")
print("\nA single failure: does it mean anything?")
for r in (.3, .2, .1):
    print(f"   a task that fails {r:.0%} of the time by chance fails twice more in a row {100*r*r:.0f}% of the time")

print("\nScreen first, then test? Screen = 8 cases x 1 run, go on if better at all. Test = 20 new cases x 3 runs, keep if +4 or more")
print("   (runs counted for old and new version together; 'good' = an idea that truly adds 10 points)")
for name, mix in MIX.items():
    s = {e: sum(trial(e, 8, 1) >= 1 for _ in range(N)) / N for e in (STEP, 0, -STEP)}
    t = {e: sum(trial(e, 20, 3) >= 4 for _ in range(N)) / N for e in (STEP, 0, -STEP)}
    for label, passed, cost in (("test every idea", {e: t[e] for e in t}, 120),
                                ("screen, then test", {e: s[e] * t[e] for e in t}, 16 + 120 * sum(m * s[e] for m, e in zip(mix, s)))):
        k = [m * passed[e] for m, e in zip(mix, (STEP, 0, -STEP))]
        print(f"   {name[:16]:16s} {label:18s} {cost:4.0f} runs per idea, kept rules truly good {100*k[0]/sum(k):3.0f}%, good ideas found {100*k[0]/mix[0]:3.0f}%, "
              f"runs per good rule {cost/k[0]:5.0f}")
