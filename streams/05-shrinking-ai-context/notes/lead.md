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

## F7, after reader-format (needs a second helper to open the same claims)
- "Prose first, format after" is NOT shown as a general rule. Haiku 4.5's 80.7 v 52.5 came from a 1,774-character schema with a 2,048-token cap, 49% cut off; at 8,192 JSON gets 84.0 (01, 02). Light schema with reasoning before answer: 90.3 v 86.0 free (03).
- 86.51 v 23.44 = Claude 3 Haiku in 2408.02442, with 60% parse errors (07, 08). Correction to the plan.
- Open 3B-32B models do lose; second call recovers it at about 2x tokens (11). GPT-4o-mini lost 28 points without cut-off (04), so the cap is not the whole story.
- Leaning verdict F7: `change` to small schema, reasoning field first, generous cap; test on Haiku 5.5 / Flash.

## F3, F4, F6, F8, after reader-compaction (claims 05-reader-compaction-01 to 12)
- 16.0 v 79.1% (Compact-Bench): real, but the code extractor nearly mirrors the grader, summarizers saw cut input, and the extractor was never tested on tasks. Use for recall, not for task results.
- More strings kept did not mean less task damage (05-lost-first-04). Task damage 1-14 of 22 repairs.
- "Numbers 4%, commands/errors 0%" is 2611.39334: rare strings, one firm, vendor author. Attribute correctly.
- Search the record: 81-94% recall; rule +5 to +47 points, three of six intervals reach zero; "89% skipped" not found in any table (check the text). No task completed in that study.
- Append-only beats per-step rewriting for 3 of 4 models; cheaper only with caching (uncached GLM-5: rewriting 4x cheaper). Occasional threshold compaction was NOT compared, so CCM doesn't settle F4.
- RESOLVED by opening 2611.39334: "no search on 48-89% of gist questions" is in the Findings text, about summary-equipped agents on GIST questions only. Section 5.8: "The agent with no summary searched every time". So the summary itself seems to stop the searching. Pointer-only handoff scored at least level with a summary. Important for F8/F4: hand over a pointer, not a summary (vendor author, recall questions only).

## Code as action, after code-action scout (claims 05-code-action-*)
- Not a general saver. Vendor headlines (98.7% Anthropic, 99.9% Cloudflare) = one workflow / tool definitions only (04, 06).
- Independent: helped 11 of 14 models but some fell 20-27 points from "\n" escaping bugs (09, 10); six-pitfalls paper: +101% cost per SOLVED task on one suite, cheaper on another (12, 14). Code wins on large results, native calls on dependent chains (20, one model).
- Leaning: use code when results are large and only a part is needed; otherwise native calls. Always count cost per solved task. 12 and 14 need a second opener before they carry a verdict.
- Size decides code v native calls: 5 items = +21-38% cost, long tasks = -58% cost (Pydantic, vendor, 15, 16); 2-4 small independent results: native (21); results too big for context: code (20, 22). Haiku 4.5: dearer and less reliable with code (12), and Anthropic docs say it lacks programmatic calling (24); Haiku 5.5 unchecked.

## Y2, after whisper scout (claims 05-whisper-*)
- WHISPER = arXiv 2510.10528, ACL 2026. Real. The "3x" is one easy set (GSM8K, Qwen3-14B 1568 -> 440 tokens, 96.1 v 95.9; 01). Average over four maths sets: 37% cut; only 22% on the R1 distill (07). Plain "Be concise." gives 12% (03).
- Claude 3.7 -46%, Gemini 2.5 -50% on MATH-500, but no accuracy given in text (08). Maths only, one team, no replication.
- The best endings cite made-up-looking studies (06, 19): feeding a model false evidence. 
- Leaning verdict Y2: `drop` for the plan; the effort setting is the supported way to do the same. Correct "2 to 3 times" in the plan. Confirm with short-reasoning scout.

## Memory systems, after memory-systems scout (claims 05-memory-systems-*)
- Full text beats memory layers whenever it fits: LoCoMo 79.9% full v 60.7 vector, 52.1 Graphiti, 45.8 Mem0 (20; not peer reviewed). Mem0's OWN paper: full 72.9 v Mem0 66.9 (08).
- Plain keyword search (BM25) 41.5 = full context 42.2 >> MemGPT 28.3, Zep 24.0, Mem0 21.1 (14, 15; GPT-4o-mini, old model).
- For memory: tokens (26,751 v 681) and cost from about 10 turns (07). OUR POINT: with cached input at 2-5% of fresh that break-even moves out; check whether 07 priced caching.
- Leaning: do not build a memory layer. Keep the full record, pass it whole if it fits, plain search if not.
- Open: no full-context baseline on histories too big to fit.
- Checked: 07 DID price caching, at a 90% discount. At today's 95 to 97.5% discount the break-even of ~10 turns moves later (rerun in our model, don't assert). Counter-evidence: BEAM (17), 100K to 10M tokens, weaker models: a memory framework by its own authors beats full context and RAG, more so with length. So "no memory layer" is limited to records that fit; strong models close the gap (10: Opus 5.5 95 v 95, one conversation only). ZenBrain (16) close to full context at 1/110 of answer tokens, self-test.

