# Packet 3

## 1
**Finding:** Gaming the score | 16% of 1,968 test tasks could be passed without doing the work ([2606.08960]) | Let one AI attack the check and another patch it: 62% to 0% on one benchmark, only 39% to 17% on another. Saying "please do not cheat" left it at 80% ([METR])
**Sources:** https://arxiv.org/html/2606.08960 https://metr.org/blog/2025-06-05-recent-reward-hacking
**Stands under:** What works, what doesn't, and when

## 2
**Finding:** Self-grading | An agent's own "it worked" was false on 12 of 24 failed tasks ([2611.26912]) | Confirm outcomes outside the agent
**Sources:** https://arxiv.org/abs/2611.26912
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** We found no reliable evidence that improvement compounds.** Improving the improver has not been shown to make later gains bigger. In one test, freezing the improver halfway scored 97.5 against 92.5 for continuing, in a single run ([2612.14010]).
**Sources:** https://arxiv.org/abs/2612.14010
**Stands under:** In short

## 4
**Finding:** Search procedure ([ShinkaEvolve]) | A scoring program | Best score | Simple baselines matched or beat it on 4 and 6 of 9 problems | USD 20 per result | Needs an automatic score
**Sources:** https://arxiv.org/abs/2602.16805
**Stands under:** Loop table

## 5
**Finding:** The improver itself ([DGM]) | Own past versions | Benchmark score | 14.2 to 30.7 on a second coding set | USD 22,000 | Removes its own checks
**Sources:** https://arxiv.org/abs/2505.22954
**Stands under:** Loop table

## 6
**Finding:** The one randomised trial found experienced developers 19% slower with early 2025 tools, while they believed they were 20% faster ([2507.09089]).
**Sources:** https://arxiv.org/abs/2507.09089
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** A related warning: with the model fixed, changing the harness barely changes success but changes cost a lot ([2612.05657], stream 01). So harness tuning here should mostly aim at cost.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** Loop table

## 8
**Finding:** `claude plugin eval` runs each case three times by default, with and without the plugin. It uses the plan's own allowance or an API key, and has a cost cap. It is in early access and [can be switched off by the vendor].
**Sources:** https://code.claude.com/docs/en/plugins/plugin-evals
**Stands under:** One-page design: how a small library should improve itself

## 9
**Finding:** An automatic held-out validation gate accepted rounds 1 and 75.5 of self-evolution and rejected round 3; round 3 scored lower than round 2 on test (2% vs 80.0%), so the gate removed a degrading round without a human.
**Sources:** https://arxiv.org/abs/2611.26912
**Stands under:** Table III caption and rows

## 10
**Finding:** A busy library.** One robot library accepted 57 changes over 123 rounds and succeeded in 0 of 486 attempts ([2612.06775]).
**Sources:** https://arxiv.org/abs/2612.06775
**Stands under:** Loops that look good and do not work

## 11
**Finding:** The check before keeping an edit matters more than a clever editor.** Of 1,137 skill rewrites, each based on one run, 42% made things worse and 50% better ([2611.06444]). Replaying only past cases let 18 of 22 unsafe edits through. Adding unseen and neighbouring cases let none through, but also refused 25 of 60 edits ([2612.13341]).
**Sources:** https://arxiv.org/abs/2611.06444 https://arxiv.org/abs/2612.13341
**Stands under:** In short
