# Harness-only swings of 10+ points (stream 01, helper big-swings-h)

Saved claims: streams/01-harnesses/claims/big-swings-h.jsonl (17 records; 14 verified, 3 reported: LangChain post, Epoch post, METR 2024 post).

## What exists
- Same-model, different-harness gaps of 10+ points appear in roughly five kinds of source: (a) optimizer-found harnesses (Meta-Harness, AHE, PRISM/Beyond Prompts, Self-Harness, LangChain's TB2 post); (b) author-built harness contrasts (the disclosure paper 2605.23950 grid, Starace GAIA 2606.08529); (c) vendor-native CLI versus a neutral harness (Terminal-Bench 2.0 appendix, Grep-All-You-Need 2605.15184); (d) early scaffold ablations (SWE-agent 2405.15793); (e) leaderboard rows (TB2 and SWE-bench Pro).

## What works (and by how much)
- Terminal-Bench 2.0 (2601.11868, Table 2, 95% CIs about +/-3): GPT-5 scored 49.6 with Codex CLI versus 35.2 with Terminus 2, a 14.4-point gap. Claude Opus 4.5 scored 57.8 with Terminus 2 versus 52.1 with Claude Code.
- Grep-All-You-Need (Table 1, n=116, single run): Opus 4.6 scored 93.1 in the authors' Chronos harness and 76.7 in Claude Code on grep. The gap reverses for Gemini 3.1 Pro (Chronos 91.4 vs Gemini CLI 81.9).
- Disclosure paper 2605.23950 (Table 2, 100 SWE-bench Verified tasks, two runs per cell): harness-only changes moved GLM-5.1 by 13.0 points and two other models by 8.5 each, against 2.5 to 5.0 points for model swaps.
- Self-Harness 2606.09498: held-out TB2 gains of +21.4 (MiniMax), +14.3 (Qwen), +14.2 (GLM-5), with the model fixed.

## What does not
- SWE-bench Pro V2 (2610.24206, 4.5): for three open-weight models on 642 tasks, scaffold moved accuracy little (one pair differed by 1.7 points). Scaffold explained 0.3% of outcome variance; task explained 32%.
- Beyond Prompts (2609.05736, Table 2): the optimizers that reached the best mean lift also reached worst-case lifts near -13 points on tau2-Retail. GEPA-MW and BH-PO CIs cross zero.
- Terminal-Bench 2.0 authors conclude that model choice usually matters more than scaffold.

## Surprises
- Starace's 28-point Opus gap (2606.08529) is 14 points on the primary slice. The 28 comes after removing units flagged by an SDK defect.
- Meta-Harness and AHE both search and score on the same 89 TB2 tasks (AHE: k=2 rollouts, 10 iterations). Their gains (+1.7 over Terminus-KIRA; +7.3 over seed) are smaller than the headline numbers suggest.
- Self-Harness uses held-out pass counts in its acceptance rule, so "held-out" is not untouched.
- Our reading: the 10+ point cases share three features: a weak or mismatched baseline harness, tuning on the scored tasks, and small n (often 50 to 120 tasks, one or two runs). Clean controlled grids show smaller mean effects.

## Still open
- Confidence intervals are missing from most vendor and optimizer papers. Only Beyond Prompts, SWE-bench Pro V2, Terminal-Bench 2.0 and Starace report them.
- The Grok 4 SWE-agent versus xAI scaffold claim (58.6 to 72-75) could not be verified; a search snippet also failed to find the source.
- The Morph SEAL versus Claude Code figure (Opus 4.5, 45.9 to 55.4) appears in the disclosure paper and a Quesma chart, but the primary source was not opened.
- The CAIS SWE-bench Pro figure (GPT-5.4, 50.5 Terminus-2 vs 54.7 Codex) comes from a search snippet; the blog returned 404.
- Vercel's tool-removal post (80% to 100%) uses 5 queries and was not saved.

## Promising sources not opened
- Gundlach et al., "Just a wrapper" (HAL-based cost analysis, up to 100x efficiency spread): https://www.lesswrong.com/posts/jXLi3dhSpSMd7B6z8/just-a-wrapper-how-much-do-scaffolds-matter-1
- Double Measurement Confound in Agent Benchmarks, arXiv 2609.09218
- Don't Blame the Large Language Model, arXiv 2607.03691 (https://huggingface.co/papers/2607.03691.md)
- Confucius Code Agent, arXiv 2512.10398 (SWE-Agent 42.7 vs CCA 45.5, search snippet only)
- Harness-Bench, arXiv 2605.27922 (partly read; run counts not checked)
- HAL SWE-bench Verified Mini model page: https://hal.cs.princeton.edu/model/Claude%20Sonnet%204.5%20(September%202025)
