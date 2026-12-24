#!/usr/bin/env python3
"""fable_budget.py - can Fable be the brain at the price of Opus alone? List prices and index figures read on 24 December 2026.

Index: Artificial Analysis Intelligence Index v5.1.1, where one model does the whole job alone. It is NOT a test of this design.
"""
M = 1e6
FABLE = dict(fresh=10.0, reread=0.20, write=40.0)      # dollars per million; fresh = read once and stored for 5 minutes
OPUS = dict(fresh=5.0, reread=0.20, write=20.0)
FLASH = dict(fresh=0.15, reread=0.003, write=0.60)     # DeepSeek Flash, off-peak
HAIKU = dict(fresh=0.125, reread=0.01, write=0.50)     # Haiku 5.5, prompts up to 100,000 tokens
PICK = 0.10                                            # decision models: per million read, answers free
IDX = {                                                # effort: (score, tokens written per task, dollars per task or None)
 "Fable 5.2": {"max": (62, 334e3, 32.65), "xhigh": (59, 198e3, None), "high": (58, 122e3, None), "medium": (54, 55.1e3, None), "low": (51, 45.8e3, None)},
 "Opus 5.6": {"max": (65, 200e3, 11.54), "xhigh": (62, 68.2e3, 3.35), "high": (61, 44.8e3, None), "medium": (59, 34.4e3, None), "low": (59, 30.9e3, 1.42)}}
cost = lambda p, fresh=0, reread=0, write=0: (p["fresh"] * fresh + p["reread"] * reread + p["write"] * write) / M

f, o = IDX["Fable 5.2"]["max"], IDX["Opus 5.6"]["xhigh"]
print("1. Where does the ten times come from?")
print(f"   Per token written Fable costs {FABLE['write'] / OPUS['write']:.0f}x Opus. At full effort it also wrote {f[1] / o[1]:.1f}x as much as Opus at its second-highest effort, for the same score ({f[0]}).")
print(f"   Together: ${f[2]:.2f} against ${o[2]:.2f} a task, {f[2] / o[2]:.1f}x.")
w = cost(FABLE, write=f[1]); print(f"   Fable's bill at full effort: writing ${w:.2f} ({w / f[2]:.0%}), reading and re-reading ${f[2] - w:.2f} ({1 - w / f[2]:.0%}).")
print("\n2. Is writing ten times less enough by itself?")
print(f"   A tenth of the writing, same reading: ${f[2] - .9 * w:.2f}. No. The reading has to shrink as well: small fresh questions, and hands that read.")
print("\n3. A budget that fits Opus's price")
def plan(name, target, fw, ff, fr, scans, hands, checks):
    parts = {"Fable writes": cost(FABLE, write=fw), "Fable reads new": cost(FABLE, fresh=ff), "Fable re-reads": cost(FABLE, reread=fr), "pickers search the library": PICK * scans / M,
             "DeepSeek hands": cost(FLASH, *hands), "checks (Haiku)": cost(HAIKU, *checks)}
    t = sum(parts.values()); print(f"   {name}: target ${target:.2f}, comes to ${t:.2f}")
    for k, v in parts.items(): print(f"      {k:30s}${v:5.2f}  {v / t:4.0%}")
    print(f"      Fable writes {fw:,} tokens: {fw / f[1]:.0%} of its full-effort amount, {fw / IDX['Fable 5.2']['low'][1]:.0%} of its low-effort amount. Room for about {fw // 700} choices of 700 tokens, thinking included.")
plan("As dear as Opus at second-highest effort (score 62)", 3.35, 33000, 110000, 2000000, 1500000, (1200000, 6000000, 250000), (400000, 0, 30000))
plan("As dear as Opus at lowest effort (score 59)", 1.42, 14000, 40000, 700000, 500000, (500000, 2500000, 100000), (150000, 0, 12000))
print("\n4. What the rest of the system has to win back, if Fable alone at its lowest effort is the starting point")
l = IDX["Fable 5.2"]["low"][0]; print(f"   {IDX['Opus 5.6']['xhigh'][0] - l} points at the $3.35 price, {IDX['Opus 5.6']['low'][0] - l} points at the $1.42 price.")
print("\n5. Hands: DeepSeek or Haiku, one job of 20,000 shared + 10,000 new tokens read and 2,000 written")
print(f"   Flash ${cost(FLASH, 10000, 20000, 2000):.4f}, Haiku ${cost(HAIKU, 10000, 20000, 2000):.4f}. Over 100,000 tokens in one prompt Haiku costs five times as much; Flash doesn't change.")
print("\n6. Fable's half-price batch rate ($4 in, $20 out) equals the normal rate of Opus. Questions that can wait can go in batches.")
print("\n7. Searching the library: 1,000 cards of 100 tokens $%.3f, 10,000 cards $%.2f, 1,000 full texts of 800 tokens $%.2f." % (PICK * 1e5 / M, PICK * 1e6 / M, PICK * 8e5 / M))
