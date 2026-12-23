# Session shape: one append-only orchestrator session vs fresh calls rebuilt from notes

Helper: session-shape. Claims in `streams/08-strong-brain-cheap-workers/claims/session-shape.jsonl` (25 claims, all verified by quote).

## What exists
- Fresh-state designs with a harness-held state: Stateless Language Agents (2610.07625), Humanize MLE Agents (2610.13494, reset every k experiments), LoopsBench (2608.00267, includes the Ralph loop).
- Append-only and caching: Manus blog (cache hit rate, append-only), "Don't Break the Cache" (2601.06007), "Physical Cost of Context" (2610.34763).
- Context-length evidence: Chroma context rot (18 LLMs), 2505.06120 (multi-turn loss), 2603.04814 (memory vs long context cost).

## What works
- Caching makes a long append-only history much cheaper than its raw token count. 2601.06007 measured 41-80% API cost cuts. Manus cites a 10x cached/uncached price gap on Sonnet (2025 prices).
- A stateless coordinator that rebuilds a small context from harness state cut tokens: 93% fewer tokens to reach the strongest kernel baseline (2610.07625). The stateful baseline's call read about 99K input tokens vs about 8K for a fresh session. Cached inputs were over 90% of tokens in both arms, so the cost gap is smaller than the token gap.
- Session caps with reset: HMA (2610.13494) kept 87.3% of early output length late in the run vs 60.8% for single-agent runs. Its stylised cousin (2610.06069) predicts decomposition wins at depth 20+ and tests in one ledger task.

## What does not work, and when
- Rewriting history breaks the cache. Keeping only the last five observations cut prompt volume 33% but raised uncached prefill 608.5% (2610.34763).
- Per-turn compaction lost success for 3 of 4 models on Terminal-Bench 2 (Opus 58.4% to 40.4%). Cost was not better: Opus $0.831 full history vs $1.087 CCM (2609.35540).
- LoopsBench: the Ralph fresh-invocation loop resolved 7.84%, vs 24.11% for dynamic workflows and about 18-21% for goal-mode loops (2608.00267). Not a controlled test.
- Fact memory vs full history: long context recalled more facts on two of three benchmarks, and the memory system only breaks even after about ten turns at 100k tokens (2603.04814).

## Surprises
- The 39% multi-turn drop (2505.06120) is about a user spreading an instruction over turns. It does not test an orchestrator's own history. The authors' own advice is to start a new conversation with the same information.
- Anthropic dropped context resets once Opus 4.5 removed "context anxiety", and ran one session with automatic compaction (harness post). The reset result is model-specific.
- CCM's caching claim holds for Opus and Kimi, but Sonnet was about equal ($0.468 vs $0.472).

## Still open
- No paper runs the exact comparison: one append-only orchestrator vs fresh calls rebuilt from notes, same model, same tasks, with caching on. The closest are SLA and HMA, and both change more than one thing.
- Quality of the rebuilt note is the hidden variable. No source measured note fidelity against a full transcript for an orchestrator.
- Stream 05 (compaction) covers observation masking in depth; 2508.21433 is only cited here.

## Sources not opened (promising)
- Trained Agentic Context Management, https://arxiv.org/pdf/2610.02404
- TokenPilot: Cache-Efficient Context Management, https://arxiv.org/pdf/2606.17016
- Frames: The Prompt Cache as a Third Category of Agent Context, https://arxiv.org/pdf/2612.25352
- The Harness Effect (token economics of orchestration), https://arxiv.org/pdf/2607.06906
- MarkovSim bounded-context harness, https://arxiv.org/pdf/2610.35349
- Thoughtworks Radar on the Ralph loop, https://www.thoughtworks.com/radar/techniques/ralph-loop
