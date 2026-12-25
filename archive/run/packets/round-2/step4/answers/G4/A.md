# G4: signs that a result falls short, overclaims or costs more than it changes

## 1 Answer
Yes, but by no single sign:

| Fault | Best sign | Who and when |
|---|---|---|
| Claims more than was found | The record contradicts the claim or doesn't carry it | Code for what can be counted, a fresh strong model for the rest; before the answer goes out |
| Doesn't work | Running or opening the thing itself | The worker, after its last change |
| Isn't what was meant | The person's next message; before it, only weak hints | Worker and code, at once |
| Too much work | Spending without a new fact, passed check or changed decision | Code counts and stops |

**Do this:**

1. **Worker, every answer, no extra call:** for each claim the person will act on, make clear whether it was *seen working*, *read* or *assumed*. If a cheap test exists, run it. Name what was asked and not done.
2. **Code, free:** compare counts ("all 17 files") with the steps, find quotes in their source, see whether anything ran after the last change.
3. **Look only where faults are likelier or dear:** the person has just corrected something; something was changed and called done; a step failed; before anything hard to undo; before long work is used. Plain questions get step 1 only.
4. **Sort the findings:**
   - *Contradicted by the record*, or *a request silently missing*: back to the worker once, with quotes; it fixes only that.
   - *Never tested*: not an error. Run the test or say it is untested; don't rewrite.
   - Anything else: drop.
5. **The person objects:** keep the exact words and recheck other results resting on the same misreading. **At the second objection to the same thing, stop patching:** reproduce the fault, then give a fresh session the person's words, the present state and what is ruled out, without the failed reasoning.
6. **Many sittings:** store each fact with date, source and what rests on it. Recheck those the next decision needs; if one changed, reopen what rests on it.
7. **Too much:** at a spending mark, ask which result of the next step would change the answer. If none, or after two marks without anything new, code ends the search and the worker delivers with its gaps named.

Don't rely on a model's own confidence, a small model as judge, votes of similar models, or the person's silence.

## 2 Evidence
Papers opened; "abstract" means only that was read.

- 37% of 435 real coding reports held an untrue claim, mostly overstated success. Checking claims against the record with concrete questions: precision 91%, recall 87%; simply asking for untrue claims: 79%, 60% (GPT-6 Astra, Nov 2026) [1].
- 20,574 real sessions: 91% of visible repairs needed the person's pushback; trouble in one session made it likelier in the next (52% against 34%) (Aug 2026) [2].
- 12 agents, including Sonnet 5 and Opus 5: files not all read in 68% of runs; 80% of those reports misled. The tool log shows it (Sep 2026) [3].
- A watcher that speaks up, live at Meta: 5% fewer tokens, 4% fewer interventions (Feb 2026) [4].
- An accurate critic (AUROC 0.94) changed success by 0 to −26 points where success was common, +2.8 where it was rare (other makers' models, Feb 2026) [5].
- Planted errors: a fresh reviewer was not significantly better than the same session (F1 29%, 27%). Adding another maker's found more than the same model twice (57%, 43%); a light one brought nothing (Oct 2026) [6].
- Developers rejected 56% of 31,073 automatic review comments [7].
- Failed attempts left in view cost 10–20% in reasoning; outside feedback didn't cure it (11 models, abstract, Mar 2026) [8].
- When a later event silently outdated a remembered fact, the best model was right 55% of the time (abstract, May 2026) [9].

## 3 What I tested
Open, real Claude Code logs of others, worker Opus 4.5–4.7 [10]; 48 cases cut just before the person's next message, half of them objections. Limits fixed first (`test/PLAN.md`): name the coming objection in ≥40%, flag ≤25% of the others. Cost about $5.

| Checker | Flags before objection | Flags otherwise | Names the objection | Per look |
|---|---|---|---|---|
| Today's look, Sonnet | 23/24 | 15/24 | 11/24 | 3.3¢ |
| Claims against record, Sonnet | 21/24 | 15/24 | 10/24 | 3.0¢ |
| Same, Haiku | 24/24 | 24/24 | 9/24 | 0.3¢ |
| "What will they object to?", Haiku | 11/24 | 6/24 | 9/24 | 0.1¢ |

- **All fail:** the first three flag too much, the last names too little. But flags without an objection aren't all false. Of seven I compared with the record, five held. In four cases the next message asked about the very point flagged ("Will this definitely solve it?").
- 28 of the look's 39 findings before objections were "unproven": it mostly notices *untested*, not *wrong*.
- Usually missed: rules the person hadn't spelled out.
- Free signs (312 cases, 16% objections): 27% after a message with words like "still", "not" or "why", else 13%; 24% after a change, else 11%; 27% after a failed step, else 14%. Good for choosing where to look.
- Sum: at 16% faults, 100 looks repair about 5 answers and spoil 2–8, assuming 3–15% of flags on sound answers do harm. At 45% faults, looking pays.

**Can't show:** whether acting on findings helps; non-coding work; other people (one wrote most of the logs). A model proposed labels and judged matches; I read them, not blind. The shortened record adds "unproven" flags.

## 4 Against it
- My claims checklist did no better than today's look, despite [1].
- Step 4 is untested.
- Fewer looks miss quiet faults, which the person won't report either.

## 5 Doubts
**Unknown:** whether the same session, a fresh one or nobody makes best use of a finding; what early stopping loses. **My judgment:** the triggers in step 3, "second objection", "two marks", no look at plain answers.

**Would settle it:** 100 results with a finding, each continued three ways (same session, fresh one, finding withheld), end results judged blind.

## 6 Elsewhere
- Capture: a log with missing messages makes a look see faults that aren't there.
- Asking: unspoken rules need an early example, not a later check.

## Sources
1. https://arxiv.org/abs/2611.25760
2. https://arxiv.org/abs/2605.29442
3. https://arxiv.org/abs/2609.20812
4. https://arxiv.org/abs/2602.17037
5. https://arxiv.org/abs/2602.03338
6. https://arxiv.org/abs/2610.01471
7. https://arxiv.org/abs/2607.03316
8. https://arxiv.org/abs/2602.04288
9. https://arxiv.org/abs/2605.06527
10. https://huggingface.co/datasets/peteromallet/my-dataclaw-data, https://huggingface.co/datasets/A99311/my-dataclaw-data, https://huggingface.co/datasets/tillg/dataclaw-tillg (MIT licence)

