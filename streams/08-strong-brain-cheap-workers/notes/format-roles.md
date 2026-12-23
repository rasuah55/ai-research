# Stream 08, format-roles: prose-first or strict JSON, and fixed roles

Claims saved as 08-format-roles-01 to -28 (claims folder of stream 08).

## What exists
- Fan 2606.09410 (single author, June 2026): the Haiku 4.5 gap is real on MATH-Hard. Prose control 80.7%, prompt-only JSON 52.5%, CoT 88.7% (claims 01, 02). Sonnet 4.6 shows no gap (claim 03). Opus 4.7 with extended thinking narrowed the AIME JSON gap from -5.3 to -2.3 points, not significant at n=133 (claim 04).
- Format Tax 2604.03616: the gap is mostly paid at the prompt. Decoupling (two-turn, or thinking) recovers most of it on open-weight models (claim 06). Claude Haiku 4.5 via native structured output shows about zero tax on GPQA, MATH-500 and ZebraLogic (claim 05). Thinking token counts track difficulty, not format (r=0.72) (claim 07).
- Let Me Speak Freely 2408.02442 (2024, older models): a schema with 'reply in JSON' costs little, but a rigid schema dropped Claude 3 Haiku to 23.4% on GSM8K (claim 09). GPT-3.5 JSON mode put the answer key first in 100% of responses (claim 11).
- Structure Tax 2610.12056: field order matters more than format. GPT-4o GSM8K 88.8 free vs 55.3 answer-first JSON vs 95.6 reasoning-first JSON. Claude Sonnet 4.5 answer-first JSON scored 96.1 (claims 20, 21).
- Deco-G 2510.03595: Qwen3-8B prompt-only JSON 61.4 vs NL 90.5 on GSM8K (claim 19).
- Constraint Tax 2605.26128 (sub-3B models): hard answer-only schema cut accuracy 19.7 to 11.0 while wrong-but-valid outputs rose to 88.9%. Delayed constraint (reason free, then package) gave 40.7% (claims 15, 16).

## Thinking before JSON
- SemEval 2606.15770: DeepSeek-V3.2 and Grok-4-Fast, both emitting JSON with a reasoning field, scored higher in reasoning mode in all 8 prompt pairs (Grok few-shot 0.515 vs 0.407) (claim 22). Qwen3-32B hard-fallback fell from 38% to 0-1% with thinking (claim 23). Confounded by model variant; N=308.
- DeepSeek's docs say invalid JSON is returned as spaces, so content can look empty with finish_reason stop (claim 24). A vLLM issue reports JSON landing in the reasoning field with thinking on for DeepSeek V3.2 (WebFetch summary only, not saved as a claim, GitHub blocked here).

## Fixed roles
- Dochkina 2603.28990: the 'capability threshold' rests on two models, N=8 each. Sonnet free-form gain +3.5%; GLM-5 -9.6% (claim 12). In fixed-role topologies, cheap GPT-4.1-mini and DeepSeek v3.2 scored near the top (claim 13).
- Persona work (Wharton 2512.05858): expert personas did not reliably improve GPQA or MMLU-Pro accuracy, including for GPT-4o-mini (claim 25). PRISM 2603.18507 says personas help format-following, safety and preference, and hurt MMLU (claim 26).

## Surprises
- The Haiku gap in Fan and the zero gap in Format Tax conflict. Likely cause (our reading): Fan used prompt-only JSON with a 2048-token cap (49% truncation), Format Tax used native schema endpoints.
- Fan's Haiku CoT is 88.7 in Table 1 and 89.0 in Table 4.

## Still open
- No source found that tests Haiku 5.5, GPT-5 mini or DeepSeek Flash with thinking on against JSON under the same prompt. The search returned nothing for the 'thinking plus JSON' query beyond SemEval.
- Fan's Haiku number has not been replicated on native structured output.

## Not opened
- OpenAI structured outputs post (openai.com/index/introducing-structured-outputs-in-the-api/): vendor reports 100% schema following; not saved as a claim.
- Pydantic structured-output benchmark (pydantic.dev/models/list/claude-haiku-5.5/structured_output/): listed Haiku 5.5 at 60% on tool calling; not opened.
- 2605.29420 (When Does Persona Prompting Actually Help?), 2607.18476 (Structured Output Collapses Answer Diversity).
