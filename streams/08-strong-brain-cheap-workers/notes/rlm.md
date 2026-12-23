# Stream 08 notes: Recursive Language Models (RLM), helper rlm

## What exists
- Original paper: arXiv 2512.24601 (Zhang, Kraska, Khattab), v3 dated 2026-05-11. Root model runs a Python REPL, the prompt sits in a variable, and the root calls cheaper sub-models (GPT-5 root with GPT-5-mini sub-calls; Qwen3-Coder-480B root with Qwen3-Coder sub-calls). Four benchmarks: CodeQA, BrowseComp+ (1K), OOLONG, OOLONG-Pairs.
- Baselines: base model, CodeAct with BM25 retrieval, CodeAct with sub-calls, compaction agent (GPT-5-nano compacts, GPT-5 answers), OpenCode, Claude Code (Opus 4.1).
- Independent: arXiv 2603.02615 (single author, DeepSeek v3.2 and Kimi K2, filtered subset, single run); arXiv 2603.15653 (SRLM, a competing method by other authors); arXiv 2612.31834 (7B open model, N=20); a NeurIPS 2026 cost-aware audit (abstract only); a third-party minRLM benchmark (competitor's page).

## What works
- Long inputs: RLM(GPT-5, depth 1) got 91.3 on BrowseComp+ (1K) at $0.99 mean, against compaction 70.5 at $0.57 and CodeAct+BM25 51.0 at $0.71. Base models score 0.0 there because the input does not fit.
- Information-dense tasks: OOLONG-Pairs (32K tokens) went from 0.1 (GPT-5 base) to 58.0 F1 with RLM depth 1.
- Median cost: the authors say the median RLM run is cheaper than the median base run, but tails are long (Figure 11, values not extracted).

## What does not, and when
- The "26% against compaction" headline is a median over four tasks, with a nano summariser for compaction. The paper's own C.2 says nano and GPT-5 were comparable on 20 BrowseComp samples. Our reading: the gap is partly a weak-baseline effect.
- Short inputs: the paper says RLM beats base GPT-5 "beyond 2^14" tokens. Below that, the text gives no advantage.
- CodeQA with Qwen3-Coder: depth 0 (66.0) beat every sub-calling variant. Qwen3-Coder syntax errors propagate into sub-calls (authors' explanation).
- Deeper recursion is not monotone: Qwen3-Coder CodeQA fell 66 to 44 from depth 0 to 3; OOLONG fell 48 to 26 from depth 1 to 2.
- Replication (2603.02615): on OOLONG, DeepSeek depth 2 fell 42.1 to 33.7; Kimi K2 base 86.6 fell to 60.0 with the scaffold. On S-NIAH the scaffold lowered accuracy (100 to 85 for DeepSeek). Latency went 3.6 s to 344.5 s at depth 2.
- SRLM (2603.15653): a no-sub-call variant matched or beat recursion; most gain came from the REPL.
- Third-party minRLM benchmark (GPT-5-mini, 50 queries per task): official RLM 69.7% at $7.92 against vanilla 69.5% at $4.74. On GPT-5-nano, RLM 43.3% against vanilla 63.2%.
- NeurIPS 2026 audit: matched simpler routes match or beat standard RLM at lower cost; RLM 5.8 to 15.9 times costlier (abstract only).

## Surprises
- The authors' own Table 1 rows often have standard deviations larger than the means (e.g. $1.88 ± $3.30). Medians are not in the table.
- Compaction cost $8.98 on BrowseComp+ with Qwen3-Coder, the most expensive baseline cell.
- HN thread (46475395, 23 comments) raised novelty ("isn't this just subagents?") more than cost.

## Still open
- Dollar medians and spreads per cell (Figure 11, Figures 14-15 histograms) not extracted.
- Full text of the NeurIPS 2026 audit not located.
- No replication uses the same root and sub-model pairing (GPT-5 with GPT-5-mini) at scale.
- Sub-2^14 numbers are in Figure 1 only.

## Promising sources not opened
- arXiv 2612.31834 and 2610.26431 (video summarisation) were only skimmed.
- Authors' blog post https://alexzhang13.github.io/blog/2025/rlm/ (not opened).
- Prime Intellect write-up https://www.primeintellect.ai/blog/rlm (not opened).
