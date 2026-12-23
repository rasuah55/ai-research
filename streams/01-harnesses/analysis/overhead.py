"""What a harness's fixed start-up text costs per job, for a cheap worker and for a strong planner.
Inputs were read from opened pages on 2026-12-23 (see report). Only the fixed text is priced:
not the growing history, not output, not extra turns.
"""
PRE = {"Claude Code (about 33,000)": 33000, "OpenCode (about 7,000)": 7000}  # systima.ai, 3 runs
PRICE = {  # dollars per million tokens: first send, later send if cached, later send if not cached
    "DeepSeek Flash off-peak": (0.15, 0.003, 0.15),
    "DeepSeek Flash peak": (0.30, 0.006, 0.30),  # peak = double; cached price doubled too (assumed)
    "Opus 5.6": (5.00, 0.20, 4.00),  # first send = 5-minute cache write
}
print("Dollars per job for the fixed text alone")
for turns in (5, 20, 60):
    for m, (w, h, miss) in PRICE.items():
        row = []
        for n, t in PRE.items():
            good = (t * w + t * (turns - 1) * h) / 1e6
            bad = (t * w + t * (turns - 1) * miss) / 1e6
            row.append(f"{n}: cached {good:.4f}, never cached {bad:.4f}")
        print(f"{turns:>3} turns | {m:<24} | " + " | ".join(row))
w, h, miss = PRICE["DeepSeek Flash off-peak"]
d = 26000
for jobs in (100, 1000):
    lo = jobs * (d * w + d * 19 * h) / 1e6
    hi = jobs * (d * w + d * 19 * miss) / 1e6
    print(f"Extra for {jobs} Flash jobs of 20 turns, 26,000 more tokens: ${lo:.2f} cached, ${hi:.2f} never cached")
