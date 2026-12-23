# Packet 2

## 1
**Finding:** System prompt | Claude Code cut over 80% for its newest models with no measurable loss ([Anthropic], own tests) | Shorter for strong models
**Sources:** https://claude.dev/blog/unhobbling-agent-harnesses/
**Stands under:** What each part earns

## 2
**Finding:** The search saving ([2611.33098]) is one preprint, from the harness's own authors, with scores near the ceiling. With Opus 5.5 as the brain, tested on coding only, cost fell to 69%, not 34%.
**Sources:** https://arxiv.org/abs/2611.33098
**Stands under:** Open and unverified

## 3
**Finding:** 3. **Quote checks that survive messy text.** Plain matching caught every planted change of meaning, but matched only 37 to 81% of real quotes ([gTrex]).
**Sources:** https://www.cmu.edu/tepper/accounting-lab/publications/working-papers/pdfs/aarl-wp2026-06_gl_gtrex-2026-12.pdf
**Stands under:** Real gaps

## 4
**Finding:** Planning step | Removing it cut that 30B model from 25.2 to 13.6 ([same]); others moved little | May help weak models; one case
**Sources:** https://arxiv.org/abs/2609.20804
**Stands under:** What each part earns

## 5
**Finding:** Claude Code as the brain, Pi as the worker, joined by one command.** Claude Code runs `pi --print` with DeepSeek Flash, a short job and a short list of allowed tools. The worker writes quotes to a file. Plain code checks them, and the brain reads only what passed. The search study worked much like this. On coding, about three fifths of its saving came from a short instruction on what to delegate, so write one ([2611.33098]).
**Sources:** https://arxiv.org/abs/2611.33098
**Stands under:** The recommended base

## 6
**Finding:** 3. The saving comes from the brain doing less, not from the worker's price.** In the search study the brain's calls per question fell from 8.2 to 4.2 ([2611.33098]). In the coding study that lost money, directing alone cost 1.6 times a solo run ([2611.33893]). The worker's price still sets a limit: the search study saved $0.054 a question over about 194 worker calls, so the gain is gone if a paid worker call averages more than about $0.0003 (our sum). *It would be wrong if* a run with as many brain calls as before still cost much less.
**Sources:** https://arxiv.org/abs/2611.33098 https://arxiv.org/abs/2611.33893
**Stands under:** Our analysis

## 7
**Finding:** F1 Strong brain, cheap workers | Yes, by settings in [OpenCode] and [Goose]; in Claude Code for Claude models only | Mixed in coding, promising for search, untested for writing | `test` | It saves when the brain reads and does less ([2611.33098]). Neither study compared it with a cheap model alone, so it must beat Haiku alone.
**Sources:** https://opencode.ai/docs/agents https://raw.githubusercontent.com/aaif-goose/goose/main/documentation/docs/guides/environment-variables.md https://arxiv.org/abs/2611.33098
**Stands under:** What this means for the plan

## 8
**Finding:** Kosmos's report statements were judged accurate 57.9% of the time overall, but only 79.4% for synthesis statements that combine data analysis and literature, against 85.5% for data-analysis and 82.1% for literature statements.
**Sources:** https://arxiv.org/abs/2511.02824
**Stands under:** Section 2.1 (Kosmos system and architecture), and Figure 1c

## 9
**Finding:** Reviewer on every step | 89% dearer, no accuracy gain on a support-desk benchmark ([Anthropic]) | Skip
**Sources:** https://claude.dev/blog/unhobbling-agent-harnesses/
**Stands under:** What each part earns

## 10
**Finding:** Packs | Superpowers, BMAD, Spec Kit, OpenSpec, GSD Core | MIT, active | Depends on the harness | One vendor test of four such packs, not Superpowers or GSD: 40 to 42 of 50 tickets against 36 without, noise about 5 ([Uvik])
**Sources:** https://uvik.net/blog/spec-driven-development-benchmark/
**Stands under:** The harness map

## 11
**Finding:** An advisor built on Claude Code's own advisor | Nothing: it [switches off on 5 January 2027]
**Sources:** https://code.claude.com/docs/en/advisor.md
**Stands under:** Don't rebuild
