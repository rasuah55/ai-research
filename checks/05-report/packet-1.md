# Packet 1

## 1
**Finding:** Keep the full record, and make searching it a rule.** With search over the record, agents recalled [81 to 94% of facts, against 22 to 35% from the summary alone].
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** In short

## 2
**Finding:** One developer's log shows where money goes: cache writes were 9% of tokens but [54 to 68% of input spending]. Edits to early text, such as the tool list, were a main cause. Planned shortenings were about 1%.
**Sources:** https://arxiv.org/abs/2612.25352
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** Strict forms (JSON).** Haiku 4.5 fell to [52.5 from 80.7 with a heavy form and a 2,048 cap; 49% of answers were cut off. At 8,192 it reached 84.0]. Field order matters too: GPT-4o scored [55.3 answer-first, 95.6 reasoning-first]. Sonnet 4.5 reversed this for JSON on that maths set only.
**Sources:** https://arxiv.org/abs/2606.09410 https://arxiv.org/abs/2610.12056
**Stands under:** What works, what doesn't, and when

## 4
**Finding:** F5** Effort setting or cap | Built in | Yes | `keep`; level: `test` | Use effort, not a tight cap. Caps lose by cutting answers off: [one open model fell from 70% to 44% at 1,024 tokens].
**Sources:** https://arxiv.org/abs/2507.04023
**Stands under:** What this means for the plan

## 5
**Finding:** Don't build a memory layer while the record fits.** On conversations of about 27,000 tokens, sending everything beat plain search by [19 points, and two memory products by 28 and 34].
**Sources:** https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md
**Stands under:** In short

## 6
**Finding:** 5. Qualifiers: "only if", "not tested", "in one study". In one study, [66% of summary distortions were a dropped qualifier].
**Sources:** https://aclanthology.org/2026.aacl-long.223.pdf
**Stands under:** Keep word for word

## 7
**Finding:** In the same study, restating all 24 requirements before stopping made the long-context agent pass 5 of 10, against 10 of 10 for a generic self-check.
**Sources:** https://arxiv.org/abs/2607.17937
**Stands under:** Abstract

## 8
**Finding:** "17% of rules survive" is an average over [24 setups, ranging from 6.7 to 98%]. It includes plain cutting-off. Don't use it as a forecast.
**Sources:** https://arxiv.org/abs/2608.11242
**Stands under:** Corrections to the plan

## 9
**Finding:** Code should copy these. A model should not retype them. In one study, putting rules back word for word (about 47 tokens) took violations [from 30% to 0%].
**Sources:** https://arxiv.org/abs/2606.22528
**Stands under:** Keep word for word

## 10
**Finding:** Letting the model write code instead of calling tools one by one.** Good for large results or many items, bad for small jobs. A vendor measured [58% lower cost on long tasks, but 21 to 38% higher at five items on three of five tasks]. Haiku 4.5 paid [twice as much per solved task].
**Sources:** https://pydantic.dev/articles/why-code-mode-is-the-future https://arxiv.org/abs/2612.15434
**Stands under:** What works, what doesn't, and when

## 11
**Finding:** F8** Rule to search the full record | Yes | Yes | `keep` | The rule added [5 to 47 points], though three of six results could be chance. Our reading: trigger it by code, not goodwill.
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** What this means for the plan
