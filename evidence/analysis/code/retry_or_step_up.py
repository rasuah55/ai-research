"""retry_or_step_up.py - ask the cheap model again, or call the strong one?

Idea: some questions are easy for a model and some are not. If its chance of being right varies between questions like a
Beta distribution, one number, the correlation r between two tries on the same question, fixes the whole retry curve:

    chance that the next try is right after k wrong ones = p * s / (s + k),   s = (1 - r) / r

p = share right on the first try. First we test this against published numbers, then we use it.
"""
import random
random.seed(7)


def nxt(p, r, k):
    s = (1 - r) / r
    return p * s / (s + k)


print("1. Does the formula fit? Inputs are only p and r from Tables 2 and 3 of arXiv 2612.32959; nothing is tuned.")
print("   (after ONE wrong try the formula is true by definition, so only three and ten wrong tries count as a test)")
SEEN = [("GPT-4o", .870, .76, 3, 7.4), ("GPT-4o", .870, .76, 10, 2.2), ("Llama-3.1-8B, free text", .639, .55, 3, 15.1),
        ("Llama-3.1-8B", .446, .63, 3, 9.2), ("Mistral-7B", .376, .79, 3, 3.4), ("OLMo-2-7B", .364, .66, 3, 6.6),
        ("Phi-4-mini", .418, .65, 3, 7.6), ("Qwen2.5-7B", .525, .85, 3, 3.1), ("Gemma-2-9B", .526, .85, 3, 2.9),
        ("Llama-3.1-8B, set 2", .641, .70, 3, 11.0), ("Mistral-7B, set 2", .615, .84, 3, 3.8), ("OLMo-2-7B, set 2", .674, .86, 3, 4.0),
        ("Phi-4-mini, set 2", .618, .77, 3, 6.6), ("Qwen2.5-7B, set 2", .774, .93, 3, 2.3), ("Gemma-2-9B, set 2", .752, .87, 3, 3.6)]
gaps = []
for name, p, r, k, seen in SEEN:
    f = 100 * nxt(p, r, k); gaps.append(f - seen)
    print(f"   {name:24s} after {k:2d} wrong: formula {f:4.1f}%, measured {seen:4.1f}%")
print(f"   mean gap {sum(gaps)/len(gaps):+.1f} points, largest {max(gaps, key=abs):+.1f}, {len(gaps)} cases")

print("""
2. How many cheap tries before stepping up, first one included?
   Try again only while (a) an answer that passes the check on the next try would be at least as reliable as the strong
   model on these leftovers (80% right), and (b) the next try solves more per dollar than the strong model does.""")
print("   first-try  correl. | check lets through 0%      5%     15%     30%   (strong costs 10x / 30x a cheap try)")
for p in (.6, .75, .87):
    for r in (.4, .6, .76):
        row = []
        for leak in (0, .05, .15, .30):
            cell = []
            for ratio in (10, 30):
                k = 1
                while k < 50:
                    q = nxt(p, r, k)
                    if .9 * q / (.9 * q + leak * (1 - q)) < .8 or q * ratio < .8: break
                    k += 1
                cell.append(k)
            row.append("%2d/%-2d" % tuple(cell))
        print(f"   {p:.2f}       {r:.2f}    |        " + "   ".join(row))

print("\n3. What it does to the result: cheap right 70% at first, correlation 0.6, check wrongly rejects 10%, strong 90%, price ratio 30")
N = 200000; s = (1 - .6) / .6
ps = [random.betavariate(.7 * s, .3 * s) for _ in range(N)]
for leak in (0, .05, .15, .30):
    out = []
    for tries in (1, 2, 3, 5, 8):
        ok = cost = 0
        for q in ps:
            for _ in range(tries):
                cost += 1; right = random.random() < q
                if random.random() < (.9 if right else leak): ok += right; break
            else: cost += 30; ok += random.random() < .9
        out.append(f"{tries}: {100*ok/N:.1f}% at {cost/N/30:.2f}")
    print(f"   leak {leak:.0%}  " + "   ".join(out))
print("   (cost in units of one strong call; strong alone = 90% at 1.00)")

print("""
4. How good must the check be? The exact rule
   cheap-first result minus strong-alone result
     = share of tasks ACCEPTED where only the cheap one is right - share ACCEPTED where only the strong one is right.
   So the check's whole error budget is the tasks the cheap model gets right and the strong one would have missed.""")
print("   Largest share of wrong answers the check may let through and still match the strong model (95%), check rejects 10% of right ones")
print("   strong right where cheap is right:  95% (unrelated mistakes)   97%    98%    99%")
for w in (.5, .7, .85):
    row = []
    for a in (.95, .97, .98, .99):
        b = (.95 - w * a) / (1 - w)          # strong's hit rate where the cheap one is wrong
        row.append(f"{100 * min(1, .9 * w * (1 - a) / ((1 - w) * b)):5.1f}%")
    print(f"   cheap right {w:.0%}:" + " " * 26 + "       ".join(row))
