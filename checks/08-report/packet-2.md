# Packet 2

## 1
**Finding:** F6 Structured notes | Yes | Weakly | `change` | [Over 8,000 runs] found no format effect that held. Use free text plus a few fixed fields.
**Sources:** https://arxiv.org/abs/2612.04274
**Stands under:** What this means for the plan

## 2
**Finding:** The 52% figure isn't about when to step up.** It measures whether a model [knows to call a tool at all].
**Sources:** https://arxiv.org/abs/2609.26532
**Stands under:** Corrections to the plan

## 3
**Finding:** Spend on the condenser (no code) | Yes | Yes for long documents, on older models | `keep` | A larger summariser was [1.6 times as accurate]. A much larger answerer added 12% at most.
**Sources:** https://arxiv.org/abs/2512.21720
**Stands under:** What this means for the plan

## 4
**Finding:** F2 Role of the strong model | Keeps the job and its own tools: plans, decides, writes, spot-checks. Helpers read, search and run tests. No live adviser. | [One study for], [one against] the version without tools
**Sources:** https://arxiv.org/abs/2611.33098 https://arxiv.org/abs/2612.28759
**Stands under:** Design sheet, for when you do split

## 5
**Finding:** F7 Think first, format after | Yes | Depends how | `change` | Asking for JSON in the prompt [hurt Haiku 4.5]. The vendor's built-in format setting [did not].
**Sources:** https://arxiv.org/abs/2606.09410 https://arxiv.org/abs/2604.03616
**Stands under:** What this means for the plan

## 6
**Finding:** Depth:** one layer. Most loss happens in the [first two or three hand-offs].
**Sources:** https://arxiv.org/abs/2612.21020
**Stands under:** Design sheet, for when you do split

## 7
**Finding:** DeepSeek Flash is no longer the cheap choice by default.** Haiku 5.5 costs [$0.10 in and $0.50 out] per million tokens up to 100,000-token prompts. Flash costs [$0.15 and $0.60] off-peak, and is cheaper only on cached input. Its [privacy policy] also stores data in China.
**Sources:** https://platform.claude.com/docs/en/about-claude/pricing https://api-docs.deepseek.com/quick_start/pricing https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
**Stands under:** Corrections to the plan

## 8
**Finding:** Doesn't work: one chain of dependent steps.** Anthropic found the lead model alone at lower effort ahead in [every such case it measured], on earlier models.
**Sources:** https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
**Stands under:** What works, what doesn't, and when

## 9
**Finding:** Minion S with Llama-8B local and GPT-4o remote reaches macro accuracy 0.709 at $0.042 per query (about 97.9% of remote-only cost), i.e. 18% of remote-only accuracy averaged per dataset.
**Sources:** https://arxiv.org/abs/2502.15964
**Stands under:** Table 1 (Minion S Llama-8B row) and Introduction

## 10
**Finding:** A word-for-word quote is not proof.** Opus 5 attached real quotes to 98.0% of its claims, but only [37.1% were fully backed].
**Sources:** https://arxiv.org/abs/2609.15964
**Stands under:** In short

## 11
**Finding:** Brain: Opus, not Fable. Helpers: Haiku 5.5 or Sonnet, not DeepSeek.** Opus 5.6 at its second-highest effort is level with Fable 5.2 at full effort on one public index, [$3.35 against $32.63 a task].
**Sources:** https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
**Stands under:** In short
