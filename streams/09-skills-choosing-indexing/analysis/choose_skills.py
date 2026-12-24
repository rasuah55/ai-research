"""What does it cost to choose skills, and do several choosers help? Our own sums, not measurements.
Prices per million tokens, 23 December 2026. Run: python3 choose_skills.py"""
import numpy as np
LINE, BODY, TASK, CALLS = 100, 3000, 1000, 40          # tokens per list entry, per full skill, per request; calls in a session
OPUS_STORE, OPUS_READ, SCORER = 8.0, 0.20, 0.10        # one-hour cache write, cached read, decision model input
print("1. Cost of one session's choices (dollars): the strong model carries the list, or a scorer reads it once per job")
print(f"{'skills':>7} {'list tokens':>12} {'carried on Opus':>16} {'scorer, list':>13} {'scorer, all full texts':>23} {'scorer, 20 full texts':>22}")
for n in (12, 60, 200, 1000):
    L = n * LINE
    print(f"{n:>7} {L:>12,} {L*(OPUS_STORE+CALLS*OPUS_READ)/1e6:>16.3f} {(L+TASK)*SCORER/1e6:>13.4f} {(n*BODY+TASK)*SCORER/1e6:>16.4f} ({n*BODY//1000}k) {(20*BODY+TASK)*SCORER/1e6:>15.4f}")
print("\n2. Three choosers against the best one. 12 cards, one right. Each score = signal + shared error + own error.")
rng = np.random.default_rng(1); T = 40000; N = 12
def pick(share, sig=(1.9, 1.6, 1.6)):
    common = rng.normal(size=(T, 1, N)) * share**.5
    s = common + rng.normal(size=(T, 3, N)) * (1 - share)**.5
    for i, g in enumerate(sig): s[:, i, 0] += g        # card 0 is the right one
    top = s.argmax(2); z = (s - s.mean(2, keepdims=True)) / s.std(2, keepdims=True)
    votes = np.stack([(top == k).sum(1) for k in range(N)], 1)
    rank = s.argsort(2).argsort(2); rrf = (1 / (60 + N - rank)).sum(1)
    ok = (z > 1.5).all(1); only = ok.sum(1) == 1
    return [(top[:, 0] == 0).mean(), ((votes.argmax(1) == 0)).mean(), (z.mean(1).argmax(1) == 0).mean(), (rrf.argmax(1) == 0).mean(), only.mean(), (ok[only].argmax(1) == 0).mean()]
print(f"{'shared error':>13} {'best alone':>11} {'vote':>6} {'mean of z':>10} {'rank fusion':>12} | {'all z>1.5 names one card':>25} {'right when it does':>19}")
for sh in (0, .4, .8): print(f"{sh:>13} " + "{:>11.0%} {:>6.0%} {:>10.0%} {:>12.0%} | {:>25.0%} {:>19.0%}".format(*pick(sh)))
print("\n3. How long before a self-learning chooser knows anything? Uses needed to try each skill 90 times (30 cases, three runs):")
for n in (12, 60, 200): print(f"  {n:>4} skills: {n*90:>6,} uses; at 20 a day, {n*90/20/30:.0f} months")
