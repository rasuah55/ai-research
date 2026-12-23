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

---

# Skeptic pass: quality conclusions (skeptic-quality)

Claims added: 05-skeptic-quality-01 to -06. Line numbers are those of report.md.

## Q1. Keep the record, make searching it a rule: WEAKER THAN STATED

- The recall figures (81-94% against 22-35%) and rule gains match 2611.39334.
- L149 "a bare pointer made Haiku stay on task 13 to 16 points less" is wrong. Table 3: Haiku -16 (71 v 87), Luna -13 (79 v 92, CI -31 to 0). Accept: "made Haiku stay on task 16 points less and Luna 13".
- "The agent without one searched every time": that arm was told to retrieve, Sonnet only, first study without the standing rule (claim -05). Say so.
- "State plus a pointer": the paper's running-note variant with pointer and rule still stayed on task less than compaction (76 v 87 Haiku, CI -26 to 0). "Let code run the search" is our inference and untested; tasks were not run to the end.

## Q2. A quote is not support: WEAKER THAN STATED, two sentences WRONG

- L72 "One worker per document made 3.8% errors, against 62% when one summary covered all documents" is wrong. In 2608.24306 both are stages of the Tavily search API (verbatim snippets and Tavily Answer), not workers, and are scored by different tests (claim -01). Accept: "Model-written one-page summaries had 0.9% to 15% mistakes in two systems; a search service's all-documents answer had 62%. These are different systems, not a test of one worker per document." "Most final errors then arose in the lead": drop "then".
- L72 "single-sentence quotes attribute worse than longer passages" is wrong. 2604.01432 tests citation by chunk ID in open models, not copied quotes. Accept: "citing single sentences by number gave worse attribution than citing paragraphs (open models)".
- L39 "only 37% were fully supported" misleads. In 2609.15964 (claude-opus-5) it means supported by the quote alone; almost all cited claims were at least partly supported (99.7%), none or nearly none contradicted, and 85.1% were supported once better quotes were found in the source. Accept: "... but for only 37% did the quote alone support every detail (85% once better quotes were found in the source)".
- 7.8% of findings past a gate (2612.23195): correct; a security-testing agent with two GLM models.

## Q3. Code holds the state, small patches: WEAKER THAN STATED

- 0.38 / 0.55 / 0.98 is Qwen3-235B with thinking off. With thinking on the raw log scored 0.80 and enforcement 0.95; a wrong gate can score below raw (claim -02). Accept: "For an open model with thinking off ... With thinking on the gap was 0.80 to 0.95."
- 18,282 to 122 tokens is one case study of a rewritten strategy playbook, not job state. The same paper's ablation supports incremental updates. No direct patch-against-rewrite test on job state was found, so "Patches yes" overstates.

## Q4. Effort yes, tight cap no: STANDS, one number WRONG

- L50 "72% to 44% at 1,024 tokens" joins two models. 2507.04023 Table 11: 72.23 is Phi-4-reasoning uncapped (capped 53.48); 44.33 is Phi-4-reasoning-plus capped (uncapped 69.54) (claim -06). Accept: "one 14B open reasoning model fell from 70% to 44%".
- Missing from the decision table: changing effort mid-conversation can rebuild the cache unless per-message effort is used (claim -04).

## Q5. Reasoning field first, small form, generous cap: STANDS, one sentence WRONG

- L76 "Sonnet 4.5 went the other way": only with JSON on GSM8K (96.13 answer-first v 87.79). With XML it was 62.35 answer-first v 97.65 reasoning-first, and LogicBench JSON also favoured reasoning first (2610.12056 Table 1). Accept: "Sonnet 4.5 reversed it for JSON on one maths set".

## Q6. Rules in the system message or CLAUDE.md: WEAKER THAN STATED

- L131 and L68 treat the two as equal. Claude Code sends CLAUDE.md as a user message, as context and not enforced (claim -03). The +0 violations result (2606.22528) is for a preserved system message only. Accept: "Put them in the system prompt where possible; the main CLAUDE.md is reloaded after shortening but is sent as a user message; block what must never happen with a hook or permission rule."
- 81% (2610.31778): 44 sessions, model-extracted constraints, summary text only; 75.5% under a second judge. Accept: "summaries kept 76 to 81%".

## Q7. WHISPER drop; no format effect; no shorthand; code for large results: STANDS, three fixes

- L52 "Maths only" is wrong: 2510.10528 Table 2 also cuts tokens on GPQA-Diamond and CommonsenseQA. Accept: "Partly: QA benchmarks, older models, no independent replication". "Drop" stands.
- File format: stands (aggregate; some open models were sensitive).
- "Don't adopt shorthand" stands, but the 18% / 3% cost rise was on short single questions and says nothing about long context; say "on short questions".
- L80: "21 to 38% higher at five items" was on three of five tasks. Haiku 4.5 per solved task stands (+101% first set, +62% second; one harness).
