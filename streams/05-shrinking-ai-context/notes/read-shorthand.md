# Shorthand and token-saving formats: full-text check of three sources

Claim IDs are 05-read-shorthand-NN, written R-NN.

## CAVEWOMAN (EMNLP 2026; Adobe Research and one independent author)
Short single questions, five benchmarks, cost on four API models at May 2026 list prices. No caching, no intervals on cost.
- Dropping grammar from the question saves only 15-16 input tokens (R-13), so longer answers dominate. Cost rose on three models, fell on GPT-4o (R-14). The 12% is a mean over 20 model-benchmark pairs.
- The 1.7x output saving is measured against a prompt demanding step-by-step full sentences. Against the same prompt without that sentence it is 1.2x, and GPT-5.4 costs more (R-11). Deleting the sentence alone cut GPT-4o cost 46% (R-10).
- The "shorter output" instruction that gave 1.7x forbids function words: it is itself shorthand (R-16).
- Reasoning models lost 8-11 points under tight shared caps (R-15).
- On long summaries the style instruction did not control length; only the cap did (R-01).
- "Half of answers changed" has a high noise floor (R-12).

## Notation Matters (2605.29676; Know Center, Graz)
TOON and TRON against JSON, five open-weight 17-32B models, four tool benchmarks, token counts only.
- The headline maxima (TRON 27%, TOON 18%) are means for one model that include BFCL cells where accuracy collapsed (93 to 50 for TRON) (R-02). Our reading: the headline overstates usable savings.
- "Within 14 pp" is a mean; single cells drop over 40 points.
- TOON on MCPToolBenchPP (about 70% of tokens) saved about 30% with no clear loss for several models (R-04). This is the best case for a format.
- With few tools, totals could rise (R-03). Frontier models untested (R-05).

## BabelTele (2606.19857; university authors proposing the method)
- Invented shorthand cost Qwen readers 10.75-14.95 points (R-09); compressor-reader pair matters.
- Downstream agent uses did better: LoCoMo 62.53 against 64.81 original and 61.05 summary (R-08); multi-agent 96.6-99.7% of score at 39-44% fewer tokens, task and n unstated (R-06).
- Longer reader reasoning comes with any strong compression, summaries included (R-07).
- No prices, caching or compression-call cost.

## How far it carries
Our reading: none of the three measures cached input, so "cached input is nearly free, so the saving is in the wrong place" is our price arithmetic, not their finding. It also ignores cache writes of new material and context-window room. None tests flat tables alone, or current frontier models on long agent context.

Defensible wording: "Do not adopt shorthand or token-saving formats by default. Measured savings are small or unreliable, depend on model and task, and can raise cost. First ask for the answer without unneeded explanation, and cap length." Not defensible: "the reader writes more, parses worse" as a general law.

## Scout claims
- Right: notation-02 numbers (mechanism is the authors' reading, not measured; no-think is listed as non-reasoning in their Table 2).
- Soften: 01 (means hide cells from -60% to +21%), 03 (the Mistral 89 to 53 example is input-only, not full compression), 17, 19 (baseline), 20 (noise floor).
- Wrong in part: 15 (cross-model scored higher in Table 3), 16 ("about half" is not stated for Table 2; Gemini compresses far harder, over 95% on LongBench).
