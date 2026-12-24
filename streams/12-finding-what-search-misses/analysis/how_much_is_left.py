"""Estimating what two searches both missed (capture-recapture), and when it misleads. Own sums.
Run: python3 how_much_is_left.py"""
import numpy as np
def est(a, b, both): return (a + 1) * (b + 1) / (both + 1) - 1      # Chapman's formula
print("Worked example: search A finds 20 useful sources, search B finds 15, 10 are in both.")
print(f"  found together: {20+15-10}; estimated total: {est(20,15,10):.0f}; probably still unfound: {est(20,15,10)-25:.0f}")
rng = np.random.default_rng(2); N = 100; T = 20000
print("\n100 useful sources really exist. Each search finds a source with the chance shown.")
print(f"{'case':<58}{'found':>7}{'estimate':>10}{'worst 1 in 20':>15}")
def run(name, pa, pb):
    A, B = rng.random((T, N)) < pa, rng.random((T, N)) < pb
    e = est(A.sum(1), B.sum(1), (A & B).sum(1)); print(f"{name:<58}{(A|B).sum(1).mean():>7.0f}{np.median(e):>10.0f}{np.quantile(e,.05):>15.0f}")
run("independent searches, every source equally findable (40%)", .4, .4)
easy = np.where(np.arange(N) < 50, .7, .1); run("half easy (70%), half hard (10%), same for both", easy, easy)
hid = np.where(np.arange(N) < 60, .6, 0); run("40 sources neither search can reach at all", hid, hid)
run("searches that favour different kinds", easy, easy[::-1])
