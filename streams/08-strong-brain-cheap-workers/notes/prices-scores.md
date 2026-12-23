# Stream 08, helper prices-scores: prices, data terms, scores per task

Claims are saved as 08-prices-scores-01 to -40 (`python3 tools/claim.py list 08 --helper prices-scores`).

## What exists

- Anthropic list prices (pricing page, Haiku launch page, Opus/Sonnet 5.6 launch page). All four models match the known figures: Haiku 5.5 $0.10/$0.50 up to 100k prompt tokens and $0.50/$2.50 above; Sonnet 5.6 $2/$10; Opus 5.6 $4/$20; Fable 5.2 $8/$40. Batch is 50% off (Haiku 5.5 $0.05/$0.25 up to 100k). Cache hits: Opus 5.6 and Sonnet 5.6 0.05x base ($0.20 and $0.10), Fable 5.2 0.025x ($0.20), Haiku 5.5 $0.01 ($0.05 above 100k).
- Artificial Analysis (AA) model pages and launch articles, which give Intelligence Index scores and cost per task.
- DeepSeek pricing, privacy policy and Open Platform terms (cdn.deepseek.com).

## What works, what does not

- Scores and cost per task on one yardstick, at Max effort, from one AA snapshot: Haiku 5.5 34 at $2.28; Sonnet 5.6 59 at $7.89; Opus 5.6 65 at $11.56; Fable 5.2 62 at $32.63; DeepSeek V4.1 Flash 1214 38 at $0.97 (claims 09, 12-18; claim 12 is a composite, so its Sonnet and Fable numbers come from claims 13, 16 and 17).
- Effort matters more than model choice for Opus. Opus 5.6 at xhigh gives Fable 5.2 (max) level intelligence at $3.35 against $32.63 per task; Opus 5.6 at low scores 4 points above Opus 5.5 (max) at $1.42 against $12.22 (claims 35-36). Sonnet 5.6 at high scores 54 for $1.40 (claim 37). These are AA's figures, not ours.
- Vendor and AA tables do not give a Haiku 5.5 score at each effort level in the text I could read. AA's Oct article gives high = 38 with ~55k tokens (claim 40).

## What surprised us

- Haiku 5.5's AA score is 43 in the launch article (7 Oct 2026) and 34 on the cached model page. The model page is later and uses index v5.1. The token count also changed: ~162k at max in the article vs 281k on the page. The cause is not stated. Do not mix the two.
- The AA cost figure for Haiku 5.5 leaves out the over-100k step-up, which AA says it does not yet model (claim 10). Our reading: the $2.28 is a floor for workloads with long prompts.
- DeepSeek's AA cost uses $0.30/$1.20, which is DeepSeek's peak list price. Off-peak is half. Our reading: at off-peak the same run would cost about $0.49 (derived, not in a source).
- DeepSeek's terms let users train other models on outputs, including distillation (claim 25). DeepSeek's privacy policy says it stores personal data in the PRC (claim 22) and lists training as a purpose (claim 23). Its privacy policy does not cover end-user data in developer apps (claim 24). I found no API-specific retention period or no-training promise. Secondary reviews say the same (search only, not opened).
- Anthropic's Opus 5.6 page says ZDR is available to enterprise customers and that self-serve accounts keep data 30 days (claim 32). This was not stated for Haiku or Sonnet.

## Still open

- Haiku 5.5 cost per task at each effort level, with tiered pricing applied. AA said it was working on this.
- Whether DeepSeek's API has a region option or no-training commitment. Their help pages were not opened.
- The AA DeepSeek V4.1 Flash non-reasoning page (score 25 and cheapest per task, from a search snippet only). The page I opened was the September snapshot (deepseek-v4-1-flash-0910), which has no index score.
- Launch claims for Haiku 5.5 being measured at max effort are not in the Anthropic page text. I did not confirm them.

## Sources not opened

- https://www.anthropic.com/news/claude-haiku-5-5 (alternate URL, not fetched; the page was at https://www.anthropic.com/claude-haiku-5-5)
- https://artificialanalysis.ai/models/comparisons/claude-sonnet-5-6-vs-claude-haiku-5-5 (AA comparison page)
- https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html (consumer terms, not API)
- https://www.developersdigest.tech/models/data-retention/deepseek (secondary)
