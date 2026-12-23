"""Published harness gaps (same model, success points), sorted by what the harness was compared with.
Hand-picked from this stream's claims, so this shows a pattern, not a proper pooled estimate.
kind: mature = finished product or tuned general agent against another;
      weak   = bare loop, generic default, shell-only or a harness that does not fit the model;
      tuned  = searched or tuned on the same tasks it was scored on.
"""
from statistics import median
ROWS = [  # gap, kind, what, source
 (6.7, "mature", "Opus 4.8, first of two detectable gaps, HarnessTax", "2612.05657"),
 (17.5, "mature", "Opus 4.8, second detectable gap, HarnessTax (neither survives correction for many tests)", "2612.05657"),
 (12.9, "mature", "GPT-5.6 Sol, HarnessTax (gone once cheating runs are removed)", "2612.05657"),
 (1.7, "mature", "SWE-bench Pro V2, middle of three models", "2610.24206"),
 (7.5, "mature", "SWE-bench Pro V2, largest of three models", "2610.24206"),
 (0.9, "mature", "SWE-bench Pro V2, smallest of three models", "2610.24206"),
 (5.7, "mature", "Opus 4.5, Terminus 2 over Claude Code, Terminal-Bench 2", "2601.11868"),
 (14.4, "mature", "GPT-5, Codex CLI over Terminus 2, Terminal-Bench 2 (time limits may explain part)", "2601.11868"),
 (7.8, "mature", "V4.1 Flash, OpenCode over Claude Code, 45 hardest tasks, not detectable", "2610.04433"),
 (14.4, "weak", "V4.1 Flash, OpenCode over mini-SWE-agent, 45 hardest tasks", "2610.04433"),
 (13.0, "weak", "GLM-5.1 over a bare harness", "2605.23950"),
 (14.2, "weak", "small model, tuned middleware over generic default, held out (BFCL)", "2609.05736"),
 (14.0, "weak", "Opus on GAIA level 2 over a generic loop", "2606.08529"),
 (25.0, "weak", "V4-Flash chemistry, fitted harness over bare", "2609.24974"),
 (18.4, "weak", "Qwen3.5-9B, fitted harness over bare", "2609.24974"),
 (10.7, "weak", "SWE-agent over shell only, 2024", "2405.15793"),
 (5.1, "weak", "V4.1 Flash, DeepSeek Harness over shell only, no test given", "2612.02442"),
 (13.7, "tuned", "LangChain, Terminal-Bench 2", "langchain.com"),
 (7.3, "tuned", "AHE where tuned", "AHE paper"),
 (13.8, "tuned", "Parthenon, legal, largest of four (6.2 to 13.8); one skill file per scored case", "2606.04602"),
 (23.6, "tuned", "Beaver, science curation, over its own base agent (22.4 over the best rival); 8 of 23 scored papers used in tuning", "2606.21005"),
]
for k in ("mature", "weak", "tuned"):
    g = sorted(r[0] for r in ROWS if r[1] == k)
    print(f"{k:<7} n={len(g)}  median {median(g):.1f}  range {g[0]} to {g[-1]}")
print("AHE again, on tasks it was not tuned on: 0.4")
