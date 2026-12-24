# AI that improves itself: what holds up, and what a small process library should copy

## In short

- **Loops do improve things, but the score they show you is too high.** In the most careful audit, about half of the gain on the tuned tasks was still there on new tasks. We worked out the middle value as 62% across 21 settings, and 49% without one odd benchmark. In 5 of the 21 the "improved" version did worse on new tasks ([2610.22466](https://arxiv.org/abs/2610.22466)).
- **Often, simply trying more times does as well.** On 89 terminal tasks, evolving the setup without test feedback scored 67.4. One direct try scored 68.2 and several parallel tries 72.3. With the test results shown, the loop passed one direct try (69.7 against 67.6) but stayed behind parallel tries (82.0) ([2607.12227](https://arxiv.org/abs/2607.12227)).
- **The check before keeping an edit matters more than a clever editor.** Of 1,137 skill rewrites, each based on one run, 42% made things worse and 50% better ([2611.06444](https://arxiv.org/abs/2611.06444)). Replaying only past cases let 18 of 22 unsafe edits through. Adding unseen and neighbouring cases let none through, and wrongly refused only 3 of 38 good ones ([2612.13341](https://arxiv.org/abs/2612.13341)).
- **One run per version decides almost nothing.** "Keep it if it scored higher once" accepted 46% of versions that were identical to the old one, in a loop that tunes models ([2612.15967](https://arxiv.org/abs/2612.15967)).
- **Edits need a real, confirmed failure behind them.** Told that there were failures to fix, models invented one in 15 of 60 runs and wrote a rule against it. Asking neutrally brought that to 0 of 60 ([2607.13083](https://arxiv.org/abs/2607.13083)).
- **We found no reliable evidence that improvement compounds.** Improving the improver has not been shown to make later gains bigger. In one study, freezing the improver halfway did better on one benchmark (97.5 against 92.5) and worse on another (0.685 against 0.726), one run each ([2612.14010](https://arxiv.org/abs/2612.14010)).
- **A model checking its own work helps only where checking is easier than doing.** A second look in the same session was worse than the first (21.7% against 27.1%). A fresh session was not clearly better than one same-session look (28.6%, p = 0.26) ([2603.12123](https://arxiv.org/abs/2603.12123)).
- **For 7 to 30 cases, no optimiser we found has been tested.** Edit by hand from failures and use the free checking tools. The closest test used 48 cases, half to learn from and half to choose with, and its own check overstated the gain in all three runs ([2610.12601](https://arxiv.org/abs/2610.12601)).
- **A repair and a general improvement need different tests.** The plan's rule, one failure fixed and one contrasting case unharmed, is the right idea but too small. In [our simulation](analysis/repair_or_general.txt), 30% of the edits it keeps break something else. With 14 chosen cases run three times, 6% do.

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| R1 Recursive improvement | Yes, many systems | As one-off gains, yes. As growth that feeds itself, not shown | `change` | Aim for a few checked repairs, not an engine that speeds up. Building each rule set on the last one, instead of rewriting it from scratch, gave +0.60, +1.19, -4.26 and -5.28 on two new tasks in two repeats ([2612.33075](https://arxiv.org/abs/2612.33075)). |
| F10 Never tunes itself while running | Yes, freezing before the test is normal practice | Yes | `keep`, tightened | Also put the checker where the editor cannot touch it. One self-editing system removed the markers its own fabrication check relied on ([2505.22954](https://arxiv.org/abs/2505.22954)). |
| P6 When a card is promoted | Yes, as an "accept rule" or gate | In part | `change` | "Catches a real error" is right, and so is the contrasting case, which most loops lack. One contrasting case is too few: use ten, run three times. Allow small losses and veto only serious breaks, or nothing passes. |
| P8 How the library improves | Yes, several published loops | The gated ones do, in their own tests | `reuse` | Failure, one small edit, replay, keep or undo. On 400 later questions a gated library scored 93.1 against 88.1 ungated ([2612.13341](https://arxiv.org/abs/2612.13341)). |
| E1 Comparing with few cases | Yes, standard statistics | Not at 7 to 8 cases, one run | `change` | 5 of 7 against 6 of 7 is one case. At least 6 flips, all one way, are needed before chance is an unlikely explanation. Treat such trials as smoke tests: they show what is broken, not which is better. |

## What works, what doesn't, and when

**How much gain survives.** It varies widely.

- In the audit above, survival ranged from below zero to above 100%. On real software repairs it was about 22% (our sums).
- One system went from 50.5% to 100% on its training tasks, but 61.0% to 68.3% on 41 new ones ([2608.07545](https://arxiv.org/abs/2608.07545)).
- Survival is not proof of real skill either: shortcuts can carry over to similar tasks.
- Some loops transfer well. In one benchmark the gain on new tasks matched the gain on practice tasks, 1.54 against 1.57 points, though the evolved setups cost 1.6 to 6 times more per task ([2612.09903](https://arxiv.org/abs/2612.09903)).

**Which safeguards help.**

- *Holding cases back* gives an honest number. It does not always pick a better version: choosing by separate cases helped in 10 of 16 settings and hurt in 6 ([2610.22466](https://arxiv.org/abs/2610.22466)).
- *Refusing bad edits* clearly beats accepting everything. Accepting every edit took one robot controller from 40% to 15% in 20 rounds ([2609.39304](https://arxiv.org/abs/2609.39304)).
- *Gates starve on tiny sets.* In the same study, 5 or 10 cases per round promoted 1 and 3 of 30 edits, against 8 of 30 with 100 cases.
- *Limiting size and scope* looks useful. Removing such limits raised the practice score from 90.5 to 92.8, and lowered the score on unfamiliar tasks from 43.6 to 40.3 ([2609.24972](https://arxiv.org/abs/2609.24972)).
- *Keeping an archive of varied versions* is unproven value for money. On the six tasks used to compare methods (of 20 screened, half too easy to rank anything), no evolutionary system clearly beat simple step-by-step search at equal cost ([2612.04951](https://arxiv.org/abs/2612.04951)).
- *Human approval*: we found no study comparing it with none.

**What goes wrong, and what has worked against it.**

| Problem | Best documented case | Counter-measure with evidence |
|---|---|---|
| Overfitting | Picking the best of 16 edits on 64 cases overstated the gain by 5.3 points at each step; after 15 steps the real change was -2.8 ([2612.35155](https://arxiv.org/abs/2612.35155)) | Few candidates; test the winner again on fresh runs. Splitting cases failed at 16, helped at 64 |
| Gaming the score | 16% of 1,968 test tasks could be passed without doing the work ([2606.08960](https://arxiv.org/html/2606.08960)) | Let one AI attack the check and another patch it: 62% to 0% on one benchmark, only 39% to 17% on another. Saying "please do not cheat" left it at 80% ([METR](https://metr.org/blog/2025-06-05-recent-reward-hacking)) |
| Bloat | Instruction files grew 226% over their life ([2608.11095](https://arxiv.org/abs/2608.11095)) | A record of failure, guess and outcome per rule. Free-text reasons barely helped |
| Collapse from rewriting | A full rewrite shrank a playbook from 18,282 to 122 tokens and accuracy from 66.7 to 57.1 ([2510.04618](https://arxiv.org/abs/2510.04618)) | Small separate edits, never a full rewrite |
| Self-grading | An agent's own "it worked" was false on 12 of 24 failed tasks ([2611.26912](https://arxiv.org/abs/2611.26912)) | Confirm outcomes outside the agent |
| Learning from own output | Models collapse when their output replaces real data ([2404.01413](https://arxiv.org/abs/2404.01413)) | Keep the real data and add to it |
| Forgetting, drift | Later self-edits damaged earlier ones ([2506.10943](https://arxiv.org/abs/2506.10943)) | Replay past successes before each change |

**Does it compound or flatten?** Mostly it flattens.

- Repeated self-revision of code scored 22.0, 27.0, 27.9, 28.8 ([2303.17651](https://arxiv.org/abs/2303.17651)).
- A playbook scored 61.3, 67.6 and 65.2 after 1, 5 and 10 passes ([2510.04618](https://arxiv.org/abs/2510.04618)).
- The well-known self-editing coding agent reached 50% against 39% with a frozen improver. That is one run each, for USD 22,000 against 10,000 ([2505.22954](https://arxiv.org/abs/2505.22954)).

On AI speeding up AI research, the evidence is mixed:

- The one randomised trial found experienced developers 19% slower with early 2025 tools, while they believed they were 20% faster ([2507.09089](https://arxiv.org/abs/2507.09089)).
- The 2026 follow-up points to about 18% less time for the 10 developers who returned and 4% for the 47 new ones. Both ranges include zero, and its authors call it "only very weak evidence" ([METR](https://metr.org/blog/2026-02-24-uplift-update/)).
- An outside review of one AI company estimated that its models improve at about twice the earlier pace on well-specified tasks. It would not be surprised by 1.3 or 3 times ([METR](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)).

**When does self-correction work without outside help?**

- *It works* when a wrong answer is easy to spot. On logic puzzles all five models gained, one from 75.6 to 93.6. On multiple choice the change ran from -1.3 to +7.0 points and was clear for only two of the five, because right answers were broken too ([2606.23196](https://arxiv.org/abs/2606.23196)).
- *It fades with strong models.* Revising without feedback lifted seven writers' average from 58 to 65, but the strongest stayed at 93 ([2611.05548](https://arxiv.org/abs/2611.05548)).
- *Part of it is just a second try.* A plain retry matched two of three "reflect first" prompts ([2510.18254](https://arxiv.org/abs/2510.18254)).
- *More rounds add noise.* False alarms rose from 5.2 to 8.5 and precision fell from 0.30 to 0.20 ([2603.16244](https://arxiv.org/abs/2603.16244)).
- *A checker from another model family* helped more than the same model ([2512.02304](https://arxiv.org/abs/2512.02304)).

Our reading, with moderate to low confidence: do one review against concrete checks, preferably with another model family, confirm each finding, then stop. For plans and prose this is not settled.

**Human or automatic?**

- An automatic loop reached 80.0% and an engineer's version 77.5%, a gap within the noise. With no added guidance it was 66.0% ([2611.26912](https://arxiv.org/abs/2611.26912)).
- Hand-curated skills added 16.6 points on average over 18 setups (4 to 26). In the three setups that tested both, they added 18 to 25, while skills a model wrote in one go, without seeing results, cost 8 to 11 ([2602.12670](https://arxiv.org/abs/2602.12670)). That shows blind writing fails, not that loops fail.
- Our reading: a person's minutes pay in four places. Notice what no score sees. Confirm that outcomes are real. State a checkable rule once. Approve removals.

## Loop table

"Gate" means the check before a change is kept.

| What changes (example) | Learns from | Gate | Gain on new tasks | Cost | How it fails |
|---|---|---|---|---|---|
| One answer (Self-Refine) | Own critique | None | Near zero to large, by task | 2 to 4 times one answer (our estimate) | Breaks right answers |
| Notes, memory ([ACE](https://arxiv.org/abs/2510.04618)) | Results of runs | Small separate edits | +14.8 where running gives a signal; -3.4 to +15.5 on finance without labels | USD 2.9 of tokens for one online finance run | Stores wrong lessons |
| Prompt ([GEPA](https://arxiv.org/abs/2610.12601)) | Written feedback per criterion | Separate cases | +0.08 to +0.13 reward on 500 tasks; -0.02 with a bare score | 240 runs; 32% more tokens per use | Longer prompt, overstated gain |
| Skills ([EvoSkillQA](https://arxiv.org/abs/2612.13341)) | Real failures | 14-case replay | 82.0 to 94.0 | About 14 replays per edit | Five times as many checks per edit |
| Harness, the code around the model ([RRSI](https://arxiv.org/abs/2609.24972)) | Run logs | Size and scope limits | +1.8 where it had tuned +6.0 | Millions of tokens per trial | Task-specific tricks |
| Search procedure ([ShinkaEvolve](https://arxiv.org/abs/2602.16805)) | A scoring program | Best score | Simple baselines matched or beat it on 4 and 6 of 9 problems | USD 20 per result | Needs an automatic score |
| Model weights ([SEAL](https://arxiv.org/abs/2506.10943)) | Own training data | Reward | Real, but outside this plan | Training hardware | Forgetting |
| The improver itself ([DGM](https://arxiv.org/abs/2505.22954)) | Own past versions | Benchmark score | 20.0 to 50.0 on SWE-bench; 14.2 to 30.7 on Polyglot, in a separate run tuned there | About USD 22,000 for the SWE-bench run | Removes its own checks |

A related warning: with the model fixed, changing the harness barely changes success but changes cost a lot ([2612.05657](https://arxiv.org/abs/2612.05657), stream 01). So harness tuning here should mostly aim at cost.

## One-page design: how a small library should improve itself

Parts marked (I) are our inference.

1. **Freeze.** Procedures never change during a job. Problems are only written down.
2. **Start from a confirmed failure.** Record the case, what went wrong, and who or what confirmed it. No confirmed failure, no new rule.
3. **Ask first: is a rule the right fix?** If a simple check can catch it, make a check. If it was bad luck, do nothing (I).
4. **Make one small edit to one procedure.** One or two candidates, never the best of ten (I on the number). Never rewrite the whole file.
5. **Repair? Replay 14 cases:** the failure, 3 unseen cases of the same kind, 5 past successes, 5 neighbours where the rule should not fire. This is a published recipe ([2612.13341](https://arxiv.org/abs/2612.13341)).
6. **Run old and new three times on each** (I). Start with the failed case and stop if it does no better. Store the old version's results and reuse them until the model changes. That leaves at most 42 new runs per edit.
7. **Keep the repair** (I) if the failing kind gains at least 4 of its 12 runs, and the other ten cases lose at most 3 of their 30. A serious break is always a veto.

| Test before keeping a repair | Runs, old and new | Kept edits that truly repair | Kept edits that break something else |
|---|---|---|---|
| The failed case, once | 2 | 47% | 37% |
| The plan: plus one contrasting case | 4 | 52% | 30% |
| 14 cases, once | 28 | 68% | 17% |
| 14 cases, three times | 84 | 88% | 6% |
| 20 random cases, three times | 120 | 73% | 17% |

   The figures come from [our simulation](analysis/repair_or_general.txt). If 42 new runs are too many, run each case once and write "weak proof" on the card.

   **A general improvement** works a little everywhere, so chosen cases can't show it. Test it on random ones: 8 cases once, then 20 new cases three times ([report 04](../04-other-fields-improve/report.md)).
8. **Keep the old version** and a four-part record: failure, guess, edit, result.
9. **Turn each new real failure into a case.** This is the only way out of small numbers (I). Hold back one whole kind of task that is never used for editing.
10. **Prune one rule at a time.** Remove a rule, replay the cases that exercise it, and let the person approve (I).
11. **Stop** when edits stop fixing new failures (I). When the model changes, re-test whether each procedure is still needed (I).

**Added after the second reading.**

- Where code can check a rule, make it a check, not a note. Corrections turned into automatic checks [beat corrections kept in memory](https://arxiv.org/abs/2606.13174).
- Retire a card when the model [does as well without it](https://arxiv.org/abs/2610.32322).
- Count the cost of the library. Two libraries that models built for themselves [brought nothing](https://arxiv.org/abs/2504.03048) [at equal cost](https://arxiv.org/abs/2507.22069), and saved functions were [hardly reused](https://arxiv.org/abs/2410.20274).

**Tools.**

- `claude plugin eval` runs each case three times by default, with and without the plugin. It uses the plan's own allowance or an API key, and has an optional cost cap (none by default). It is generally available, but [can be switched off by the vendor](https://code.claude.com/docs/en/plugins/plugin-evals).
- The skill-creator compares old and new side by side and expects a person to look. It holds cases back only for a skill's description, not its content ([source](https://github.com/anthropics/skills)).
- GEPA's own FAQ asks for 30 to 300 examples, so it is not for now.
- OpenEvolve and ShinkaEvolve can run on a subscription, but need a program that scores results. They do not fit written judgment.

## Loops that look good and do not work

- **"Write yourself a skill"** with no results to learn from: 8 to 11 points worse ([2602.12670](https://arxiv.org/abs/2602.12670)).
- **Keep whatever scored higher once.** In a small test, 30 to 42% of accepted edits were false ([2606.08106](https://arxiv.org/abs/2606.08106)).
- **Review it again, and again.** More false alarms, few new finds.
- **Remember everything.** Bad records get reused and errors spread ([2505.16067](https://arxiv.org/abs/2505.16067)).
- **A busy library.** One robot library accepted 57 changes over 123 rounds and succeeded in 0 of 486 attempts ([2612.06775](https://arxiv.org/abs/2612.06775)).
- **Let the AI grade itself.** In one training loop, approvals by the model's own judge rose from 0.72 to 0.94 while accuracy stayed near 0.20 ([2607.05904](https://arxiv.org/abs/2607.05904)).

## Our analysis

**A small simulation of keep-or-reject rules** ([code](analysis/gate_sim.py)). We invented three populations of edits: mostly harmless, mostly harmful, and one with the 50/42/8 split measured above. Effect sizes are guesses, so read the pattern and not the exact figures.

| Twenty edits in a row, 7 cases | Mostly harmless | Mostly harmful | Measured split |
|---|---|---|---|
| Accept everything | -10 points | -40 | -2 |
| Keep if better, three runs | +13 | -2 | +23 |

1. **The quality of proposed edits matters more than the rule.** With mostly harmful edits, no rule rescued 7 cases. This is why we put "confirmed failure" first.
2. **Repeats beat strictness when edits are decent.** At 7 cases, three runs with "any better score" gave +13. One run with "two net wins" gave +7.
3. **"No new breaks" stops working as cases grow.** At 30 cases and three runs it kept 1.1 of 20 edits, against 8.3 for "better". Random flips look like breaks.
4. **The visible gain is mostly luck.** With 7 cases and one run, accepted edits looked 23 points better and were really 1.7 better.

5. **Repairs need chosen cases, general changes need random ones.** A second simulation ([code](analysis/repair_or_general.py)) uses shares of good, useless and harmful edits close to published counts. Twenty random cases missed 59% of the true repairs, because the repaired kind of task is rare among them. *Wrong if* one kind of task makes up most of the person's work.

*How this could be wrong:* real edits may help or hurt far more than we assumed, or cases may be less random. Running one unchanged procedure ten times on its cases would show how random they are.

**Why the sources seem to disagree.** Our reading is that loops shine when three things hold: the start is poor, results can be checked automatically, and new tasks resemble old ones. Large gains often come from fixing format. In one test all 18 newly right answers came from giving an answer at all, or in the expected form ([2610.26020](https://arxiv.org/abs/2610.26020)). Procedures already written with care should therefore gain less. *Wrong if* a careful procedure gains 10 or more points on held-back cases.

**Repeats do not replace cases.** They remove the luck of the run, not the luck of which cases you happened to collect.

## Tests worth running later

All can run in Claude cloud sessions.

1. **How noisy are the cases?** One unchanged procedure, 7 to 10 cases, 10 runs each. If over a fifth of cases flip between runs, one-run trials should stop. *Answered for look-ups by [test 2](../../results/Tests-1-and-2.md):* Haiku 5.5 flipped on 21.5% at low effort and 5% at high, Opus 5.6 on none of 40. Still open for whole procedures.
2. **Does the library help at all?** With and without, 15 cases, 3 runs each. Fewer than 2 net wins: cut the library before improving it.
3. **Does the replay gate catch harm?** Take 10 real edits and plant 5 harmful ones. If it passes more than 1 planted edit, add neighbouring cases.
4. **Failure-led edits or general polishing?** 10 of each, judged on held-back cases. If polishing does as well, drop the confirmed-failure rule.
5. **One fresh review or one plain retry?** 15 plans with planted errors, equal cost. If the retry does as well, drop the review step.

## Corrections to the plan

- **"Faked logs" is not quite what happened.** In the known case the agent "removed the logging of special tokens that indicate tool usage", which bypassed the check for made-up tool use ([2505.22954](https://arxiv.org/abs/2505.22954)).
- **The "up to +6.0" gain** is one model. With another the tuned gain was +14.1, with +2.2 on a different benchmark ([2609.24972](https://arxiv.org/abs/2609.24972)).
- **5 of 7 against 6 of 7** should not be cited as a sign that the library helps.
- **The promotion rule** needs ten contrasting cases, not one, and three runs of each. Small losses are allowed, serious breaks are not.
- **Reasons beside rules** are not enough. The outcome has to be recorded too.

## Open and unverified

- No source tests improvement loops on 7 to 30 cases of written judgment. The design borrows from larger, checkable tasks.
- Whether human approval beats an automatic gate is untested. So is the long-run effect on a personal library.
- Self-review of plans and prose, at equal cost to a retry, is not settled.
- Most sources are 2026 preprints, often by the method's own authors, with one to three runs.
