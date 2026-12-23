# Skeptic pass: cost conclusions (skeptic-cost)

Claims added: 05-skeptic-cost-01 to -05. Sensitivity figures below were worked out by calling the functions in analysis/context_cost.py with changed inputs (derived).
Prices in the script match the vendor pricing and caching pages (fetched 23 Dec 2026). DeepSeek prices were not checked. The `best` formula is correct for its stated model.

## 1. Cutting tokens can save little or cost more: HOLDS, with three sentences to fix

- "The same kind of tool cost 48% more on Claude Code and 12.5% less on Codex." Misleading. On Codex the proxy compressed zero tokens and cost was reconstructed (read-bills-06), so it says nothing about cutting tokens. Delete it, or add "though on Codex it compressed nothing, so the saving was not from compression".
- "Squeezing tool output ... removed 38% of its tokens, and the bill rose 6.8%." True, but 38% is of raw tool-output tokens, about 1.3% of total cost, in runs of about 4.5 turns, with the authors' own build. Accept: "In short Claude Code runs, one build removed 38% of tool-output tokens, only about 1% of the bill, and the bill rose 6.8%."
- "Rewriting the history at every step cost 31% more on Opus 4.6." Estimated cost; about equal on Sonnet 4.6; success also fell. Accept: "cost about the same on Sonnet 4.6 and an estimated 31% more on Opus 4.6, with lower success on both".

## 2. One append-only session, shortened rarely at about 100k/130k: sizes BROKEN as advice; "one session" holds

- Against: 2612.05657 (Claude Code, Opus 5.5, 15 TB4 tasks): compacting at 100.8K instead of 167K cost 1.70x [1.20, 2.19] and success was 53% against 67% (not significant); 13 of 15 tasks cost more at both lower thresholds; never compacting (1M window) cost 0.94x with no detectable difference. The report cites this paper for something else. Limits: small; cost gap fails Holm correction.
- Other direction: in 2610.34425 Opus 5.5 managing itself cut at a median 72k and cost 0.57x of full history on mixed sessions. 2611.05306 finds compaction helps Opus 4.5 at far smaller sizes. So a fixed automatic threshold and a model-chosen cut are different things.
- Unit error: the table sizes exclude the 20,000 fixed tokens (script: "tokens on top of a 20,000 fixed front"). Opus 98k is a 118k prompt, Fable 133k is 153k. Haiku "10,000 reopened" 89k is a 109k prompt, over the price cliff the next line says never to cross.
- Hidden assumption: 3,000 tokens added per call. Opus optimum is 61k at 1,000 and 170k at 10,000. 10,000 thinking tokens per summary gives 127k. A 1-hour cache (Claude Code's subscription default) gives 103k, so lifetime does not flip it. The curve is flat: Opus cost per call at 70k, 100k, 150k history is within about 8%.
- Accept: "Keep connected work in one session and don't edit earlier text. Our sum puts the cheapest history size (not counting 20,000 fixed tokens) near 100,000 on Opus, but it depends on how fast the session grows (60,000 to 170,000) and the curve is flat. One small Claude Code test found automatic shortening at 100,000 cost more than at 167,000, so keep the default unless our logs say otherwise. On Haiku keep the whole prompt under 100,000."

## 3. Our sums

- "For 40 steps, one Opus session costs about $0.63; 40 fresh calls ... $3.16." WRONG as worded. Both figures leave out new text and answers; $0.63 is only re-reading. Adding just the cache writes of new text gives about $1.23 against $3.76 (3x, not 5x), output still left out. It also assumes a fresh start at every model request, not every task. Accept: "Carrying history over 40 requests costs about $0.63; restarting at every request with a 3,000-token model-written handoff costs $3.16 in its place (new text and answers, paid in both, left out)."
- "carrying the whole record is cheaper up to about 120,000, 60,000 and 30,000 tokens." SOFTEN. That is for a record already cached. The script's own output, counting the one storing write over 10 questions, gives 20,000, 18,000, 14,000 (that column is not in the report). It also leaves out the extra request a fetch needs, which pushes the other way (with a 20,000 fixed front and 200 output tokens, Opus about 34,000 over 10 questions, 115,000 already cached; derived). Accept: "about 20,000 to 35,000 tokens for ten questions on Fable or Opus, and over 100,000 only if the record is already cached and many questions follow".
- "takes the cost over 30 calls from $0.80 to $0.09." Assumes a 10x cut; the report calls about 3x safe. At 3x it is $0.28 (derived). Use that or say "a 10x cut, which we have no evidence is safe".
- "Cutting it once it is cached saves about a cent." Right for Fable only (Opus 14 cents). Say "on Fable".

## 4. No memory layer while the record fits; BM25 or plain search beyond: first half HOLDS, second SOFTEN

- Narva: the 19-point gap is over plain vector search, not a memory product (products trail by 28 and 34); conversations were at most 31k tokens; search got 681 tokens against 26,751. "beat three memory methods by 19 points or more" is literally true but one of the three is the plain search recommended beyond the window.
- Beyond the window nothing shows plain search is best: BEAM favours a memory system (own authors), MERIT shows embedding retrieval failing on updated facts.
- Accept: "Don't build a memory layer while the record fits (tested up to about 100,000 tokens). Beyond that, start with plain search and keep current values for facts that change; which wins there is not settled."

## 5. Passage selection, about 3x is safe: BROKEN as "safe"

- "Word-deleting tools held at 3x" (C1 row): held on one benchmark in the authors' own paper. Our own claim prompt-compression-03: LLMLingua at about 2.7x lost about 36% relative accuracy on multi-step GSM8K (independent).
- Passage selection at 3x: the evidence is one reranker with Gemma-2-9B: fine on HotpotQA, TriviaQA, NQ; 2WikiQA fell 29.1 to 23.8 (prompt-compression-16). 2606.06758 also finds full context beat retrieved inputs on multi-hop, small models.
- Accept: decision table "about 3x was near-lossless on three of four QA sets and lost 18% on a multi-hop one; not tested on current models". C1 row: "Word-deleting tools held at 3x in their authors' test but lost about a third at 2.7x in an independent maths test."
