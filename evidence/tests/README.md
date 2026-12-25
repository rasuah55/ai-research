# Tests 1 and 2: design

Written and saved before the first real run. The pass marks don't move afterwards. **The outcome is on [one page](../results/Tests-1-and-2.md).** The score sheets are the `.txt` files next to the scripts.

**Shared set-up.** Claude models only, in the cloud. Every question is a separate short call with no tools and no memory ([ask.py](ask.py)). Claude Code 2.1.358, list prices. Together the runs stop at $14.

## Test 1: can Haiku be a good enough check?

- **Material:** 50 passages from 50 sources. Each comes with a correct claim and the same claim with one fault, so 100 claims. 30 faults are planted, in papers drawn at random: 10 changed numbers, 10 flipped directions, 10 dropped or changed conditions. **20 are real:** mistakes our own reports made, found by the second reading.
- **Practice and scoring:** 10 pairs, drawn by script, are for repairing the checklist. The other 40 pairs (80 claims) give the score.
- **Haiku 5.5, three ways:** a plain question; a checklist written by Opus 5.6, one line per call, where one "no" rejects the claim; the same checklist after Opus has repaired it once on the 20 practice claims. Opus writes three checklists, each without seeing the others, because one could be lucky. Their average counts.
- **Effort:** Haiku at low. The plain question is also asked at high effort, as a fourth way.
- **Yardsticks:** Sonnet 5.6 and Opus 5.6 at low effort, plain question.
- **Runs:** plain questions three times (Opus twice), each checklist once.

**Pass marks**

1. A Haiku check becomes the standard gate if it catches at least 82% of the faulty claims and rejects at most 30% of the correct ones. Both numbers come from [report 08's sum](../../streams/08-strong-brain-cheap-workers/analysis/redo_check.txt).
2. Checklists are dropped unless the repaired one judges at least 10 points more claims correctly than the plain question at the same effort, on average over the three.
3. Real and planted faults are reported apart. If the check passes only on planted ones, it has not passed.

If every Sonnet and Opus run disagrees with our answer key on a claim, the passage is read again. A claim with a wrong key is left out, and the result is given both ways.

## Test 2: how often does the same question flip, and does a retry help?

- **Material:** 40 papers cut to about 15,000 tokens, one question each with one exact number as the answer: 10 facts in the text, 10 table cells, 10 two-step sums, 10 counts in a table. For tables, code worked out the answer.
- **Runs:** Haiku 5.5 at low effort ten times; Haiku at high effort, Sonnet 5.6 low and Opus 5.6 low five times each. The plan said two for the last two. Repeats turned out to cost almost nothing, and equal numbers make the comparison fair.
- **Checking:** by code. Right means the number matches the exact answer to its last digit. A share may also be given in percentage points.

**Pass marks**

1. A question flips if five runs of the same model are not all right or all wrong. If more than a fifth of the questions flip, comparisons with one run per case stop.
2. The retry formula from [report 03](../../streams/03-repetition-maths-cs/report.md) gets only the share right and how strongly two tries go together. It predicts how often a fourth try is right after three wrong ones. If it misses by more than 5 points, it is dropped.
3. If fewer than ten questions have three or more wrong answers, the set is too small to judge the formula. Then Haiku alone gets a second set of harder questions, made by script.

## Added after the first results

These change no pass mark.

- **Whole text instead of the passage (test 1).** The same 100 claims, each against about 15,000 tokens of its source. In real use nobody cuts the passage out first.
- **Does Haiku catch its own mistakes? (test 2).** Real wrong answers by Haiku at low effort go back to Haiku as "proposed answers", mixed with right ones. Written down before it was run.
- **Second question set (test 2).** It ran as planned, because only 7 of the 40 questions had three or more wrong answers. The second set had 5 such questions, so the formula is judged on both sets together: 12 questions. High effort was asked only about the questions that low effort got wrong. A third set, sums over whole tables, was tried on 40 questions. Haiku got 96% right, so it was dropped.
- **Two wrong keys (test 1).** Both among the practice claims, see `wrong_keys.json`. They were left out when Opus repaired its checklists. The score doesn't change.
- **Money.** Test 1 may use $5 instead of $4, test 2 $9 instead of $10. Together they still stop at $14.
- **Our own report lines (test 1).** All models caught every faulty claim, so the 100 claims can't show where Haiku stops being good enough. A [published test](https://arxiv.org/abs/2610.20634) was harder: a frontier model let through 14% of the claims its source didn't support. So Haiku also gets 200 lines from our own reports, as they stood before the second reading: 67 faulty ones, 133 right ones, none picked by hand. High effort, three runs, 15,000 tokens of the source. **Same mark: at least 82% caught, at most 30% of the right ones rejected.** If it fails, Haiku is a first sweep here, not the gate. Written down before it was run.
- **Result of that, and one last step.** Haiku failed the mark: 91% caught, but 63% of the right lines rejected. Written down before it was run: Opus at low effort gets only the passages that hold the evidence, about 1,900 characters, for the 67 faulty lines and 63 right ones. **Same mark, for Opus alone and for "Haiku first, Opus decides what it rejects".** Haiku also gets the same passages once, to see whether the long text was the problem.
- **How that ended.** Both missed the mark: Opus alone 90% caught and 40% rejected, the two together 85% and 32%. Haiku on the passages rejected 78%, so the long text wasn't the problem. The run stopped at its cost cap after 55 of the 63 right lines. Six passages were empty or incomplete; without those lines the two together reach 84% and 29%.
- **Left out of the self-check (test 2).** Two answers marked wrong that a careful reader could accept: a fair second reading of one question (q39), and one that only lost its decimal point (h017).
- **Total:** 10,505 calls, $14.11. The cap was passed by 11 cents, because 16 calls run side by side and the last ones had already started.
