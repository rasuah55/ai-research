#!/usr/bin/env python3
"""Try the cheap model first, check, and step up to the strong one only when the check says no. When does it pay?

cheap  : right on a share a of tasks, costs c
check  : passes right answers with chance t (the rest are stepped up for nothing), passes wrong ones with chance f, costs v
strong : right on a share b of all tasks. On the ones the cheap model failed it does worse than b: those are the harder ones.
         h = chance the strong model solves a task the cheap one failed.
         By counting: b = a*s + (1-a)*h, where s = chance it solves the ones the cheap one solved.

cost  = c + v + step*C          step  = a*(1-t) + (1-a)*(1-f)
right = a*t + a*(1-t)*s + (1-a)*(1-f)*h
"""
OPUS, SONNET, HAIKU = 1.0, 0.5, 1 / 40          # price ratios per token, 23 Dec 2026: Opus 5.6 = 1


def go(a, b, s, t, f, c, v, C=1.0):
    h = (b - a * s) / (1 - a); step = a * (1 - t) + (1 - a) * (1 - f)
    return c + v + step * C, a * t + a * (1 - t) * s + (1 - a) * (1 - f) * h, step, h


if __name__ == "__main__":
    b, s = 0.80, 0.97
    print(f"Strong model alone: right {b:.0%}, cost 1.00. Strong model solves {s:.0%} of what the cheap one solves.\n")
    print(f"{'cheap right':>11} {'check':<34}{'stepped up':>11}{'cost':>7}{'right':>8}{'lost points':>12}{'saved':>7}")
    checks = [("perfect test, free", 1.0, 0.0, 0.0), ("good test (95% / 5%), free", .95, .05, 0.0), ("cheap AI judge (85% / 30%)", .85, .30, 1 / 40), ("weak self-check (90% / 60%)", .90, .60, 1 / 80),
              ("strong AI judge (90% / 20%)", .90, .20, .15), ("no check at all", 1.0, 1.0, 0.0)]
    for a in (0.35, 0.55, 0.70):
        for name, t, f, v in checks:
            co, r, st, h = go(a, b, s, t, f, HAIKU * 1.5, v)       # the cheap model uses about half as many tokens again
            print(f"{a:>11.0%} {name:<34}{st:>11.0%}{co:>7.2f}{r:>8.1%}{(r - b) * 100:>+12.1f}{1 - co:>7.0%}")
        print()
    print("How good must the check be? Share of wrong cheap answers it may let through, to lose at most 2 points:")
    for a in (0.35, 0.55, 0.70):
        lo = next((f / 100 for f in range(0, 101) if go(a, b, s, .9, f / 100, 0, 0)[1] < b - 0.02), 1)
        print(f"  cheap model right {a:.0%}: up to {lo - .01:.0%} let through")
