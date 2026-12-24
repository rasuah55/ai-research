# Packet 4

## 1
**Finding:** DeepSeek Flash is no longer the cheap choice by default.** Haiku 5.5 costs [$0.10 in and $0.50 out] per million tokens up to 100,000-token prompts. Flash costs [$0.15 and $0.60] off-peak, and is cheaper only on cached input. Its [privacy policy] also stores data in China.
**Sources:** https://platform.claude.com/docs/en/about-claude/pricing https://api-docs.deepseek.com/quick_start/pricing https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
**Stands under:** Corrections to the plan

## 2
**Finding:** [1,000 documents, 150 questions] | GPT-5 + GPT-5-mini: 91.3, $0.99 | GPT-5 with the same tools, no helpers: 88.0, $0.44 | More money, slightly more score | Mini alone never run
**Sources:** https://arxiv.org/abs/2512.24601
**Stands under:** Matched comparisons

## 3
**Finding:** When the job fits in one session, turn effort down first.** On 134 coding tasks, adding Haiku 5.5 workers to Opus 5.5 cut cost 32% and passes by about 4 points. That is [about what a mix of low and medium effort gives] without workers.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** In short

## 4
**Finding:** F4 One growing session | Yes | Yes for cost, untested for quality | `keep` | Caching cuts the cost of long sessions by [41 to 80%]. Start fresh for each job.
**Sources:** https://arxiv.org/abs/2601.06007
**Stands under:** What this means for the plan

## 5
**Finding:** If you do split, the brain should be Opus and not Fable, and the workers Haiku 5.5 or Sonnet, not DeepSeek.** Opus 5.6 at its second-highest effort is level with Fable 5.2 at full effort on one public index, [$3.35 against $32.63 a task].
**Sources:** https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
**Stands under:** In short

## 6
**Finding:** Doesn't work: one chain of dependent steps.** Anthropic found the lead model alone at lower effort ahead in [every such case it measured], on earlier models.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** The 91% catch rate** was on [errors the authors planted themselves]. It was 78.4% on made-up sources.
**Sources:** https://arxiv.org/abs/2603.10060
**Stands under:** Corrections to the plan

## 8
**Finding:** Minion S with Llama-8B local and GPT-4o remote reaches macro accuracy 0.709 at $0.042 per query (about 97.9% of remote-only cost), i.e. 18% of remote-only accuracy averaged per dataset.
**Sources:** https://arxiv.org/abs/2502.15964
**Stands under:** Table 1 (Minion S Llama-8B row) and Introduction

## 9
**Finding:** Human teams.** Closer supervision by senior doctors [did not clearly reduce errors]. Treat this as an analogy, not evidence.
**Sources:** https://pmc.ncbi.nlm.nih.gov/articles/PMC6145715/
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** [Hard web questions, 368] | Sonnet 5 + Haiku 4.5: 66.8%, $1.51 | Sonnet 5 alone: 79.6%, $1.25 | Alone | One pair, not reported as tuned
**Sources:** https://arxiv.org/abs/2612.28759
**Stands under:** Matched comparisons

## 11
**Finding:** [Same, second mix] | Fable 5 planner: $2,234, about 73% | Grok 4.5 in both roles | Rival | As above
**Sources:** https://cursor.com/blog/agent-swarm-model-economics
**Stands under:** Matched comparisons
