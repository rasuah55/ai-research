# Memory systems vs full context or plain search (helper: memory-systems)

Claims saved: `streams/05-shrinking-ai-context/claims/memory-systems.jsonl` (21 claims, IDs 05-memory-systems-01 to -21).

## What exists
- Benchmarks used: LongMemEval (2410.10813), LoCoMo, MemoryAgentBench (2507.05257), ConvoMem (2511.10523), BEAM (2510.27246).
- Systems compared with full context or plain retrieval: Mem0, Zep, Letta filesystem, Graphiti, cognee, A-Mem, MemGPT, Becos, ZenBrain.

## What works, what doesn't
- Short histories that fit the window (about 26k tokens, LoCoMo): full context is at least as accurate as the memory systems in most reruns. Narva (pre-registered, independent-looking, all 1,540 questions): whole conversation 79.9% vs vector search 60.7%, Graphiti 52.1%, Mem0 OSS 45.8% (claim 20). ConvoMem: full context 94.7% vs Mem0 77.5% on user facts, and 77-90% vs 30-45% on preferences (claim 06).
- Cost is the case for memory. LongMemEval at about 101k tokens with prompt caching: memory is cheaper from about 10 turns, not before (claim 07). Mem0's own paper: 72.9 J for full context vs 66.9 for Mem0, at 26k vs 1.8k tokens (claim 08).
- Weak model: with GPT-4o-mini, Mem0 beat full context on one LoCoMo conversation, 78% vs 74%. With stronger models, full context matched or beat Mem0 (claim 10).
- MemoryAgentBench, overall: long-context GPT-4o-mini 42.2, BM25 41.5, MemGPT 28.3, Zep 24.0, Mem0 21.1 (claims 14 and 15). This is the strongest single-table result against Mem0 and Zep, though the authors are academic and the numbers are one harness.
- Long histories (1M to 10M tokens, BEAM): the authors' own memory method beat long-context and RAG at every length (claim 17). Only the authors' method is compared, and the gains are relative percentages.

## Surprises
- Plain files work: Letta's filesystem agent reports 74.0% on LoCoMo vs Mem0's 68.5% (claim 19). The agent also used semantic search, so it is not a pure grep baseline.
- LongMemEval-S: commercial memory features (ChatGPT, Coze) lost 37% and 64% vs offline reading (claim 02). This is 2024 data and a small sample (97 questions).
- Mem0 open source dated old conversations by the day of ingest (Narva finding).

## Vendor-tested or disputed
- Mem0 paper (2504.19413), Mem0 research page (mem0.ai/research-3, 92.5 LoCoMo, 2026), Letta blog, Zep blog (against Mem0), Becos paper (2611.19199, Becos is the authors' product), ZenBrain (2604.23878, the authors' own system).
- LoCoMo itself is contested (answer-key errors and an 73% full-context score vs 68% Mem0 dispute). Not settled.

## Still open
- No full-context number exists at LongMemEval-M scale (1.5M tokens). Full context is not feasible there, so the question stays open for very long histories.
- Table 8 of LongMemEval (five extra LLMs, LC vs memory) is garbled in extraction; not used.
- Zep's 75.14 and Mem0's 68.44 graph score are not verified against the pages' full text.
- The Mem0 2026 rewrite (92.5 LoCoMo) has no independent rerun found.

## Sources not opened (promising)
- Hindsight, arXiv 2512.12818 (99 citations).
- Aktagon "Is a Filesystem All You Need?" (https://signals.aktagon.com/articles/2026/02/benchmarking-ai-agent-memory-is-a-filesystem-all-you-need/), a secondary write-up of the Letta result.
- SimpleMem, arXiv 2601.02553 (ICML 2026, 231 citations).
- MemoryArena, arXiv 2602.16313.
- Zep vs Mem0 comparison (mem0.ai/blog), vendor-written.
