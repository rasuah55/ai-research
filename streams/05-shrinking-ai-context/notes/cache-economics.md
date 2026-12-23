# Cache economics: append-only history versus shortening or rewriting

Claims: `streams/05-shrinking-ai-context/claims/cache-economics.jsonl` (05-cache-economics-01 to -30).

## Premise check
The brief says 2609.35540 shows append-only is cheaper than rewriting each step. It does not. That paper (Continuous Context Management) rewrites memory every turn. With caching it was not cheaper for most models: Opus $0.831 full history against $1.087 CCM, Kimi K3 $0.302 against $0.622, Sonnet $0.468 against $0.472 (claim 01). CCM was cheaper only for GLM-5, which had no caching ($0.515 against $0.124). Treat the premise as reversed for cached APIs.

## What exists
- Prices (Anthropic docs): cache write 1.25x base (5-minute) or 2x (1-hour); cache read 0.1x, "0.05x" for Opus 5.6/5.5 and Sonnet 5.6/5.5, "0.025x" for Fable and Mythos 5.2/5.1 (claim 09). The brief's "2-5%" holds only for those newer models; the standard multiplier is 10%.
- Rules (Anthropic docs): matches are exact; a change at tools, system or messages invalidates that level and all later ones (claim 10). Default lifetime 5 minutes from request start (claim 12). Lookback window 20 blocks (claim 27).
- Context editing invalidates the prefix when it clears content; the docs advise clearing enough to justify the write, via `clear_at_least` (claim 13). The client keeps the full history (claim 14).

## What works
- Caching a stable prefix wins by a wide margin: Sonnet 4.5 cost down 77.8 to 78.5% on a 500-session benchmark (claim 16). System-prompt-only caching did about as well as full-context caching.
- Break-even (claim 21): hit rate needed for a cache write to pay is (alpha - 1/r)/(alpha - beta). On Sonnet 4.6 pricing, 0.65 at r=2 and 0.94 at r=6. The measured hit-rate plateau was about 0.89 (claim 19). This compares cache-only with compression, so it is a proxy for our question.
- Compaction pays when rare and large. Uncached re-prefill costs about 5 to 6 times cached input (claim 30). A harness model gives net saving = cache-read savings minus write and output cost minus extra turns (claim 29).

## What does not
- Rewriting every turn with caching (claims 01-03).
- Keep-alive pings cost 6.5 times the rewrites they prevented; a 1-hour TTL on interactive threads raised write spend 31% (claim 25).
- Pruning old tool calls breaks cached representations (claim 18).

## Surprises
In one production trace, cache writes were 9.3% of prompt tokens but 54 to 68% of input spend (claim 23). Warm rewrites within the TTL caused 59% of write spend; compaction that shrank the prompt by over 30% caused 1% (claim 24). Our reading: the expensive thing is unnecessary invalidation, not history length. A hit-rate dashboard hides this.

## Still open
- No paper compares append-only with rewrite at matched success, on one model, with billed cached prices.
- LedgerGate (2612.32538) cuts input tokens 39.7% for Opus but cuts authorized completions from 24 to 8. It models no cache (claims 04-05).
- CARTA (2612.14381): 36% fewer tokens, resolution 71.7% against 72.6%, on 106 continuations; self-hosted, no billed prices (claims 07-08).
- Reprise (2612.25827): self-hosted KV reuse, no prices; token-weighted hit rates 67.8% and 71.0% (claim 06).
- SpecCompact (2611.06876) is about compaction latency, not cost.

## Not opened (search excerpts only)
- TokenPilot, https://arxiv.org/abs/2606.17016: reports cost $8.31 to $4.35.
- Beyond Compaction, https://arxiv.org/abs/2606.11213: says in-place eviction is worse on cache economics.
- CADOC, https://arxiv.org/abs/2609.37012
- Rent or Flush, https://zenodo.org/records/23487138/files/Rent_or_Flush_Paper.pdf
- Break Later or Never, https://www.researchsquare.com/article/rs-11684582/latest.pdf
- Frames (opened) and Silent and Costly, https://arxiv.org/abs/2610.34817 (prompt-cache mis-integration; not opened in depth)
