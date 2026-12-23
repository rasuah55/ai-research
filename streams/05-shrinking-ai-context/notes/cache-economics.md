# Cache economics: append-only history versus shortening or rewriting

Helper: cache-economics. Claims are saved in `streams/05-shrinking-ai-context/claims/cache-economics.jsonl` (IDs 05-cache-economics-01 to -30).

## Premise check
The brief says 2609.35540 shows append-only is cheaper than rewriting each step. It does not. That paper (Continuous Context Management) rewrites memory every turn, and it reports that caching reverses the cost gain for some models: Opus $0.831 full history against $1.087 CCM, Kimi K3 $0.302 against $0.622, Sonnet $0.468 against $0.472 (claim 01). CCM was cheaper only for GLM-5, which had no caching ($0.515 against $0.124). Its own text says prefix caching "can substantially reduce the cost of full-history prompting despite its greater token usage". Treat the premise as reversed for cached APIs.

## What exists
- Prices (Anthropic docs, fetched): cache write 1.25x base (5-minute) or 2x (1-hour); cache read 0.1x, "0.05x" for Opus 5.6/5.5 and Sonnet 5.6/5.5, "0.025x" for Fable and Mythos 5.2/5.1 (claim 09). The brief's "2-5%" holds only for those newer models; the standard multiplier is 10%.
- Rules (Anthropic docs): cache matches are exact, from tools to system to messages; "Changes at each level invalidate that level and all subsequent levels" (claims 10, 11). Default lifetime 5 minutes, measured from request start (claim 13). Lookback window of 20 blocks (claim 27).
- Context editing clears tool results and invalidates the prefix; the docs advise clearing enough to justify the write, via `clear_at_least` (claim 14). The client keeps the full history (claim 16). Keeping thinking blocks preserves the cache (claim 28).

## What works, and when
- Caching the stable prefix wins by a wide margin. Sonnet 4.5 on a 500-session benchmark: cost down 77.8 to 78.5% (2601.06007, claim 16). System-prompt-only caching did about as well as full-context caching.
- Break-even (2607.15516, claim 21): hit rate needed for a cache write to pay is (alpha - 1/r)/(alpha - beta). On Sonnet 4.6 pricing this is 0.65 at r=2, 0.94 at r=6. The measured hit-rate plateau was about 0.89 (claim 19). This compares cache-only against compression, not append-only against rewrite, so it is a proxy.
- Compaction pays when rare and large. CliffCompaction: uncached re-prefill costs about 5 to 6 times cached input; compaction happens only occasionally (2609.26779, claim 30). A harness model gives net saving S = cache-read savings minus write and output cost minus extra turns (2611.12122, claim 29).

## What does not
- Rewriting every turn with caching (2609.35540; claims 01-03).
- Keep-alive pings: 6.5 times the rewrite cost they prevented; a 1-hour TTL on interactive threads raised write spend 31% (2612.25352, claims 25 and 23-24).
- Pruning old tool calls breaks cached representations (2601.06007, section 5.2, claim 18).

## Surprises
Cache writes were 9.3% of tokens but 54 to 68% of spend in one production trace (2612.25352, claim 23). Most of that was warm rewrites within the TTL (59%); compaction that shrank the prompt by over 30% was only 1% of write spend (claim 24). So the expensive thing is unnecessary invalidation, not compaction itself. A hit-rate dashboard hides this.

## Still open
- No paper compares append-only against rewrite at matched success, on one model, with billed cached prices. 2609.35540 is closest, and it reports lower success for rewriting.
- 2612.32538 (LedgerGate) cuts input tokens 39.7% for Opus but cuts authorized completions from 24 to 8. It models no cache, so its savings are raw input counts (claims 04-05).
- 2612.14381 (CARTA): 36% fewer tokens, resolution 71.7% against 72.6%, on 106 continuations. Small, self-hosted, no billed prices (claims 07-08).
- 2612.25827 (Reprise): self-hosted KV reuse, no prices. Hit rates 67.8% and 71.0% (claim 06).
- 2611.06876 (SpecCompact) is about compaction latency, not cost.

## Sources not opened
- TokenPilot, arXiv 2606.17016: reports cost $8.31 to $4.35 (search excerpt only).
- Beyond Compaction, arXiv 2606.11213: says in-place eviction is worse on cache economics (search excerpt only).
- CADOC, arXiv 2609.37012; Rent or Flush (Zenodo 23170766); Break Later or Never (Research Square rs-11684582).

Our reading: for cached APIs, the cost question is about avoiding prefix changes, not about history length. Append-only is cheap when the prefix stays byte-stable; a rewrite is cheap only when it is rare and removes a lot.
