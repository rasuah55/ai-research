# Packet 1

## 1
**Finding:** `claude plugin eval` runs each case three times by default, with and without the plugin. It uses the plan's own allowance or an API key, and has a cost cap. It is in early access and [can be switched off by the vendor].
**Sources:** https://code.claude.com/docs/en/plugins/plugin-evals
**Stands under:** One-page design: how a small library should improve itself

## 2
**Finding:** Repeated self-revision of code scored 22.0, 27.0, 27.9, 28.8 ([2303.17651]).
**Sources:** https://arxiv.org/abs/2303.17651
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** P8 How the library improves | Yes, several published loops | The gated ones do, in their own tests | `reuse` | Failure, one small edit, replay, keep or undo. On 400 later questions a gated library scored 93.1 against 88.1 ungated ([2612.13341]).
**Sources:** https://arxiv.org/abs/2612.13341
**Stands under:** What this means for the plan

## 4
**Finding:** A hacker-fixer loop (hacker agent tries to pass the verifier without solving; fixer patches; solver checks legitimate solutions still pass) cut the attack success rate on KernelBench from 0% to 62% on a held-out corpus of publicly reported exploits while preserving solver pass rate; the authors report a much smaller effect on Terminal Bench.
**Sources:** https://arxiv.org/html/2606.08960
**Stands under:** Abstract; Section 1 contributions 3 and 4

## 5
**Finding:** Overfitting | Picking the best of 16 edits on 64 cases overstated it by 5.3 points; the real change was -2.8 ([2612.35155]) | Few candidates; test the winner again on fresh runs. Splitting cases failed at 16, helped at 64
**Sources:** https://arxiv.org/abs/2612.35155
**Stands under:** What works, what doesn't, and when

## 6
**Finding:** One run per version decides almost nothing.** "Keep it if it scored higher once" accepted 46% of versions that were identical to the old one, in a loop that tunes models ([2612.15967]).
**Sources:** https://arxiv.org/abs/2612.15967
**Stands under:** In short

## 7
**Finding:** The well-known self-editing coding agent reached 50% against 39% with a frozen improver. That is one run each, for USD 22,000 against 10,000 ([2505.22954]).
**Sources:** https://arxiv.org/abs/2505.22954
**Stands under:** What works, what doesn't, and when

## 8
**Finding:** Collapse from rewriting | A full rewrite shrank a playbook from 18,282 to 122 tokens and accuracy from 66.7 to 57.1 ([2510.04618]) | Small separate edits, never a full rewrite
**Sources:** https://arxiv.org/abs/2510.04618
**Stands under:** What works, what doesn't, and when

## 9
**Finding:** For 7 to 30 cases, no optimiser we found has been tested.** Edit by hand from failures and use the free checking tools. The closest test used 48 cases, half to learn from and half to choose with, and its own check overstated the gain in all three runs ([2610.12601]).
**Sources:** https://arxiv.org/abs/2610.12601
**Stands under:** In short

## 10
**Finding:** Part of it is just a second try.* A plain retry matched two of three "reflect first" prompts ([2510.18254]).
**Sources:** https://arxiv.org/abs/2510.18254
**Stands under:** What works, what doesn't, and when

## 11
**Finding:** Learning from own output | Models collapse when their output replaces real data ([2404.01413]) | Keep the real data and add to it
**Sources:** https://arxiv.org/abs/2404.01413
**Stands under:** What works, what doesn't, and when
