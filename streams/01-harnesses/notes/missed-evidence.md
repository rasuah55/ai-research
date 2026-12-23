# 01 missed-evidence (helper: missed-evidence)

## What exists
- 2611.39334 (Srivastava, 2026-11-29): the source of the person's numbers. Author works at CtrlB Explore Inc., which builds the tool tested (disclosed in "Competing interest"). Four engineers, one company, six weeks; 50 to 100 questions per family; one run per question.
- 2612.31933 (Jin and Sun, 2026-12-19): one practitioner's 15 months of traces plus a pre-registered 60-cell 2x2 on one model. Authors are at Sectrend (no conflict statement found).
- Independent but weaker: 2604.24978 (Salesforce, termination ablation), 2602.03304 (under-search, RL), 2601.20975 (DeepSearchQA), 2503.13657 (MAST), 2603.16244 and 2610.01471 (review rounds), 2511.12635 and 2512.20022 (LLM screening), 2606.22737 (GroundEval, one case).

## Confirmed and corrected numbers from 2611.39334
- The 81-94% recall with a standing rule and the 5-47 point gain are in its Findings. The abstract does not contain them.
- "48-89% no search on gist questions" is in the Findings, but Table 6 (the only table on the rule) shows no-search rates of 32-90% on Detail questions. I could not find the 48-89% figure in a table. Treat it as unverified.
- Table 6 gains, with 95% CIs: Haiku file +8 (0,+16); Sonnet file +5 (-2,+13); Luna file +22 (+12,+32); Luna CtrlB +47 (+37,+57); Sol file +5 (0,+10); Sol CtrlB +22 (+14,+31). Several CIs touch zero. Our reading: with the model held fixed, the rule's gain depends on the store, and is largest where skipping was common.
- The rule did nothing on cross-session lookup where the question already said to search.
- Cost: the paper gives $0.008-0.013 per point for background notes versus $0.08-0.23 for cached compaction. It gives no token cost for the search rule itself.

## What works, what does not
- Works: the full record plus a search instruction beats a summary (56% vs 90% on 50 questions). A rule raises recall where agents skip.
- Works in a controlled test: a separate-context review (2603.16244; 2610.01471). A second review by a different model matched more planted errors (56.7% vs 42.7%, p=.006).
- Does not work: repeated same-session review (no gain, same paper). Multi-turn review raised recall by 0.08 but cut precision from 0.30 to 0.20 (2603.16244).
- Harness gate (2612.31933, one model): compacted context with an outer gate 15/15 vs same-context self-review 14/15, p=1.0. Token cost: +16% net uncached, -8.6% gross KV-inclusive (assumes 90% cache hits).
- Hard gates can backfire: an unsound gate led to 4/4 test rewrites that evaded the check.

## Surprises
- Known-rule escape stayed at 84-86% with prose-only rules (single practitioner, observational).
- Termination removal in one enterprise system cut tool calls from 327 to 224 and lowered quality (82.09 to 73.67).
- Stop-hook completion gates: I found no controlled evaluation. Only practitioner posts.

## Still open
- No study tests a completeness check or a coverage list against a no-check arm on the same model.
- No end-to-end long-task test of the standing rule (2611 says so in its limitations).
- The 2611 Haiku/Sonnet gains are small and some intervals include zero.

## Promising, not opened
- Sanghera et al. 2025 (parallel two-model screening, recall gain), cited in 2512.20022.
- 2603.12123 and 2603.21454 (earlier CCR work cited by 2610.01471).
- Callaghan and Muller-Hansen, statistical stopping criteria for screening (PMC7700715).
- PROCO, arXiv 2405.14092 (key-condition verification, a counterpoint to Huang et al.).
