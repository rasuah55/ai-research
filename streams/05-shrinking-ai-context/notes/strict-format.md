# Stream 05 notes: does strict output format hurt accuracy? (helper strict-format)

Claims are in streams/05-shrinking-ai-context/claims/strict-format.jsonl (IDs 05-strict-format-01 to -27, all quote-checked).

## What exists
- 2408.02442 (Let Me Speak Freely, EMNLP 2024 Industry): old models (GPT-3.5, GPT-4o-mini, Claude 3 Haiku, Gemini 1.5 Flash, Llama 3 8B). Reasoning drops under JSON-Schema, sharpest on Claude 3 Haiku (GSM8K JSON+schema 23.44 vs 86.99 free JSON, Table 1). Its own gpt-4o-mini table is mixed: JSON-Schema is below NL on GSM8K and Shuffle Object, above it only on Last Letter (01).
- 2604.03616 (The Format Tax, 2026): six open-weight models lose 2 to 25 points under format prompts (Table 3). The authors say the prompt causes most of it, not the decoder (04, 05). Two-pass reformatting recovers most of it (06); thinking recovers more but hurts 15% of cases (07). Closed models look flat (claude-haiku-4.5 +1.2) but gpt-5-nano is -5.2, and gpt-5.4-nano with constrained decoding hits -59.4 on one XML cell (08).
- 2610.12056 (Structure Tax, AACL 2026): the main effect is field order. Answer-first JSON on GSM8K gives GPT-4o 55.3 vs 95.6 reasoning-first (16); small models fall to 11 to 31 (17). Sonnet 4.5 is the exception (18). Schema violations were zero, so the loss is in the answers (see its A.3).
- 2601.07525 (In-Writing, 2026): reason freely, then constrain after a trigger token. Premature triggering costs over 30% on GSM8K (13), and eos-only trigger gives 100% validity (14).

## Rebuttals
- The .txt blog (dottxt, a structured-generation vendor) reran three tasks on Llama-3-8B-Instruct and found structured output at or above NL (10). It says the original prompts were not comparable (11). Its parser test shows the paper's AI-parser score of 0.57 against 0.35 for a strict regex (12). Caveat: vendor blog, one model.
- 2509.21791 (causal inference, 2025): no causal effect in 43 of 48 GPT-4o scenarios (21). Reasoning models were more resilient (22).

## Constrained decoding and compliance
- 2604.25359 (SOB, 2026): every one of 21 models passed JSON at over 84%, but none beat 80.4% value accuracy (24). Schema-constrained decoding changed value accuracy by -0.007 to +0.033, n=115 audio (25). GPT-5.4 JSON pass fell with schema (26).
- Format Tax: GCD raised validity 55.7% to 92.2% without raising accuracy (05).

## What surprised me
Valid output is not correct output. The rebuttal and the causal paper both say the big gaps often come from prompts, parsers, or key order, not the format.

## Still open
- No DeepSeek result in the sources; the Format Tax open-weight set has no DeepSeek model. A third-party DEV post reports thinking plus strict schema corrupting integers on deepseek-v4-flash (not opened, single small test).
- Haiku: Capacity (2606.09410, another reader's paper) reports Haiku -36.2 pp on MATH-Hard under JSON, mostly truncation (23). Haiku 4.5 in Format Tax shows no tax. These are different Haiku versions.
- Not opened: 2501.10868 (JSONSchemaBench), 2405.21047 (Grammar-Aligned Decoding), 2512.23712 (STED), 2609.23742 (small-model constrained decoding, 2026).
- Our reading: a cheap worker writing reasoning first inside JSON (R,A) looks safe on most models. Answer-first JSON is the one clear hazard. The extra pass is the safest fix on open models, but the Format Tax 2T cost is two calls.
