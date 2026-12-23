# Long sessions: how much is lost to a long context?

## CTXAgent (2610.34425): the closest match
Each model ran the same scripted coding sessions with context tools (arm A) and without (arm B, history only grows). Three seeds per cell; cost counts cache reads, writes, uncached input and output at list price.
- Full history did not clearly hurt. Opus 5.5 scored 0.979 vs 0.968 (mixed, to 244k) and 0.826 vs 0.869 (hard, to 426k). Sonnet 5.5 was better with full history on mixed sessions (0.954 vs 0.926), equal on hard. Haiku 5.5 was flat (05-long-sessions-01, -02).
- It did cost more: Opus 75% more on mixed, 19% more on hard sessions.
- Limits: no intervals; exercises and memory probes at ceiling; one university group (Hamburg/Hereon, public funding, no competing interest declared, but they built the harness).
- The 34%/49% savings compare harnesses; the Claude Code default never compacted (-04).

## LOCA-bench (2602.07962): large drop, but not the same question
Claude 4.5 Opus 96% to 34% to 14.7% (8K, 128K, 256K); GPT-5.2 72 to 38.7 to 21.3. 75 runs per size, no intervals, no cost. Models are late 2025.
- The size is the *environment*, not the history. Bigger environments also mean more items and more distraction, scored all-or-nothing (-05).
- Over-window prompts were truncated, and Claude's trajectories reached 433K and 1.84M against 200K (-06).
- Clearing and compaction gave back little at 128K (-07).
Our reading: it shows that big jobs are harder, not that a long cached session is worse than fresh calls doing the same job.

## Context rot in code audit (2607.17937)
8/10 vs 3/10 is real but p=0.07, one model-task pair (gpt-5.4-mini) picked as susceptible; GPT-5.5 lost nothing in 3+3 long runs; a second task never failed (-08). Irrelevant filler hurt as much as relevant. A full checklist restored 10/10 (-09). Cost used a no-cache-write schedule.

## Other evidence
- Anthropic-authored monitor study: Opus 4.6, GPT 5.4, Gemini 3.1 miss 2-30x more after 800K tokens (-10). Reading, not acting.
- OpenRouter vendor blog: single facts perfect to 900K; counting across the session fell (-11).
- CompAct-Bench: the handoff itself loses a lot at 10% retention (-12). The other side of the trade.
- 2609.32961 is about small open models only and says nothing on frontier flatness (-13).

## Verdict on the advice
Our reading: no evidence here of a loss large enough, on 2026 frontier agents up to about 200-400k tokens, to reverse "stay in the cached session". Evidence of absence is weak (three seeds). Exceptions to watch: tasks that need every obligation or every occurrence (audits, counts), far longer contexts (800K), and weaker or small models on some tasks. None of these sources directly compared one long session with fresh calls given a model-written handoff on the same tasks.

## Scout claims
- long-or-fresh-05: numbers right; add p=0.07, selected pair, small model.
- long-or-fresh-12: soften "task semantics fixed": the workload grows.
- long-or-fresh-13: table numbers right; "2026 model" wrong (late 2025); open-model range at 128-256K is 2.7-20.0, not 2.7-10.7; truncation must be stated.
- notes-state-01: right; say it is across harnesses.
- notes-state-02: right.
- notes-state-03: soften: the zero compact calls are the six mixed sessions; Haiku compacted once on hard sessions.
- notes-state-04: right; 1-2k summaries are Opus.