## F5, after short-reasoning scout (claims 05-short-reasoning-*)
- Chain of draft: 91.4% at 40 tokens v 95.8% at 190 WITH examples; without examples 65.5 v 90.4; small models lose 15-20 points (01-03). On software only down to 55% of tokens, not 7.6% (07). So "7.6%" is a best case.
- Hard caps cut answers off: the loss is from not finishing, not from thinking less (26, 31). Same mechanism as F7 (cap 2,048 -> 49% cut off). Two independent lines agree: effort setting yes, tight max_tokens no.
- Anthropic: budget is a target, max_tokens is the hard limit; Haiku 5.5 at low effort skips searches and checks (check which of 14/15/22/30 says so). Matters for cheap workers: low effort may cause false "not found".
- No Claude 5 effort-against-accuracy figures from Anthropic. Test needed.
- Y2 leaning `drop` confirmed.

## Stock-take, 23 Dec 22:50 UTC (after the usage limit)
- Dead scouts left ~220 claims; not resumed, coverage is enough except F3. Wave 2: digger worker-reports-2, readers bills, rules-lost, shorthand, fixed-and-code, long-sessions. Then draft, skeptic.
- CORRECTION from cache-economics: 2609.35540 full history v rewriting with caching: Opus $0.831 v 1.087, Kimi 0.302 v 0.622, Sonnet 0.468 v 0.472 (a tie), GLM-5 uncached 0.515 v 0.124.
- Cached read 2.5% (Fable) or 5% (Opus/Sonnet 5.6) of fresh is for the newest models only; 10% elsewhere.
- C1: most evidence says tokens are not money: Claude Code tool-output compression -38.4% tokens, +6.8% bill (masking 25); Mask-5 +608% uncached prefill (20); telegraphic input +12% cost, shorter output 1.7x saving (notation 19). But tool-result clearing 0.71x bill, success near full (13). Only 1% of cache-write spend came from big compactions (cache-econ 25).
- F4: compaction damages: 5-64% of 22 repairs; 56.7% accuracy after one (repeat 15); but GPT-5.4 flat after 16+ (13), SelfCompact +5 to 18 (18). Depends on model and on what is dropped.
- F8 rules: 17% of side constraints survive (lost-first 14); 53 -> 10% over 5 rounds (repeat 01); violation 0% if rule survived, 38% if dropped (negatives 06). => rules outside history, word for word.
- F6: self-managed context works on Opus 5.5 (-34% at equal success), not on Sonnet 5.5/Haiku 5.5 (notes-state 01-03). State kept by code beats state shown as text (0.98 v 0.55, 12). Memory: raw record beats extracted facts (full-record 31, notes-state 10); updated facts are where a structured store wins (notes-state 17).
- P1: format makes no aggregate accuracy difference (9,649 runs, p=0.48; notation 08); TOON's grep tax (07). Fixed load: 32K first call v 600-token task (fixed-load 01). Soft prompts need open weights: drop.

## Wave 2 folded in, 23 Dec 22:55 UTC
- All five readers and the digger done. Wording softened: C1 "often saves less than the token count suggests, and can cost more"; code-as-action not a general saver; format/notation "don't adopt by default".
- Verdicts for the draft: C1 change, F3 change, F4 change, F5 keep (level: test), F6 change, F7 change, F8 keep, P1 keep, Y2 drop.
- DON'T say 17% or 53->10% is what happens to a person's rules: 17% is a mean over 24 setups incl. truncation, 53->10% was config files halved five times. Real Claude Code sessions kept about 81% of user constraints (2610.31778).
- No direct test found of: quote reports v summaries, long session v fresh plus handoff on the same tasks, effort v accuracy on Claude 5 models.
- carry_or_fetch.py added: 1 freshly fetched token costs the same as 40 (Fable), 20 (Opus, Sonnet), 10 (Haiku), 50 (DeepSeek) cached ones.
- Next: report.md, skeptic, fix, claim check, done, closing message.

## After skeptic-cost, 23:00 UTC
- Fixing: sizes to shorten at now given as whole prompt; growth and flat curve shown; 2612.05657 found 100.8k compaction dearer than 167k in Claude Code (1.70x, small) => keep the default. 10x document cut replaced by 3x ($0.28). 3x is not "safe" (multi-hop -18%). Carry limit 20-35k for ten questions. Codex -12.5% dropped (compressed nothing there).
- New protocol step 6: second reading with sample.py report 05 and checkers, after both skeptics' fixes.
