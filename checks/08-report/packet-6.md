# Packet 6

## 1
**Finding:** Anthropic says Sonnet 5.6 at low effort scores 47% on FrontierCode 2.0 for $0.48 per rollout, against 42% at medium for $0.59 per rollout, Our reading: the lower setting keeps most of the score at about 80% of the cost.
**Sources:** https://www.anthropic.com/news/claude-opus-5-6
**Stands under:** FrontierCode 2.0 chart text in the performance section

## 2
**Finding:** Works: legwork handed down on long jobs.** A Waterloo team let GPT-6.1-Sol hand off code reading, test runs and searches, with a short instruction to keep the real work for itself. On 50 long tasks it solved [the same 29 for $0.81 instead of $2.11]. Four details matter:
**Sources:** https://arxiv.org/abs/2611.33098
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** F11 Strong model as compiler | Yes | Yes for repeated procedures, in small tests | `reuse` | [98 times cheaper] on three simple jobs; [93.8 against 96.8% finished at 24% less cost].
**Sources:** https://arxiv.org/abs/2611.36322 https://arxiv.org/abs/2611.14492
**Stands under:** What this means for the plan

## 4
**Finding:** [Hard web questions, 368] | Sonnet 5 + Haiku 4.5: 66.8%, $1.51 | Sonnet 5 alone: 79.6%, $1.25 | Alone | The brain had no tools. The authors call it a small test
**Sources:** https://arxiv.org/abs/2612.28759
**Stands under:** Matched comparisons

## 5
**Finding:** [Code fixes, 50 tasks] | Cheap Gemini + strong adviser: 41.3%, $21.50 | Adviser model alone: 62.0%, $45.90 | Split beats blending the two | No mid-priced rival
**Sources:** https://arxiv.org/abs/2610.13870
**Stands under:** Matched comparisons

## 6
**Finding:** F4 One growing session | Yes | Yes for cost, untested for quality | `keep` | Caching cuts the cost of long sessions by [41 to 80%]. Start fresh for each job.
**Sources:** https://arxiv.org/abs/2601.06007
**Stands under:** What this means for the plan

## 7
**Finding:** F1 The split itself | Yes, widely | In one form | `change` | The strong model keeps the job and its tools; helpers do legwork only. Compare it with lower effort first. [For], [against], [vendor tests].
**Sources:** https://arxiv.org/abs/2611.33098 https://arxiv.org/abs/2612.28759 https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What this means for the plan
