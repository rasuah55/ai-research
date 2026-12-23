# Human upkeep of written instructions, and what removal does

Read: 2611.26912, 2608.11095, and the human-steering parts of 2611.37759. Claims 02-read-human-upkeep-01 to -10.

## Skills written by a person against distilled ones (2611.26912)
80.0% ± 3.1 against 77.5% ± 5.3 on 40 test tasks, 5 runs (-01). That is one task and within noise, so "surpasses" says more than the table. The comparison is also uneven: the engineer wrote four skills and one rule from general tool experience (-02), while the automatic store (20 skills, 334 entries) was distilled from traces of the same benchmark. It does show that distillation from traces can reach roughly what a short expert write-up reaches. Human plus distilled was not tested.

The gate used 20 validation tasks with a one-task tolerance. It rejected round 3 (val 88.0 to 80.0), and test moved the same way (80.0 to 75.5), within spread (-03). Removal was not shown: the store only grew, and the delete filter could not be evaluated (-04). Trusting the agent's own success report gave falsely verified entries on 12 of 24 failed tasks.

## Removal (2608.11095)
Observational: files grow, mostly shrinking by wholesale rewrite. Causal part: synthetic worlds whose minimum is about 2 instructions. The 99.3% figure is against +211% with no comments, 51 rounds, one seed. In the same setting generic comments reached +148%, yet at 15 rounds other tasks' comments cut size as much as own reasons, losing about 5 points of satisfaction (-07). Free-form reasons did almost nothing (-08). The useful record holds failure, hypothesis, what was ruled out and how it performed since.

Real files (11, one seed): the commented pruner removed 17% of instructions and scored 44.2% against 42.1% unpruned (-06). The 17.7% headline is against other arms. Scoring used only instructions that survived the human rewrite, so damage from other deletions was invisible (-05). The same applies to the 4.5 point loss from human rewrites: it is measured on survivors, so it says the short file followed even the kept rules worse, and nothing about the dropped ones. Comments were written by a model, so the paper shows no need for a person to write them. It studies no skill files (authors' limitation).

## Human steering (2611.37759)
178 steering messages, median 10 words. Checkable rules held after one statement; judgments on where to spend compute and effort had to be repeated (-09). Reading official results helped most: one noticed zero-valued metric preceded the largest traced gain. Cause rests on the authors tracing their own campaign, with no run without steering (-10). Days 16-18 gained a lot on 7 messages.

## For 12 procedures with 7 to 30 cases
None of the three tests a person against a loop on keeping the same library over time. "What people do better" is therefore weakly evidenced.

Our reading, where minutes pay, in order:
1. Read real outcomes and ask what the cases or scores cannot see, such as a measure that never moves. Evidence: one case study.
2. Confirm that a logged success or failure was real before it changes a procedure. Evidence: ablation on entry counts, not on task scores; that a person must do it is inference, since a test can.
3. State a checkable rule once and turn it into a check. Spend nothing on repeating it.
4. Make the loop record, per rule, the failure, the guess and the later result; the person only corrects wrong ones.
5. Approve removals one rule at a time, after running cases that exercise that rule. Inference: a gate over other cases cannot see the loss. A wholesale rewrite is the risky form.

Not worth much: hand-authoring more skills from experience. With 7 to 30 cases one case is 3 to 14 points, so small gains should not be accepted on score alone (inference from arithmetic).
