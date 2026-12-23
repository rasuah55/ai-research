# Is the time limit behind the big harness swings? (reader notes)

## Terminal-Bench 2.1 (arXiv 2611.08417, Figure 6)
| Model | Harness | standard time | up to 32x |
|---|---|---|---|
| GPT-5.4 | Codex | 74.2 | 74.9 |
| GPT-5.4 | Terminus-2 | 53.9 | 75.3 |
| GPT-5.4-mini | Codex | 67.0 | 68.2 |
| GPT-5.4-mini | Terminus-2 | 37.1 | 62.9 |

- The slower harness catches up; the faster one hardly moves. Gaps: 20.3 to -0.4, and 29.9 to 5.3 (derived).
- Only two budgets have numbers. Runs per task are not stated. The error bars (about 1 to 2 points) are not defined. No cost in money. The 32x condition ran on a subset "owing to cost", so it reads as a real rerun. The curves in Figure 5 look like they are cut from finishing times (Our reading).
- Nothing else is said to change. Both harnesses used xhigh reasoning. Only OpenAI models were swapped this way. Terminus-2 also needs more output tokens (Figure 5, shown only as curves).
- The claim holds for these two cases. It is not evidence about other large gaps.

## Model / scaffold / pair (arXiv 2611.41619)
- 81/14/5 is the split of the spread in fitted ability (not of success) on the crossed SWE-bench core: 35 runs, 10 models, 10 scaffolds. Intervals: model 54-93%, scaffold 2-39%, pair 2-14%. The scaffold term is not significant there (p=.11).
- 88/8/4 is all 143 Terminal-Bench 2.0 runs (82-93, 4-14, 2-6). Its crossed core (98 runs, 26 models, 18 scaffolds) gives 91/5/4.
- Attempt-to-attempt noise is partly handled on Terminal-Bench (binomial counts, mostly five attempts). The pair term still mixes real interaction, versions, attempt budgets and run noise; the authors say so. Time limits are not modelled. Self-submitted, not causal.
- Our reading: a small share is not a small number of points. Terminal-Bench scaffold variance 0.22 logit squared is SD 0.47, about 12 points near 50% success. So two scaffolds differing by 13 to 30 points is compatible with "scaffold 8%", because the models differ far more (SD 1.55 logit, derived).

## Malena (arXiv 2609.40303)
- Equal time (24h), same model, same hardware. The "minimal" agent has submission, system-status and background-job tools, and its authors built it.
- It is not just level. On GLM 5.2 it beats four harnesses by 15 to 38 medal points. On Kimi K3 it leads on percentile, ties Arbor on medals. On DeepSeek V4 Flash it ties Arbor and AiScientist, beats two. On Gemma 4 31B MLEvolve wins on percentile.
- So large harness gaps exist here too, and they favour the simple one. Quality mostly plateaus by 5 to 10 hours, so running out of time is not the obvious cause (Our reading). Speed still matters inside a harness: MLEvolve on DeepSeek V4 Flash went from 0% to 25% medals with shorter reasoning (10 tasks).
- Inside Malena, no add-on helped significantly (14 tasks). Parallel alone did not lower scores; parallel plus broadcast did on self-selection (55.7 to 33.3), while its oracle percentile stayed level.
- Model-call cost: $12.12 vs $1.95 (modelled), but GPU time of $24-85 per run dominates.

## Fairness of scout claims
- noise-stats-26: fair. The "single-author-group" note is loose; it has three authors (Buchanan, Linderman, Re). The exact values are now in read-time-variance-01 and -02.
- noise-stats-14: fair; add the wide intervals and that 88/8/4 is all runs. noise-stats-15: the "4 to 7 points" holds only when model and scaffold were both seen before; 11 to 20 points otherwise.
- negatives-01: quote fair, but its numbers are Malena's own ablations, not the external harness comparison; "no advantage" understates (Malena often wins) and overstates for Gemma.
- negatives-02: "multi-agent additions lowered scores" is overstated; parallel alone did not.
- subagents-planning-02: wrong wording. +B+P3 is parallel peers with broadcast, not "subagent-style". Delegation (+D) is the subagent arm (55.7 to 45.2).
- subagents-planning-03: fair, but omits that hardware dominates cost.

## For the person
Our reading: before believing any harness gap, compare at a generous time limit and report both. A gap at a tight limit mixes speed with ability. Speed is still a real cost to the person if their limit is tight or tokens are paid.
