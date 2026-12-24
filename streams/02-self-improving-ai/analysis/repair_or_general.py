"""Does a repair need a different test from a general improvement?

A repair aims at one kind of task that failed. A general improvement should help everywhere.
Edits are invented here, in shares close to three published counts: 22 of 60 proposed edits were unsafe (arXiv 2612.13341),
42% of 1,137 rewrites made things worse (2611.06444), 15 of 60 fixed a problem that wasn't there (2607.13083).
Every number below follows from the assumptions in EDITS and WORLD. Read the pattern, not the decimals.
"""
import numpy as np
rng = np.random.default_rng(7); N = 40_000
WORLD = dict(kind=.10, near=.30)          # share of all work: the failing kind, and its neighbours
OLD_KIND, OLD_NEAR = .35, .90             # how often the old version passes each
EDITS = {                                 # share, pass rate on: the failed case, new cases of the kind, neighbours
    "truly repairs":        (.45, .85, .85, .90),
    "only fixes that case": (.12, .90, .35, .90),
    "does nothing":         (.08, .35, .35, .90),
    "repairs, but breaks neighbours": (.35, .85, .85, .65)}

def spread(p, shape, k=6):                # cases differ from each other: a beta around the mean
    return rng.beta(p * k, (1 - p) * k, shape)

def wins(p, runs):                        # passes over all cases and runs
    return rng.binomial(runs, p).sum(axis=1)

def shifted(base, old, new):              # move every case's pass rate by the edit, on the same cases
    return np.clip(base + (new - old), .01, .99)

def test(edit, same, near, runs, need, allow):
    """Keep if the kind gains at least `need` passes and the neighbours lose at most `allow`."""
    _, pf, pk, pn = EDITS[edit]
    f = spread(.20, (N, 1)); ok = np.ones(N, bool)          # the failed case: known to fail most of the time
    gain = wins(shifted(f, OLD_KIND, pf), runs) - wins(f, runs)
    if same:
        k = spread(OLD_KIND, (N, same)); gain = gain + wins(shifted(k, OLD_KIND, pk), runs) - wins(k, runs)
    ok &= gain >= need
    if near:
        n = spread(OLD_NEAR, (N, near)); ok &= wins(n, runs) - wins(shifted(n, OLD_NEAR, pn), runs) <= allow
    return ok.mean()

def general(edit, cases, runs, need):
    """The test for general improvements: random cases from all work, keep if clearly ahead."""
    _, pf, pk, pn = EDITS[edit]
    u = rng.random((N, cases)); kind = u < WORLD["kind"]; near = (~kind) & (u < WORLD["kind"] + WORLD["near"])
    base = np.where(kind, spread(OLD_KIND, (N, cases)), spread(OLD_NEAR, (N, cases)))
    new = base + kind * (pk - OLD_KIND) + near * (pn - OLD_NEAR)
    return (wins(np.clip(new, .01, .99), runs) - wins(base, runs) >= need).mean()

def value(edit):                          # points over all work
    _, pf, pk, pn = EDITS[edit]
    return 100 * (WORLD["kind"] * (pk - OLD_KIND) + WORLD["near"] * (pn - OLD_NEAR))

DESIGNS = [
    ("the failed case, once",                       2,  lambda e: test(e, 0, 0, 1, 1, 0)),
    ("the plan: failed case + 1 contrast, once",    4,  lambda e: test(e, 0, 1, 1, 1, 0)),
    ("the failed case, three times",                6,  lambda e: test(e, 0, 0, 3, 2, 0)),
    ("plus 3 new cases of the kind, x3",           24,  lambda e: test(e, 3, 0, 3, 4, 0)),
    ("14-case recipe, once",                       28,  lambda e: test(e, 3, 10, 1, 1, 1)),
    ("14-case recipe, x3",                         84,  lambda e: test(e, 3, 10, 3, 4, 3)),
    ("20 random cases, x3, 4 ahead",              120,  lambda e: general(e, 20, 3, 4))]

print("Worth over all work, in points:", {e: round(value(e), 1) for e in EDITS})
print(f"\n{'test':42s} runs | kept: true repair  one case only  nothing  breaks others | true repairs found | mean gain per kept edit")
for name, runs, f in DESIGNS:
    k = {e: EDITS[e][0] * f(e) for e in EDITS}; s = sum(k.values())
    print(f"{name:42s} {runs:4d} | " + " ".join(f"{100*k[e]/s:12.0f}%" for e in EDITS) + f" | {100*k['truly repairs']/EDITS['truly repairs'][0]:12.0f}%      | {sum(k[e]*value(e) for e in EDITS)/s:+.1f}")

print("\nRun the failed case first, three times. Go on only if it now passes more often than before")
def staged(e, first):                      # the same draws for both stages, as in real use
    _, pf, pk, pn = EDITS[e]
    f = spread(.20, (N, 1)); g = wins(shifted(f, OLD_KIND, pf), 3) - wins(f, 3); go = g >= first
    k = spread(OLD_KIND, (N, 3)); g = g + wins(shifted(k, OLD_KIND, pk), 3) - wins(k, 3)
    n = spread(OLD_NEAR, (N, 10)); ok = go & (g >= 4) & (wins(n, 3) - wins(shifted(n, OLD_NEAR, pn), 3) <= 3)
    return go.mean(), ok.mean()
for first in (1, 2):
    r = {e: staged(e, first) for e in EDITS}; go = sum(EDITS[e][0] * r[e][0] for e in EDITS); k = {e: EDITS[e][0] * r[e][1] for e in EDITS}; s = sum(k.values())
    print(f"   at least {first} more pass in 3: {100*go:.0f}% go on, {6 + 78*go:.0f} runs per proposed edit, kept edits that truly repair {100*k['truly repairs']/s:.0f}%, true repairs found {100*r['truly repairs'][1]:.0f}%")
