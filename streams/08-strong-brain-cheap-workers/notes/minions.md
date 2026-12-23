# Minions / MinionS: cost and quality against single models (helper: minions)

**What exists.** Minion (naive chat between a local and a remote model) and MinionS (remote model decomposes, local model runs subtasks over chunks, remote aggregates), arXiv 2502.15964, ICML 2025. Only one remote-only baseline appears in the main table: GPT-4o. Local models are Llama-3.2/3.1 (1B to 8B) and Qwen2.5-3B. Cost counts remote API tokens only, at Jan 2025 GPT-4o list price; local is assumed free.

**Table 1 (macro over FinanceBench, LongHealth, QASPER; claims 01 to 05, 26).**
- Remote-only GPT-4o: 0.724 at $0.233 per query.
- MinionS, Llama-8B local: 0.709 at $0.042 (about 18% of cost).
- MinionS, Llama-3B: 0.662 at $0.052. This does not match the text's "93.4% at 16.6%"; our arithmetic gives 91% and 22%.
- Naive Minion, Llama-8B: 0.630 at $0.008.
- Local only, Llama-8B: 0.444 at $0.000.

**Where it does worse.** Under MinionS with 8B, FinanceBench (0.804 vs 0.826) and QASPER (0.582 vs 0.598) lose most, and LongHealth is nearly level (0.740 vs 0.748). With the 3B and Qwen models, FinanceBench and LongHealth fall further. Naive Minion loses 11 to 15 points on LongHealth and QASPER.

**Knobs (Section 6.3 to 6.4; claims 08 to 12).** Tasks per round 1 to 16: up to +14 points, prefill x2. Samples 1 to 32: +7.4 points, prefill x5. Chunks from 100 to 5 pages: +11.7 points, prefill x2.41. Rounds: +4.2 points for $0.006 per extra round (naive Minion). The scratchpad sentence says "8.6 dollars", which looks like a unit error.

**Worker size.** Text only: 1B recovers 49.5%, 3B 93.4%, 8B 97.9% (claim 25).

**If the worker is not free.** The paper gives no worker token counts and says tokens are "a poor proxy for cost on-device" (claim 22). Our reading: the 8B split stays cheaper than GPT-4o alone unless the worker's tokens cost more than $0.191 per query, about 82% of the frontier bill (claim 26). Derived: remote-only FinanceBench implies about 100k input tokens, MinionS-8B about 20k (claim 23; upper-bound estimates).

**Mid-priced single model.** Not in the main table. Table 3 has one remote-only gpt-4-turbo row (LongHealth 0.768, QASPER 0.391, no cost) (claim 21).

**Re-tests.** No independent replication on long-document QA. RectifyFlow (arXiv 2612.01860, Dec 2026) re-ran Minions on tool use with DeepSeek-V4-Flash as cloud: Minions reached 59.7% of cloud-only quality at 52% of cost on BFCL and 63% at 66% on ToolSandbox (claims 15, 18). This is the authors' own method paper. Gradientsys (2507.06520) used a MinionS-style baseline on GAIA: 15.0% at normalized cost 1.00 against 24.1% at 0.22 (claim 24). Our reading: neither re-test isolates the single mid-priced model alone.

**Surprises.** Table 2 shows remote choice matters a lot (Llama-70B remote: QASPER 0.144), against the text's "within 0.07" (claim 13). Table 4 and 5 are synthetic micro-tests on the 3B model (claims 06, 07).

**Open.** A matched run with a mid-priced model alone at the same cost; token counts for workers; FinanceBench 3B row checked against Table 2.

**Unopened.** Together AI blog (together.ai/blog/minions); AMD Ryzen writeup (amd.com, Jul 2025); the HN item "Minions secure is vibe coded vaporware" (news.ycombinator.com/item?id=44195484); Intelligence per Watt (arXiv 2511.07885, mentions Minions, no numbers).
