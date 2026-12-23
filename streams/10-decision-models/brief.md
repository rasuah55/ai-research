# 10. Decision models and cheap scoring

Plan sections to read (private kit, `plan.md`): Part 2 sections 6, 7C, 8, 9 and 10.

## Your questions (idea codes D1 to D7, P4)
Decision models return scores or yes/no probabilities and write no text.
1. **D1: the market as it stands on 23 Dec 2026.** For each of these: does it exist, exact name, maker, open or closed, price, input limits, rate limits, what it returns, terms, whether inputs are logged or used for training, any free tier and its catch, and independent results. OpenAI Decisions API; Gemini Decision 1 and 2; Jev 1.16; Liquid d1.2; Perplexity Decider V1.3; Nemotron 3.5 Decision 8B; Microsoft Decision-1; H2O Lightning 4B; and any others you find. Read vendor pages and model cards directly. Mark anything seen only in a news or search summary as reported. The person has been burned by wrong names and prices, so have a second agent re-open every price and term.
2. **How good and how well calibrated are they?** When one says 0.9, is it right 90% of the time? On whose test? Do they beat a normal cheap model asked for one word with its token probabilities read out?
3. **D7: against older cheap tools** at matched cost: re-rankers, embedding similarity, small fine-tuned classifiers, plain keyword rules, a one-token answer from DeepSeek Flash, Haiku or a small open model run at home.
4. **D3: checklist grading.** A strong model writes 20 to 30 yes/no questions once and a cheap scorer grades every worker output, sending unsure ones back up. What is known about checklist and rubric grading: agreement with people, what kinds of question work, how many, how it is gamed?
5. **D2 and P4: picking skills by scores.** What the evidence says for scoring each skill, and which rule to use when several scorers must agree. The plan's z-score rule was found unstable. Look at rank fusion, Dawid and Skene, opinion pools, item response theory, weak supervision, and conformal or selective prediction (answer only when sure enough, with a guarantee).
6. **D4 "worth reading?" filter for regular news and research scans, D5 tagging a large set of items against a fixed list of tags, D6 several decision models kept where they agree most strongly.** For each: has it been done, what works, what would it cost, what accuracy is realistic, and how would the person check it with little effort?

## Start from (open these first, then go wider)
2610.14912; 2611.22949; 2611.38951; 2610.03935; 2610.33775; 2611.32368; 2611.20191; vendor documentation and model cards on Hugging Face; the OpenRouter models API at https://openrouter.ai/api/v1/models (works from here) for live prices; Artificial Analysis for independent scores; the classic Dawid and Skene paper; conformal prediction reviews; Guo et al. on calibration of modern neural networks and newer work on calibration of language models.

## Special outputs
In the report: (a) a checked table of decision models: name, maker, price, limits, data terms, returns, independent score, checked on which page; (b) one decided pick for each of D2, D3, D4 and D5, with the cheaper old tool named where it is good enough, and the cost per 1,000 items worked out; (c) the agreement rule to use in place of z-scores, with a small worked example in code; (d) anything on the plan's list that does not exist or is misnamed.
If a judgment is hard (for example the statistics of agreement), start one Opus helper for it and say why.

## Prices checked at the vendor page on 23 Dec 2026, evening
Per million tokens: Claude Haiku 5.5 costs $0.10 in and $0.50 out for prompts up to 100,000 tokens (cache write $0.125, cache read $0.01), and $0.50 and $2.50 above that. Claude Sonnet 5.6 costs $2 in and $10 out (cache write $2.50, cache read $0.10). So Haiku 5.5 is cheaper than DeepSeek Flash on fresh input and on output, and dearer only on cached input. Take this into account wherever the plan says "cheap DeepSeek workers".

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring (this one). 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.

