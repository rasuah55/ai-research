# Stream 08, helper effort-caps: how to limit a strong model's output

Claims are in `streams/08-strong-brain-cheap-workers/claims/effort-caps.jsonl` (37 entries, IDs 08-effort-caps-01 to 37; one duplicate was already saved by another helper as 08-prices-scores-37).

## What exists
- Claude-specific effort numbers are almost all from Artificial Analysis (AA) and Anthropic launch posts, not peer-reviewed work. AA gives Intelligence Index scores and output tokens for every effort level of Opus 5.6 and Fable 5.2. AA-Briefcase gives Elo and cost per task for Opus 5 at five levels.
- Academic work is on open models or Claude 3.5/3.7 and is mostly about caps, budget forcing and concise prompts.
- No paper found that measures Opus 5.6, Fable 5.2 or Sonnet 5.6 at all levels on a fixed task set with dollars.

## What works
- Effort is the main Claude control. Opus 5.6 (AA): 65 at max, 62 xhigh, 61 high, 59 medium, 59 low. Output tokens per task: 199k, 68.2k, 44.8k, 34.4k, 30.9k (claims 19, 20).
- Opus 5 (AA-Briefcase): high 1606 Elo at $10.41 per task, versus max 1720 at $17.79. High beats Fable 5 (1574, $22.30) (claim 27).
- Opus 5.6 at low (59, $1.42) beat Opus 5.5 at max (55, $12.22) (claim 21). Opus 5.6 at low (59) also sat above Sonnet 5.6 at high (54, $1.40), a matched-cost pair (saved by another helper as 08-prices-scores-37).
- Naive laddering (lowest effort, escalate after a failed check) matched fixed top effort in 2610.34491, with lower median cost when user waiting time was counted (claim 09). This needs a checker.

## What does not work, and when
- Low effort loses on some agentic tasks. Sonnet 5 on Terminal-Bench 2.1: none 75.3%, low 57.3%, medium 64.0%, xhigh 75.3% (claim 05). On AIME, Sonnet 5 at low (72.3%) is below none (79.7%) (claim 06).
- Caps cut accuracy below a threshold only. For s1-32B, a 2,000-token cap cost 10.8 points, 4,000 cost 2.8, 8,000 and 16,000 cost nothing (claims 10, 12). Forced "Wait" extensions add about 1 point and raise tokens 41 to 103 percent (claim 11).
- A concise-answer prompt helped MMLU-Pro at 512 tokens (+3.8, Qwen3-14B) and was uncertain at 2,048 (claim 13). Giskard reported short-answer prompts lowering factual accuracy on Claude 3.7 Sonnet (claim 32). One 2026 single-author preprint claims +26 points from brevity, but the figure seems tied to a selected 7.7% subset (claim 33). Our reading: the brevity prompt is unreliable for facts and untested on current Claude.
- Anthropic's own docs say effort is "not a strict token budget" (claim 01), and on Opus 5 "changing effort does not reliably shorten responses" (claim 02). Length must be set by prompt.
- Task budgets are advisory; max_tokens is the only hard cap and truncates (claim 34). Max_tokens counts thinking (claim 35).

## Surprises
- Higher effort often costs far more with no gain: up to 42x the lowest-effort cost on tasks solved at all levels (claim 08).
- Sonnet 5 at xhigh drops from 79.5% to 50.0% on SWE-Bench Pro when git history is removed (claim 07). That is a leak issue, not an effort cost.

## Still open
- Dollar cost per task at each effort level for Opus 5.6 (only max $11.56 is on AA's page) and Fable 5.2 (only max $32.63). Third-party blogs give other numbers that conflict (Officechai: Opus 5.6 xhigh $3.12, Fable 5.2 xhigh $14.19); not used.
- Whether a Claude model at low plus a verifier beats a cheap model working alone at the same cost.
- Any controlled study of Claude effort on long agent tasks with dollars.

## Promising sources not opened
- Zenodo "Reasoning Efficiency Frontier": https://zenodo.org/records/22237112/files/Reasoning_Efficiency_Frontier.pdf
- Budget boundary effects: https://arxiv.org/pdf/2609.38699
- Budget internalization: https://arxiv.org/pdf/2611.26172
- AA Opus 5 medium page: https://artificialanalysis.ai/models/claude-opus-5-medium
- Cornford and Cross, Fable 5.2 effort by cost (secondary): https://cornfordandcross.com/digital-ai-art/how-to-compare-claude-fable-5-2-effort-levels-by-cost/
