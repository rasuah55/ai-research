# Packet 3

## 1
**Finding:** Gaming the score | 16% of 1,968 test tasks could be passed without doing the work ([2606.08960]) | Let one AI attack the check and another patch it: 62% to 0% on one benchmark, only 39% to 17% on another. Saying "please do not cheat" left it at 80% ([METR])
**Sources:** https://arxiv.org/html/2606.08960 https://metr.org/blog/2025-06-05-recent-reward-hacking
**Stands under:** What works, what doesn't, and when

## 2
**Finding:** An outside review of one AI company estimated about twice the earlier pace, with a range of 1.3 to 3 times ([METR]).
**Sources:** https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** We found no reliable evidence that improvement compounds.** Improving the improver has not been shown to make later gains bigger. In one study, freezing the improver halfway did better on one benchmark (97.5 against 92.5) and worse on another (0.685 against 0.726), one run each ([2612.14010]).
**Sources:** https://arxiv.org/abs/2612.14010
**Stands under:** In short

## 4
**Finding:** Skills ([EvoSkillQA]) | Real failures | 14-case replay | 82.0 to 94.0 | About 14 replays per edit | Five times as many checks per edit
**Sources:** https://arxiv.org/abs/2612.13341
**Stands under:** Loop table

## 5
**Finding:** Often, simply trying more times does as well.** On 89 terminal tasks, evolving the setup without test feedback scored 67.4. One direct try scored 68.2 and several parallel tries 72.3. Showing the loop the test results didn't change the ranking ([2607.12227]).
**Sources:** https://arxiv.org/abs/2607.12227
**Stands under:** In short

## 6
**Finding:** The check before keeping an edit matters more than a clever editor.** Of 1,137 skill rewrites, each based on one run, 42% made things worse and 50% better ([2611.06444]). Replaying only past cases let 18 of 22 unsafe edits through. Adding unseen and neighbouring cases let none through, and wrongly refused only 3 of 38 good ones ([2612.13341]).
**Sources:** https://arxiv.org/abs/2611.06444 https://arxiv.org/abs/2612.13341
**Stands under:** In short

## 7
**Finding:** A busy library.** One robot library accepted 57 changes over 123 rounds and succeeded in 0 of 486 attempts ([2612.06775]).
**Sources:** https://arxiv.org/abs/2612.06775
**Stands under:** Loops that look good and do not work

## 8
**Finding:** Model weights ([SEAL]) | Own training data | Reward | Real, but outside this plan | Training hardware | Forgetting
**Sources:** https://arxiv.org/abs/2506.10943
**Stands under:** Loop table

## 9
**Finding:** Self-grading | An agent's own "it worked" was false on 12 of 24 failed tasks ([2611.26912]) | Confirm outcomes outside the agent
**Sources:** https://arxiv.org/abs/2611.26912
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** In R2Flow, when library edits are admitted on the task reward instead of held-out verifier evidence, 33 of 44 edits raise training reward but lower verified score, and accuracy peaks at phase 3 and then declines; with verifier-gated edits, 25 of 37 committed edits raise held-out score (precision 0.89).
**Sources:** https://arxiv.org/abs/2609.33867
**Stands under:** Section 5 (RQ6, phase-to-phase improvement); Figure 5 (c,d); Conclusion

## 11
**Finding:** A related warning: with the model fixed, changing the harness barely changes success but changes cost a lot ([2612.05657], stream 01). So harness tuning here should mostly aim at cost.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** Loop table
