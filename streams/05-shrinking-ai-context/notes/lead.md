# Lead notes, stream 05

## Set-up and decisions (23 Dec 2026)
- Wave 1: 18 scouts + 2 readers (reader-format, reader-compaction) started together. Skeptic comes after the draft.
- Checked `analysis/code/compaction_timing.py`: formula and brute-force check are right. Gaps: it treats the fixed front (system prompt, tools) as rewritten, ignores cache misses, ignores reopening lost material, and ignores Haiku's 5x price above 100k (its 181k advice for Haiku is therefore wrong). `analysis/context_cost.py` here fixes these; closed form checked against simulation.

## Cost model, half-made conclusions (our sums)
- 20k fixed front, 10k left after, +3k per call: best size to shorten at = 133k Fable, 98k Opus/Sonnet, 73k Haiku. If 5% of calls miss the cache: 76k / 69k / 60k.
- Misses are the big lever: at 2% missed calls (Fable) or 4% (Opus), misses cost as much as all cached reading. One miss at 150k on Fable = $1.50 = 50 re-reads.
- One long session of 40 steps ($0.63) beats fresh-every-step with a 3k model-written handoff ($6.16 Fable). Fresh wins only when steps are independent (no handoff) or handoff is under ~230 tokens (Fable, n=40), or code writes it.
- Compress BEFORE the strong model first reads: 50k doc -> 5k by Haiku, Fable $0.80 -> $0.09. After it is cached: saves about $0.01.
- Output+write is 5x write at every vendor price here: code-kept text can be 5x as long as a model summary for the same bill.
