# Packet 2

## 1
**Finding:** A word-for-word quote is not proof.** Opus 5 attached real quotes to 98.0% of its claims, but only [37.1% were fully backed].
**Sources:** https://arxiv.org/abs/2609.15964
**Stands under:** In short

## 2
**Finding:** The goal-over-guidelines result is a maths test** on a [very small model]. It doesn't show how to brief workers.
**Sources:** https://arxiv.org/abs/2506.11578
**Stands under:** Corrections to the plan

## 3
**Finding:** [Fault search, 22M tokens] | Opus 5.5 + Sonnet 5.5: 0.831, $139 | Opus 5.5 alone, medium: 0.827, $200 | Split | Vendor, one test set
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** Matched comparisons

## 4
**Finding:** A builder.io explainer repeats the Anthropic figures but states the 74.8% cost cut as relative to running Opus solo, and gives absolute SWE-bench Multilingual scores (11.9% vs 72.1%) that do not appear in Anthropic's blog text; the Anthropic blog compares to Sonnet alone.
**Sources:** https://www.builder.io/blog/the-claude-advisor-pattern
**Stands under:** intro section "What is the Claude advisor API?" and "Which model pair should you use" section

## 5
**Finding:** Workers:** 2 to 4 at first. In one study speed gains were nearly [flat from two to eight]. Go higher only when the parts are fully separate.
**Sources:** https://arxiv.org/abs/2612.30721
**Stands under:** Design sheet, for when you do split

## 6
**Finding:** [Long documents] | GPT-4o + small local model: 0.709, $0.042 | GPT-4o alone: 0.724, $0.233 | Split | Worker counted as free
**Sources:** https://arxiv.org/abs/2502.15964
**Stands under:** Matched comparisons

## 7
**Finding:** Doesn't work: assuming "wide reading" is enough.** On a wide-search test, one agent with a notebook beat a tuned team by [3.3 to 6.9 points] with all four models, though one gap was not clear. The team used one model throughout. So the dividing line is whether the material fits, not whether the job is wide.
**Sources:** https://arxiv.org/abs/2612.28759
**Stands under:** What works, what doesn't, and when

## 8
**Finding:** F7 Think first, format after | Yes | Depends how | `change` | Asking for JSON in the prompt [hurt Haiku 4.5]. The vendor's built-in format setting [did not].
**Sources:** https://arxiv.org/abs/2606.09410 https://arxiv.org/abs/2604.03616
**Stands under:** What this means for the plan

## 9
**Finding:** F3 What comes back | Yes | Yes | `keep` | A separate "where this came from" field cut weak claims passed off as solid from [76 to 3 in 100].
**Sources:** https://arxiv.org/abs/2611.38579
**Stands under:** What this means for the plan

## 10
**Finding:** Depth:** one layer. Most loss happens in the [first two or three hand-offs].
**Sources:** https://arxiv.org/abs/2612.21020
**Stands under:** Design sheet, for when you do split

## 11
**Finding:** Works: very large material that divides cleanly.** Each worker gets one part and none needs another's answer. This is the case Anthropic [measured as a win]. The company sells all the models involved, and it is one test set, run ten times.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What works, what doesn't, and when

## 12
**Finding:** Doesn't work: assuming cheap tokens mean a cheap job.** In a small test, Opus with a free worker cost [more per run than Opus alone on all three tasks]. The brain had to read the workers' reports and repair their work.
**Sources:** https://zenodo.org/records/20998558/files/01-main.pdf
**Stands under:** What works, what doesn't, and when
