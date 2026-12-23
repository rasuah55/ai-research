#!/usr/bin/env python3
"""Break-even sums: strong brain + cheap workers against one model alone.
Prices: vendor pages, 23 Dec 2026, $ per million tokens. Token counts are ASSUMPTIONS, change them in the jobs table at the bottom.
Run: python3 breakeven.py
"""
# name: (fresh input, 5-minute cache write, cache read, output)
P = {
 "Fable 5.2":  (8.0, 10.0, 0.20, 40.0),
 "Opus 5.6":   (4.0, 5.0, 0.20, 20.0),
 "Sonnet 5.6": (2.0, 2.5, 0.10, 10.0),
 "Haiku 5.5":  (0.10, 0.125, 0.01, 0.50),   # prompts up to 100k tokens; 5x dearer above
 "DS Flash off-peak": (0.15, 0.15, 0.003, 0.60),
 "DS Flash peak":     (0.30, 0.30, 0.006, 1.20),
}
M = 1e6

def alone(m, raw, turns, out, base=10_000):
    """One session that only gets added to. Everything is written to cache once and reread on each later turn."""
    _, w, r, o = P[m]
    if m == "Haiku 5.5" and base + raw + out > 100_000: w, r, o = 0.625, 0.05, 2.50   # long-prompt price (cautious: all turns)
    ctx = base + raw + out
    reread = sum(base + (raw + out) * t / turns for t in range(1, turns))
    return (ctx * w + reread * r + out * o) / M

def workers(m, n, raw, out_each, overlap=1.0, base=14_000, turns=5):
    """n separate sessions sharing raw*overlap tokens. base = start-up tokens per worker (14,000 measured in this project)."""
    return n * alone(m, raw * overlap / n, turns, out_each, base)

def brain(m, calls, out, records, base=10_000):
    return alone(m, records, calls, out, base)

def split(b, w, n, raw, calls, bout, wout, rec, overlap=1.0):
    B = brain(b, calls, bout, n * rec); W = workers(w, n, raw, wout, overlap)
    return B, W

def alone_notes(m, raw, turns, out, chunk=100_000, note=3_000, base=10_000):
    """One model that starts a fresh session every `chunk` tokens and carries a note forward. The fair rival on wide jobs."""
    k = max(1, round(raw / chunk))
    if k == 1: return alone(m, raw, turns, out, base)
    return k * alone(m, raw / k + note, max(2, round(turns / k)), out / k + note, base)

def per_success(cost, q, review=0.0):
    """Money per right answer if wrong ones are thrown away and redone. Only fair when wrong answers are noticed."""
    return (cost + review) / q

def show(title, raw, turns, out, n, calls, bout, wout, rec):
    print(f"\n## {title}: {raw:,} raw tokens; alone = {turns} turns, {out:,} output; split = {n} workers, brain {calls} calls, {bout:,} output")
    for m in ("Fable 5.2", "Opus 5.6", "Sonnet 5.6", "Haiku 5.5", "DS Flash off-peak"):
        print(f"  alone  {m:32s} ${alone(m, raw, turns, out):.3f}")
    for m in ("Opus 5.6", "Sonnet 5.6"):
        print(f"  alone, fresh session per 100k + notes  {m:11s} ${alone_notes(m, raw, turns, out):.3f}")
    for b in ("Fable 5.2", "Opus 5.6", "Sonnet 5.6"):
        for w in ("Haiku 5.5", "DS Flash off-peak"):
            B, W = split(b, w, n, raw, calls, bout, wout, rec)
            print(f"  split  {b+' + '+w:32s} ${B+W:.3f}   brain is {B/(B+W):.0%}")

def max_brain_out(b, w, rival, raw, turns, out, n, calls, wout, rec):
    """Largest brain output (tokens) at which the split still costs no more than the rival alone."""
    target = alone(rival, raw, turns, out)
    lo, hi = 0, 500_000
    if sum(split(b, w, n, raw, calls, 0, wout, rec)) > target: return None
    for _ in range(50):
        mid = (lo + hi) / 2
        if sum(split(b, w, n, raw, calls, mid, wout, rec)) <= target: lo = mid
        else: hi = mid
    return int(lo)

def needed_quality(c_split, c_rival, q_rival, loss):
    """Success rate the split needs so that cost + (1-q)*loss equals the rival's. loss = what a wrong result costs you, $."""
    return q_rival + (c_split - c_rival) / loss

if __name__ == "__main__":
    jobs = {
     "Small job (5 pages)":       dict(raw=40_000,  turns=8,  out=6_000,  n=2,  calls=3, bout=3_000, wout=3_000, rec=800),
     "Medium job (25 pages)":     dict(raw=200_000, turns=25, out=15_000, n=6,  calls=4, bout=6_000, wout=5_000, rec=1_500),
     "Wide job (100 pages)":      dict(raw=800_000, turns=80, out=40_000, n=20, calls=6, bout=12_000, wout=6_000, rec=2_000),
    }
    for t, j in jobs.items():
        show(t, **j)
        for b in ("Fable 5.2", "Opus 5.6"):
            for rival in ("Sonnet 5.6", "Opus 5.6"):
                x = max_brain_out(b, "Haiku 5.5", rival, j["raw"], j["turns"], j["out"], j["n"], j["calls"], j["wout"], j["rec"])
                print(f"  {b} + Haiku stays under {rival} alone up to {x if x is None else format(x, ',')} brain output tokens")
        for ov in (1.0, 2.0):   # workers often read the same page twice
            c = sum(split("Opus 5.6", "Haiku 5.5", j["n"], j["raw"], j["calls"], j["bout"], j["wout"], j["rec"], ov))
            print(f"  Opus + Haiku with pages read {ov:.0f}x: ${c:.3f}")
        cs = sum(split("Opus 5.6", "Haiku 5.5", j["n"], j["raw"], j["calls"], j["bout"], j["wout"], j["rec"]))
        cr = alone("Sonnet 5.6", j["raw"], j["turns"], j["out"])
        for loss in (1, 5, 20):
            gap = min(1.0, (cr - cs) / loss)
            print(f"  if a wrong result costs ${loss}: Opus + Haiku still wins while it is right up to {gap:.1%} of the time less often than Sonnet alone")
        print("  Opus 5.6 at low effort: same dollars as Sonnet 5.6 at high effort on the Artificial Analysis index ($1.42, $1.40), so use the Sonnet line for it")

    print("\n## Published scores turned into dollars per right answer (derived, assumes a wrong answer is noticed and redone)")
    for name, c, q in [
        ("Sonnet 5 lead + Haiku 4.5, 1x budget (2612.28759)", 0.49, .500),
        ("Sonnet 5 lead + Haiku 4.5, 2x budget (2612.28759)", 1.51, .668),
        ("Sonnet 5 alone (2612.28759)", 1.25, .796),
        ("Haiku 4.5 alone, 2x budget (2612.28759)", 1.25, .465)]:
        print(f"  {name:52s} ${per_success(c, q):.2f}")
