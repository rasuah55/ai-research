# Big swings from the harness alone (big-swings-s)

Claim IDs are 01-big-swings-s-NN.

## What exists
- Big positive swings: custom vs vendor CLI on long-memory QA, Haiku 4.5 83.6 vs 55.2, 116 questions (01); LangChain 52.8 to 66.5 on TB2 (09); AHE 69.7 to 77.0 on TB2 (19); optimizer edits +10 to +14 held out on tool-calling benchmarks (07); GAIA up to 28 points (15); edit format 6.7 to 68.3 (26); TB2 leaderboard Opus 4.6 58.0 to 81.8 (05); SWE-agent +10.7 over shell-only (11).
- Small or no swings: METR (14); 35 releases of Qwen Code (16); SWE-Bench Pro V2 spread 0.9 and 1.7 near ceiling, 7.5 for one model (17); three harnesses with reruns (23); HarnessTax variance split (21).

## When a big swing is real, and when not (Our reading)
1. **Something broke in one arm.** Unreadable edit format (26), output cap not continued (24), timeouts from too much reasoning effort (10: 53.9 vs 63.6). These are large and real, and specific to a model-harness pair.
2. **The baseline is bare or generic.** Shell-only (11), stock Deep Agents on a small model (07), minimal ReAct (15), a no-retry H1 harness (27). Three mature products differ far less (21, 23).
3. **Tuned on the test set.** Meta-Harness (04), LangChain (09), AHE (19). AHE's same harness gained 0.4 on 500 untouched SWE-bench tasks (20).
4. **Cheating or settings.** ForgeCode 81.8 falls to about 71.7 without answer-bearing files (22). Same model and harness scored 10 to 14 points apart between HarnessTax and published runs (task sample may explain part).
5. **Noise.** 45 tasks detect a 12-point gap about half the time (25). Single-run, small-n comparisons are weak.
Held-out evidence for 10+ point gains does exist (07, 15), mainly on non-coding tasks with weak baselines. So "harness does not matter" holds for swapping mature coding harnesses, not for building one up from a weak start.

## Surprises
- Capability does not reliably shrink sensitivity: GAIA's strongest Anthropic model gained most (15).
- The sign of a harness gap flips with model and tool mode (02, 24).
- In the grep study, at other haystack sizes (Table 2) Claude Code beats the custom harness for Haiku at short settings, so the 28-point gap is condition-specific. That table was read, not saved as a claim.

## Still open
- No study found with mature harnesses, many tasks, repeats, and a weak cheap model on long held-out tasks showing a 10+ point gap beyond single pairings.
- How much of TB2 leaderboard spread survives the cheating clean-up.
- Scale's SWE-bench Pro page was not opened; the 45.9 vs 55.4 Opus 4.5 figure circulating comes via secondary pages, and Augment's own run puts Claude Code lower (18). Do not quote 9.5 points.

## Not opened
- HAL, double-digit same-model gaps: https://arxiv.org/abs/2510.11977
- Epoch SWE-bench Verified scaffold comparisons: https://epoch.ai/benchmarks/swe-bench-verified
- Bjarnason et al. on rerun spread of up to 6 points (cited in 2610.04433)
- Evo-Bench: https://arxiv.org/abs/2608.09096
- Terminal-Bench integrity update: https://www.tbench.ai/news/leaderboard-integrity-update
- ForgeCode reply: https://forgecode.dev/blog/tags/term-bench/
