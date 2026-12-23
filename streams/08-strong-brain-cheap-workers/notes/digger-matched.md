# digger-matched: is there a counter-example?

**Short answer.** One partial counter-example to "never beats the strong model at low effort", none to "never beats a mid-priced model at equal money". The second was not tested at equal money by anything I found.

## What exists (new to this stream)
| Test (maker) | Arms, score, cost | n | Mid-priced alone? |
|---|---|---|---|
| Anthropic docs, defect search (claims 03, 04) | Opus 5.5 + Haiku 5.5 0.677/$47; Opus low 0.489/$38; Haiku alone 0.577/$25; Sonnet alone 0.760/$103; Opus medium 0.827/$200; Opus + Sonnet 0.831/$139 | 1 corpus, 201 parts, 130 defects, 10 runs | yes, at twice the money |
| Anthropic docs, coding (01) | Opus medium 72.1%/$4.78; + Haiku workers 67.9%/$3.27; Opus low 63.0%/$1.84 | 134 tasks, 15 attempts | no |
| Delegent, Waterloo (05, 09) | Sol high 29/50 $2.11 vs Sol + Qwen 29/50 $0.81 (also 63/75 and 46/50, under half the cost) | 175 | lead is $2/$10; no low effort |
| jankorbay repo (06) | Opus + Haiku 99.9%/$2.71 vs Opus + Opus 100%/$6.29 | 13 tasks x3 | no |
| G. Wooldridge (07) | Haiku alone $0.14, Opus + Haiku $0.85, both 95% | 1 task | no |
| aattaran repo (08) | orchestrator = single models at 2x tokens | 9 tasks | workers not cheap |

## What works, what does not
- Works: material larger than one context. There the team beat Opus at low effort by 0.19 F1 for $9 more. But Haiku alone also beat Opus low for less, so that floor is very weak (our reading). Opus low is not a good stand-in for "best cheap alternative".
- Does not: coding that fits one context. Haiku subagents land on the straight line between Opus low and medium (01). Anthropic says lead-alone-at-lower-effort won every such case on earlier models (02).
- Equal quality for less money against the lead at the same effort: Delegent. It never ran the effort sweep, so it cannot show the split beats turning effort down (our reading).

## Surprises
- The best matched evidence comes from the vendor's docs page, with per-arm dollars and intervals, and it is mostly unflattering to Haiku workers.
- In Delegent, Sol delegating to Sol solved 34 vs 29: the instruction, not cheapness, may carry some gain.

## Still open
- Sonnet (or Sol) alone at exactly the team's budget, on many tasks. Nobody I opened ran it.
- Any Opus 5.6 / Sonnet 5.6 / Fable lead with DeepSeek Flash workers: found none. The Sonnet 5.6 launch page has no orchestration test (grep: no match).
- arXiv API failed for later searches, so arXiv coverage of Oct-Dec is thin.

## Not opened or not readable
- https://artificialanalysis.ai/agents/coding-agents?routers=true (router rows have no data in fetched text)
- https://arxiv.org/abs/2610.07556 (Decoupled Multi-Agent Orchestration)
- https://zenodo.org/records/23395163/files/LLM-orchestration-economics-Youssef-Hariri.pdf (abstract only: not a strong-lead design; frontier teams were the worst value)
- https://community.openai.com/t/routing-delegated-work-to-cheaper-models-cut-this-runs-price-by-54/1398071 (one run; baseline is re-pricing, not a rerun)
