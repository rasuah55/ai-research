# Packet 1

## 1
**Finding:** Planning step | Removing it cut that 30B model from 25.2 to 13.6 ([same]) | Weak models need it more
**Sources:** https://arxiv.org/abs/2609.20804
**Stands under:** What each part earns

## 2
**Finding:** Parallelism plus broadcast with the subagent-style coordination lowered medal rate further (base 33.3% to 55.7%, self-select), while parallelism alone roughly held it.
**Sources:** https://arxiv.org/abs/2609.40303
**Stands under:** Table 1

## 3
**Finding:** H1 Harnesses | Yes, dozens | Finished ones score alike; costs differ | `reuse` | Success differences are small next to model choice ([HarnessTax]). Spend effort on checks and fit, not on a new loop.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** What this means for the plan

## 4
**Finding:** Vendor | Gemini CLI | [Closed to consumers] since June | No | Use Antigravity instead
**Sources:** https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
**Stands under:** The harness map

## 5
**Finding:** F8 Search the record, check for missed evidence | The rule is one line; a Claude Code [stop hook] can enforce it | Rule: small gain on Claude. Check: never tested | `keep` the rule, `test` the check | +5 to +8 points on Claude, with ranges that touch zero ([2611.39334]).
**Sources:** https://code.claude.com/docs/en/hooks https://arxiv.org/abs/2611.39334
**Stands under:** What this means for the plan

## 6
**Finding:** One paper's 28-point swing ([2605.15184]) was left out because its own tables disagree.
**Sources:** https://arxiv.org/abs/2605.15184
**Stands under:** Open and unverified

## 7
**Finding:** Subagents | 3 times the cost and no visible gain in the one clean test ([HarnessTax]); 1.2 to 1.6 times under equal call limits ([2612.28759]) | Off by default
**Sources:** https://arxiv.org/abs/2612.05657 https://arxiv.org/abs/2612.28759
**Stands under:** What each part earns

## 8
**Finding:** 2. The brain's start-up text can cost more than the workers.** Claude Code sends about 33,000 tokens before any work, against 7,000 for OpenCode ([Systima], a July test). At Fable's $8 per million, one fresh uncached call costs about $0.26 for that text alone. The plan's estimate is $0.06 to $0.26 for a whole task. So use one continuing session, or a stripped-down call. For Flash workers the same extra text costs $0.54 per 100 jobs with caching and $7.80 without ([script](analysis/overhead.py)). *It would be wrong if* the current version starts smaller, which one logged call would show.
**Sources:** https://systima.ai/blog/claude-code-vs-opencode-token-overhead
**Stands under:** Our analysis

## 9
**Finding:** F1 Strong brain, cheap workers | Yes, by settings in [OpenCode] and [Goose]; in Claude Code for Claude models only | Not in coding; open for research | `test` | The brain's own cost decides it, not the worker's price. Must beat Haiku alone and one mid-priced model alone.
**Sources:** https://opencode.ai/docs/agents https://raw.githubusercontent.com/aaif-goose/goose/main/documentation/docs/guides/environment-variables.md
**Stands under:** What this means for the plan

## 10
**Finding:** Up to 16 parallel workers.** Splitting work does not always save time: subagents made runs 24% longer in one test ([HarnessTax]).
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** Corrections to the plan

## 11
**Finding:** 3. **Quote checks that survive messy text.** Plain matching caught every planted change of meaning, but matched only 37 to 81% of real quotes, depending on how strict it was ([gTrex]).
**Sources:** https://www.cmu.edu/tepper/accounting-lab/publications/working-papers/pdfs/aarl-wp2026-06_gl_gtrex-2026-12.pdf
**Stands under:** Real gaps

## 12
**Finding:** Where a rule sits matters more than how it is written.** A ban was broken in 38.1% of runs from an instruction file, and 1.7% when placed just before the task ([2612.09551]).
**Sources:** https://arxiv.org/abs/2612.09551
**Stands under:** In short
