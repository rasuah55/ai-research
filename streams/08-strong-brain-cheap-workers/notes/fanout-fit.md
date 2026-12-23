# fanout-fit: how many workers, and which jobs suit splitting

Scope: measurements only. Claim IDs are in streams/08-strong-brain-cheap-workers/claims (prefix 08-fanout-fit-).

## What exists
- Coding agents with parallel subagents: 2610.10263 (Codex, Claude Code, Kimi Code; concurrent vs sequential), 2611.33893 (equal time and cost, repository construction).
- Wide search and research: 2602.02636 (WideSeek), 2602.07359 (W&D, parallel tool calls), 2602.01331 (A-MapReduce, not number-extracted), 2603.26499 (AIRA-2 subagent and worker ablation).
- Coordination and merges: 2510.18893 (CodeCRDT), 2610.07261 (NP-Bench), 2610.30074 (block optimization theory), 2606.00953 (Co-Coder).
- Team size curves: 2603.12229 (N=1 to 5 agent teams vs Amdahl), 2612.30721 (dependency wall, 2 to 8 agents).
- Writing: 2509.13312 and 2502.12568 and 2510.05138 (parallel section writers; mostly assertions or non-matched comparisons).

## What works
- Wide, independent retrieval: parallel tool calls or batches gained on wide search. W&D (2602.07359) shows that width helps at a small turn limit, and that a moderate width is best at a large limit (inverted U). Kimi K2.5 (2602.02276) reports up to 4.5x lower latency with F1 72.8% to 79.0%, a vendor self-report.
- Complementary parts with clear boundaries: in 2610.10263 section 7, 131 trajectory pairs where concurrency won; the authors credit separated responsibilities.
- Cohesion-aware partitions: 2606.00953 reports 2.10x speedup at 35% lower cost on dense projects, but the baseline file-parallel arm inflated cost 60% for 1.56x.

## What does not work, and when
- Long coding chains: concurrency lowered task pass for Claude Code on SWE-Verified (59.0 vs 83.0) and on RepoZero (26.7 vs 42.7) (2610.10263).
- Cost: on random repository tasks, subagents added 1 to 5 points at up to 3.8 times the cost (2611.33893). NL2Repo mean cost went from 3.02 to 11.56 USD.
- Coupled code: breaks come from edits to code that every input passes through. Multi-agent runs were the only ones that ended with a non-building program (2 of 30 vs 0 of 38) (2611.33893).
- Team size: measured speedups stay far from Amdahl bounds for most models; GPT-5.2 1.36x, Gemini 3-Flash 1.14x at N=5 (2603.12229). Self-claiming teams median 0.85x vs 1.26x for preassigned.
- Plateau: DeLM 1.60x to 1.68x and CORAL 1.27x to 1.32x from 2 to 8 agents (2612.30721). AIRA-2 with 8 GPUs gave 59.9 vs 56.9 percentile at 3 h over 4 GPUs, against 41.3 for 1 GPU (2603.26499).

## Surprises
- The clearest curves are flat after 2 to 4 workers, not steep. The gain from 4 to 8 is small in every curve measured.
- Parallel writing: the only direct statement about incoherence is an assertion in related work (2509.13312). I did not find a measured parallel-vs-single writer test with coherence scores. The writing side of this question is open.
- The merge step is mostly measured as conflict counts or coordination overhead, not as merge time versus worker count.

## Still open
- A merge-time curve against N. None found.
- A measured split-vs-single test for long-form writing with human or judge coherence scores.
- Kimi K2.5 sub-agent count ablation (blog says up to 100 sub-agents; not verified in the paper).
- The Attention Tax, Handoff Tax model (2610.06069) is stylised, with chosen parameters; not measured. Read as theory only.

## Sources not opened
- https://arxiv.org/abs/2608.22152 (Collaboration Tax; opened, two-agent only)
- https://arxiv.org/abs/2610.06069 (Attention Tax; search excerpt only)
- https://arxiv.org/abs/2602.01331 (A-MapReduce; 41 tables, not read)
- https://arxiv.org/abs/2604.10938 (AgentWebBench, multi-agent coordination in the agentic web; not opened)
- https://arxiv.org/abs/2604.17143 (SeekerGym; not opened)

Our reading: the working rule from these sources is to start at 2 to 4 workers for independent retrieval or batchable parts, keep a single chain for coupled code, and set the split off for long-form writing until a measured test exists.
