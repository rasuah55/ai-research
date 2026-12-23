#!/usr/bin/env python3
"""What carrying context costs, and when to shorten it, start fresh, or compress before reading.

Extends analysis/code/compaction_timing.py. What is added, and why:
  F  a fixed front part (system prompt, tools) that stays cached when the conversation is shortened: it is not rewritten
  p  share of calls that miss the cache (a pause longer than the cache life, or an edited beginning): these pay the write price
  R  tokens opened again after shortening because the short version lost them
  k  who writes the short version: the model itself (output price) or plain code (free)
  Haiku's five-times price for any prompt above 100,000 tokens
A "call" is one request to the model. One user message can cause dozens of calls.
Every closed formula is checked against a call-by-call simulation. Prices: $ per million tokens, vendor pages, 23 Dec 2026.
"""
import math
from collections import namedtuple
M = namedtuple("M", "inp read write out write1h")
P = {"Fable 5.2": M(8, .20, 10, 40, 16), "Opus 5.6": M(4, .20, 5, 20, 8), "Sonnet 5.6": M(2, .10, 2.5, 10, None),
     "Haiku 5.5": M(.10, .01, .125, .5, None), "DeepSeek flash (off-peak)": M(.15, .003, .15, .60, None)}


def tier(name, size):
    return 5 if name.startswith("Haiku") and size > 100_000 else 1


def reset_cost(m, size, S, F, R, by_model):
    """One shortening: read everything once more and write the short version (only if a model does it), then store S and R again."""
    return ((F + size) * m.read + S * m.out if by_model else 0) + (S + R) * m.write


def carry(m, p):
    return (1 - p) * m.read + p * m.write


def best(m, S, d, F=0, R=0, p=0.0, by_model=True):
    """Conversation size (without F) at which to shorten, for the lowest average cost. Grows from B=S+R by d per call."""
    B, c = S + R, carry(m, p)
    fixed = reset_cost(m, B, S, F, R, by_model)
    return B + math.sqrt(2 * d * fixed / c)


def per_call(name, L, S, d, F=0, R=0, p=0.0, by_model=True, tiers=True):
    """Average $ per call by simulation of one full cycle. New text and answers cost the same in every plan, so they are left out."""
    m, size, tot, n = P[name], S + R, 0.0, 0
    while size < L:
        size += d; n += 1
        tot += (F + size - d / 2) * carry(m, p) * (tier(name, F + size) if tiers else 1)
    tot += reset_cost(m, size, S, F, R, by_model) * (tier(name, F + size) if tiers and by_model else 1)
    return tot / n / 1e6


def check():
    for name, m in P.items():
        for S, d, F, R, p, bm in ((5000, 2000, 0, 0, 0, True), (10000, 6000, 20000, 5000, .05, True), (20000, 3000, 20000, 0, 0, False)):
            L = best(m, S, d, F, R, p, bm)
            at = per_call(name, L, S, d, F, R, p, bm, False)
            low = min(per_call(name, x, S, d, F, R, p, bm, False) for x in range(S + R + d, int(L * 3), d))
            assert at < low * 1.02, (name, S, at, low)


