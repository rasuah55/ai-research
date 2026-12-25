# G4: signs that a result falls short, overclaims or costs more than it changes (S36)

## 1 Answer
Yes, but no single sign does it. The faults show in different places:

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
- A watcher that speaks up, live at Meta: 5% fewer tokens, 4% fewer human interventions (Feb 2026) [4].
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
- Free signs (312 cases, 16% objections): 27% after a message with words like "still", "not" or "why", else 13%; 24% after a change, else 11%; 27% after a failed step, else 14%. Good for choosing where to look, not as verdicts.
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

## The ideas
"Open" is what would still have to be found out.

- **28** Several scorers: similar models share errors, so votes add little. Open: scorers of different kinds on our work.
- **29** Checklist written once: concrete questions helped in [1], not in my test; Haiku with one flagged everything. Open: a list written per task.
- **71** Second model by where it fails differently: fits [6], where overlap mattered. Open: our own error overlap.
- **74** Restart from a clean page: supported for reasoning [8]. Open: coding and writing, and from which size of error.
- **78** Proof first: supported by reason; "untested" was the commonest finding. Open: effect on end results.
- **94** Three bands: use kinds of evidence, not scores, as the bands. Open: whether the sorting holds.
- **95** Check a score against known answers: needed; my checkers failed exactly there. Open: enough cases of the person's own kind.
- **96** Disagreement decides what is checked: no help here; the two Sonnet checkers mostly flagged the same cases (21 and 14 of 24). Open: with another maker's model.
- **97** Mix makers: as a second reader, better than the same model twice; not proven better alone. Open: worth outside coding.
- **98** Simpler tools first: yes for counting and choosing where to look; a one-number forecast by Haiku was barely better than chance (AUC 0.63). Open: a trained classifier.
- **113** Neutral purpose: not tested here. Open: whether it lowers overclaiming.
- **114** Receipts: best supported idea for overclaiming [1, 3]. Open: how much code alone catches.
- **115** "Not found" as a claim: fits; one test case claimed CSV contents after a search that found no CSV. Open: how often.
- **116** Not searched, unreachable, unsettled, contradicted: use it; "untested" and "wrong" need different actions. Open: whether workers label truthfully.
- **117** The one fact that would overturn it: sensible as the question at a spending mark. Open: catches compared with a general check.
- **121** Checker sees evidence before the verdict: supported by earlier findings on anchoring; a fresh view alone gained little [6]. Open: effect of order here.
- **122** Another maker checks: see 97; a light model isn't worth it.
- **123** One pass for what is missing: silent omissions were few but serious among the flags. Open: compared with a general look.
- **124** Check unflagged work: needed, since silence isn't approval. Open: what share.
- **125** Written, tested, seen working: strongly supported, nearly free. Open: whether it stays honest over time.
- **126, 127** Stop when enough, or when the next step won't change the decision: right rule, but models follow stop rules only partly; code must end it. Open: what is lost.
- **129** One follow-up for a named gap: supported; more rounds bring more false alarms. Open: the exception for long work.
- **130** Stronger model on hard signs: supported; failed steps and corrections doubled the objections. Open: whether the stronger model then does better.
- **131** Cheapest fitting correction first: my judgment, yes: test, then a line of doubt, then a fix. Open: a comparison.
- **132** After no progress twice, change something: plausible with [8]. Open: whether two is right.
- **138** Last present, first absent: useful for lost requests if records are complete. Open: untested.
- **139** Which part failed: worth asking at the second objection. Open: whether models name it correctly.
- **149** Trivial task, false premise, unanswerable question: keep in any test, to measure needless flags. Not used here.
- **150** Unfamiliar work, checks first: the biggest gap; nearly all evidence is coding.
- **153** A rare serious mistake outweighs the average: look before hard-to-undo steps. One case was that kind: changes thrown away unasked, then "undo". Open: how rare.
- **154** Bending to preference or peers: not tested here. Open: whether a worker gives in to a wrong finding.
- **170** Start plain, add on outside signs: supported by the sum above and [5]. Open: tuned triggers.
- **171** Outside drift check: names about half the coming objections, with many further flags. Open: benefit when acted on.
- **172** Decide the worth beforehand: reasonable as a spending mark. Open: how well worth can be guessed.
- **173** Go back over all suggestions after a clue: fits step 5. Open: untested.
- **174** Hazy memory: untested; combine with dated facts. Open: how to query without nagging.
- **175** Answer the worry: only the next message shows it reliably. Open: whether naming the assumed worry prevents objections.
