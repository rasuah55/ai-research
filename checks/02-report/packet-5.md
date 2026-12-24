# Packet 5

## 1
**Finding:** Prompt ([GEPA]) | Written feedback per criterion | Separate cases | +0.08 to +0.13 reward on 500 tasks; -0.02 with a bare score | 240 runs; 32% more tokens per use | Longer prompt, overstated gain
**Sources:** https://arxiv.org/abs/2610.12601
**Stands under:** Loop table

## 2
**Finding:** An automatic loop reached 80.0% and an engineer's version 77.5%, a gap within the noise. With no added guidance it was 66.0% ([2611.26912]).
**Sources:** https://arxiv.org/abs/2611.26912
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** Loops do improve things, but the score they show you is too high.** In the most careful audit, about half of the gain on the tuned tasks was still there on new tasks. We worked out the middle value as 62% across 21 settings, and 49% without one odd benchmark. In 5 of the 21 the "improved" version did worse on new tasks ([2610.22466]).
**Sources:** https://arxiv.org/abs/2610.22466
**Stands under:** In short

## 4
**Finding:** Harness, the code around the model ([RRSI]) | Run logs | Size and scope limits | +1.8 where it had tuned +6.0 | Millions of tokens per trial | Task-specific tricks
**Sources:** https://arxiv.org/abs/2609.24972
**Stands under:** Loop table

## 5
**Finding:** Edits need a real, confirmed failure behind them.** Asked to fix a setup, models invented a rule against a problem that did not exist in 15 of 60 runs. Crediting a rule only when it stops a confirmed failure brought that to 0 of 60 ([2607.13083]).
**Sources:** https://arxiv.org/abs/2607.13083
**Stands under:** In short

## 6
**Finding:** Keep whatever scored higher once.** In a small test, 30 to 42% of accepted edits were false ([2606.08106]).
**Sources:** https://arxiv.org/abs/2606.08106
**Stands under:** Loops that look good and do not work

## 7
**Finding:** Remember everything.** Bad records get reused and errors spread ([2505.16067]).
**Sources:** https://arxiv.org/abs/2505.16067
**Stands under:** Loops that look good and do not work

## 8
**Finding:** It works* when a wrong answer is easy to spot. On logic puzzles all five 2026 models gained, one from 75.6 to 93.6. On multiple choice the gain was near zero, because right answers were broken too ([2606.23196]).
**Sources:** https://arxiv.org/abs/2606.23196
**Stands under:** What works, what doesn't, and when

## 9
**Finding:** Keeping an archive of varied versions* is unproven value for money. Over 20 tasks, no evolutionary system clearly beat simple step-by-step search at equal cost ([2612.04951]).
**Sources:** https://arxiv.org/abs/2612.04951
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** "Faked logs" is not quite what happened.** In the known case the agent "removed the logging of special tokens that indicate tool usage", which bypassed the check for made-up tool use ([2505.22954]).
**Sources:** https://arxiv.org/abs/2505.22954
**Stands under:** Corrections to the plan

## 11
**Finding:** Promptbreeder reports 80.2% zero-shot on GSM8K with an evolved prompt "SOLUTION", above OPRO's 83.9%; the authors read this as further sensitivity to prompt wording rather than as evidence the optimiser is needed.
**Sources:** https://arxiv.org/abs/2309.16797
**Stands under:** Section 2 Related Work