def main():
    check()
    print("1. Best conversation size to shorten at (tokens on top of a 20,000 fixed front; 10,000 left after; +3,000 per call)")
    print(f"   {'':<27}{'cache never missed':>19}{'5% missed':>11}{'20% missed':>12}{'loses 10k,':>13}{'written by':>12}")
    print(f"   {'':<27}{'':>19}{'':>11}{'':>12}{'reopened':>13}{'code':>12}")
    a = dict(S=10000, d=3000, F=20000)
    for n, m in P.items():
        v = [best(m, **a), best(m, p=.05, **a), best(m, p=.2, **a), best(m, R=10000, **a), best(m, by_model=False, **a)]
        print(f"   {n:<27}{v[0]:>19,.0f}{v[1]:>11,.0f}{v[2]:>12,.0f}{v[3]:>13,.0f}{v[4]:>12,.0f}")
    print("   Haiku: never let the whole prompt pass 100,000 tokens; every later call then costs five times as much.")

    print("   Best WHOLE prompt size (fixed 20,000 included) if a call adds 1,000 / 3,000 / 10,000 tokens, and how flat the curve is:")
    for n, m in P.items():
        g = [20000 + best(m, S=10000, d=d, F=20000) for d in (1000, 3000, 10000)]
        c = [per_call(n, L, 10000, 3000, 20000, tiers=False) for L in (70000, 100000, 150000)]
        print(f"   {n:<27}" + " / ".join(f"{x:,.0f}" for x in g) + "   cost per call at 70k, 100k, 150k history: " + ", ".join(f"${x:.5f}" for x in c))

    print("\n2. Calls still to come before one shortening pays back (down to 10,000; 20,000 fixed front)")
    print(f"   {'':<27}" + "".join(f"{f'from {N//1000}k':>11}" for N in (50000, 100000, 150000, 300000)))
    for n, m in P.items():
        print(f"   {n:<27}" + "".join(f"{reset_cost(m, N, 10000, 20000, 0, True)*tier(n, N+20000)/((N+20000)*carry(m,0)*tier(n,N+20000)-30000*carry(m,0)):>11.1f}" for N in (50000, 100000, 150000, 300000)))

    print("\n3. How the best size moves with the cached price (Opus 5.6 otherwise; same case as 1)")
    for share in (1, .5, .25, .10, .05, .025, .01):
        m = P["Opus 5.6"]._replace(read=4 * share)
        print(f"   cached input at {share:>5.1%} of fresh: shorten at {best(m, **a):>9,.0f}; pays back from 150k after {reset_cost(m,150000,10000,20000,0,True)/(140000*m.read):>5.1f} calls")

    print("\n4. Cache misses: share of calls missed at which misses cost as much as all cached reading")
    for n, m in P.items():
        print(f"   {n:<27}{m.read/(m.write):>6.1%}   one miss at 150,000 tokens costs ${150000*m.write*tier(n,150000)/1e6:.3f} = {m.write/m.read:.0f} cached re-reads")
    for n in ("Fable 5.2", "Opus 5.6"):
        m = P[n]
        print(f"   {n}: 1-hour cache beats 5-minute at 150k and +3k a call if more than {3000*(m.write1h-m.write)/(150000*(m.write-m.read)):.1%} of calls follow a 5 to 60 minute pause")

    print("\n5. One long session or fresh calls: 40 steps, each adds 3,000 tokens; 20,000 fixed front (cached for all)")
    print(f"   {'':<27}{'one session':>12}{'shorten once,':>14}{'fresh each step, handoff of':>41}")
    print(f"   {'':<27}{'':>12}{'at step 20':>14}{'0':>11}{'3,000':>15}{'10,000':>15}   (handoff written by the model)")
    for n, m in P.items():
        k, d, F = 40, 3000, 20000
        def run(start, steps): return sum((F + start + i * d) * m.read * tier(n, F + start + i * d) for i in range(steps))
        one = run(0, k)
        half = run(0, 20) + reset_cost(m, 20 * d, 10000, F, 0, True) + run(10000, 20)
        fresh = [k * (F * m.read + H * (m.out + m.write)) for H in (0, 3000, 10000)]
        print(f"   {n:<27}{one/1e6:>12.4f}{half/1e6:>14.4f}{fresh[0]/1e6:>11.4f}{fresh[1]/1e6:>15.4f}{fresh[2]/1e6:>15.4f}")
    print("   Largest model-written handoff at which fresh-every-step ties with one session of n steps (3,000 tokens a step):")
    for n, m in P.items():
        print(f"   {n:<27}" + "  ".join(f"n={k}: {3000*(k-1)/2*m.read/(m.out+m.write):>5,.0f}" for k in (20, 40, 80, 160)))

    print("\n6. A 50,000-token document cut to 5,000 before the main model sees it, then kept for 30 calls ($)")
    h = P["Haiku 5.5"]
    for n in ("Fable 5.2", "Opus 5.6", "Sonnet 5.6", "Haiku 5.5"):
        m = P[n]; raw = 50000 * (m.write + 30 * m.read); small = 5000 * (m.write + 30 * m.read)
        print(f"   {n:<14} full text {raw/1e6:.4f} | cut by Haiku 5.5 {(50000*h.inp+5000*h.out+small)/1e6:.4f} | cut by itself {(50000*m.inp+5000*m.out+small)/1e6:.4f} | cutting it after it is already cached saves {(45000*30*m.read-5000*(m.out+m.write)-50000*m.read)/1e6:+.4f}")

    for n in ("Fable 5.2", "Opus 5.6"):
        m = P[n]; k = 50000 / 3
        print(f"   {n}: cut only 3 times smaller by Haiku 5.5: ${(50000*h.inp+k*h.out+k*(m.write+30*m.read))/1e6:.3f}")

    print("\n7. What one written token is worth")
    for n, m in P.items():
        print(f"   {n:<27} 1 output token = {m.out/m.write:.0f} fresh stored = {m.out/m.read:.0f} cached re-reads")
    print("   Clearing by code may leave (output+write)/write times as much text as a model summary for the same bill:", {n: round((m.out + m.write) / m.write, 1) for n, m in P.items()})


if __name__ == "__main__":
    main()
