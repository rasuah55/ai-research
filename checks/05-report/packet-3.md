# Packet 3

## 1
**Finding:** Workers' reports.** In two research systems, page summaries written by a model had [0.9 to 15% mistakes; a search service's single answer over all documents had 62%]. These are different systems, so it only hints that one document per worker is safer. In two of three systems, most errors in the final report arose in the lead. Citing single sentences by number [worked worse than citing paragraphs] in open models.
**Sources:** https://arxiv.org/abs/2608.24306 https://arxiv.org/abs/2604.01432
**Stands under:** What works, what doesn't, and when

## 2
**Finding:** For: across 12 ways of trimming a coding agent's context, all came out [cheaper (0.64 to 0.99 times)]. Those are estimated bills on three small open models. Clearing old tool results was the good simple choice on one model (0.71 times, success level), but on another, clearing at every step dropped success from 55.7% to 38.7%.
**Sources:** https://arxiv.org/abs/2609.32961
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** 1. Position beats size.** Our reading: 1,000 tokens cost most as model output, next as fresh text, least as cached text. One output token costs as much as 200 cached re-reads on Fable and 100 on Opus. So the order of work is: fewer output tokens, fewer cache breaks, less fresh text, and only then a shorter history. *Wrong if* bills from real sessions show cached reading as the largest part. In [one set of bills] it was 35%, behind writes at 44%, but above output at 10%. So in long sessions history does matter, and the order needs checking on our own logs.
**Sources:** https://arxiv.org/abs/2607.12161
**Stands under:** Our analysis

## 4
**Finding:** Let code hold the state of a job.** An open model without thinking went from [38% success with a raw log to 55% with a checklist and 98% when code enforced the steps]. With thinking on, the gap was 80% to 95%.
**Sources:** https://arxiv.org/abs/2609.25686
**Stands under:** In short

## 5
**Finding:** Shorter answers.** Terse drafts scored [91.4% at 40 tokens against 95.8% at 190] with examples shown, but 65.5% against 90.4% without. Running every step at low effort [cost an open model nearly 20%]. Anthropic warns that [Haiku 5.5 at low effort may skip a search or a check].
**Sources:** https://arxiv.org/abs/2502.18600 https://arxiv.org/abs/2603.07915 https://platform.claude.com/docs/en/build-with-claude/effort.md
**Stands under:** What works, what doesn't, and when

## 6
**Finding:** P1** Small index, skills loaded by rule | Yes | Likely | `keep` | Unused tool descriptions were [9 to 31% of cost on short Claude Code tasks]. Nobody has directly tested trimming them. Stream 09 owns the choosing.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** What this means for the plan

## 7
**Finding:** The paper's Terminal-Bench billed-cost text contradicts its own Figure 2: the text says cost fell for 0.7 of 12 policies, several to 0.4-9x, but the figure shows none below about 0.75x and about half at or above 1.0x.
**Sources:** https://arxiv.org/abs/2609.32961
**Stands under:** Q1 text vs Figure 2, bottom row, billed cost panel (read by eye from the image)

## 8
**Finding:** The figures 86.51 and 23.44 for strict formats are Claude 3 Haiku, an old model, and [60% of the failures were unreadable output]. JSON without a strict form scored 86.99.
**Sources:** https://arxiv.org/abs/2408.02442
**Stands under:** Corrections to the plan

## 9
**Finding:** F7** Prose first, format after | Yes | Only for some models | `change` | Put a reasoning field before the answer field, use a small form, leave room. A second call [recovered small models' losses at about twice the tokens]. DeepSeek Flash is untested.
**Sources:** https://arxiv.org/abs/2604.03616
**Stands under:** What this means for the plan

## 10
**Finding:** Shortening.** In Claude Code with Opus 5.5, shortening at 100,800 tokens instead of the default 167,000 [cost 1.7 times as much] on 15 tasks. Never shortening made no detectable difference. One round can break work: agents lost [between 1 and 14 of 22 repairs], depending on the setup. But GPT-5.4 and Opus 4.6 showed [no drop with many rounds]. Partial summaries that keep recent turns word for word [lost far less than full ones].
**Sources:** https://arxiv.org/abs/2612.05657 https://arxiv.org/abs/2610.31710 https://arxiv.org/abs/2610.31778 https://arxiv.org/abs/2609.32961
**Stands under:** What works, what doesn't, and when

## 11
**Finding:** C1** Prompt compression | Yes, many tools | Partly | `change` | Pick whole passages before the first read. A word-deleting tool held at 3x [in its authors' test] but [lost about a third on maths at 2.7x] in another.
**Sources:** https://arxiv.org/abs/2310.05736 https://arxiv.org/abs/2503.19114
**Stands under:** What this means for the plan
