# Three cards, the conflicts, and what could still change an answer

"Own test" means mine for this step: `way/checks/`, about $5 of model use in all. A and B are the two answers to each question. Sources marked *opened* I read in part myself; the others are taken from A or B.

## G4: by what signs is a bad result recognised?

**Answer.** No single sign works. Best is the person's next message, which code can have read at once. For overclaiming: hold each claim against the record. So: the worker shows what it saw, read or assumed; a fresh model looks when someone objected, or when enough was spent; a second objection to the same thing ends the patching and brings a clean helper.

**Evidence.** 37% of 435 real reports held an untrue claim; a check against the record found 87% at 91% precision ([2611.25760](https://arxiv.org/abs/2611.25760), opened). 91% of visible repairs needed the person's pushback ([2605.29442](https://arxiv.org/abs/2605.29442), opened). A and B, on different real sessions, both found that no checker passes. Own test, 48 of A's cases: Sonnet named the coming objection in 10 of 24; it said something in 20 of 24 with an objection and 13 of 24 without; leaving out "untested" alone, 11 and 6. Opus named 5 of 12, Sonnet 5 on the same. Haiku read 24 of 24 real objections and raised none of 24 others, but a model had made those labels.

**Doubts.** Whether acting on a finding helps is unknown: an accurate critic moved success by 0 to −26 points where success was common ([2602.03338](https://arxiv.org/abs/2602.03338), opened), a live one saved 4% of interventions ([2602.17037](https://arxiv.org/abs/2602.17037), opened). Nearly all evidence is coding. "Second objection" rests on [vendor advice](https://code.claude.com/docs/en/best-practices).

**Elsewhere.** Fewer looks make division (G6) and knowledge (G5) carry less checking.

## G5: does prepared knowledge help?

**Answer.** Yes, when it is specific, right, and something the model lacks and can't cheaply find: a convention, a trap, an exact specification, the person's own wishes. General advice changes about nothing. So start with none. Admit an entry only after a repeated failure and a repeated test; look up what changes; drop it when the bare model passes.

**Evidence.** Curated skills +18.2 points with Opus 4.7, self-written −8.1 ([2602.12670](https://arxiv.org/abs/2602.12670)). 92 of 98 public skills without detectable effect ([2603.15401](https://arxiv.org/abs/2603.15401)). Constant rewriting took one model from 100% to 54% ([2605.12978](https://arxiv.org/abs/2605.12978)). Anthropic removed over 80% of its standing instructions "with no measurable loss" ([post](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), opened). A: Haiku with the fitting skill 98% for $0.010, Opus without 90% for $0.118. B: of nine failures four vanished on repeating; only two were missing knowledge. A and B share the first source; the rest is separate.

**Doubts.** Tests had an exact answer; open judgment is untested. One study credits steadier procedure for 65.7% of the gains and missing facts for 4.5% ([2608.14036](https://arxiv.org/abs/2608.14036)); if that holds for strong models, tested procedures deserve more room. Few people repeat the same work often enough to learn from it.

**Elsewhere.** With the right entry, a far cheaper model can do a repeated, checkable step (G6). A look needs the person's wishes, not lessons (G4).

## G6: how should work be divided?

**Answer.** Not at all by default: one session, Opus at medium effort, planning included. Exceptions: long reading goes to one Sonnet helper that returns exact passages; many independent pieces go to one Sonnet call each, started by code; Haiku only where code can check it; a clean session after repeated failure, on a new task, or when a long conversation has gone cold. No adviser, separate planner or panel.

**Evidence.** Effort first: low effort with failures redone at high solved about 97% at $0.17, all at high 95.3% at $0.29; but low lost 13.3 points on research and 34 on finding defects ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), opened). Alone with a second attempt beat delegating by 3.9 points ([2612.09314](https://arxiv.org/abs/2612.09314), opened). A's test: Sonnet by file 20 of 20 faults for $0.53, Opus whole 18 for $0.89, Haiku 9. B's: a plan for a weaker model cost more than Opus doing the job.

**Doubts.** A and B lean on the same vendor page, measured mostly on Opus 5.5. A never ran Opus at medium on the whole job. Its files fit one context, where the vendor's own rule says not to split. Nothing covers weeks, or work other than code.

**Elsewhere.** Helpers' spending must count, or the looks (G4) come too late. A clean helper must get the present files, not start from zero.

---

## Where answers contradict each other

| Conflict | What I found | Would settle it |
|---|---|---|
| **G6: when to split.** A: more than three pieces that each need full attention. B: only when the parts exceed one context | Different aims: A gains coverage (20 against 18 and 17), B avoids cost. Two or three faults can be luck. I took A's way with a higher bar, "ten, not three", since nothing was measured between 3 and 10 | The same 5, 10 and 20 pieces, whole with Opus medium against by piece, three runs each |
| **G4: is a claim check good enough to be routine?** 91% precision in the paper; in A's test a claims list flagged 15 of 24 answers nobody objected to | No true contradiction: the paper judged against the record, A against whether the person objected. Five of seven "false" flags that A checked held. "Correct" isn't "worth stopping for" | Whether acting on it improves results |
| **G4: restart or go on?** Continuing beat restarting in 216 of 224 settings; the vendor says start afresh after two failed corrections | [2610.35971](https://arxiv.org/abs/2610.35971) (opened) restarts from nothing. Recovery that kept the state did better than a cold restart (71.8% against 66.8%). So: a clean head, but the files as they are. `fresh` works that way | The same second objection handed to the same session and to `fresh` |
| **G5: early or late?** A: before the first draft, late costs 1.5 to 2 times as much. B: late repaired as much | Both true: equal result, higher price. B rests on two cases. Without a library it decides nothing now | Not worth settling now |
| **G5 against the old version:** a weekly lesson written by a model | Self-written entries −8.1, rewriting harms, and one failure is often chance. The person's own words are the exception: nobody but they can know them | Whether the same mistake returns at all, which use will show |
| **G4 against G4:** look seldom, yet silent faults stay silent | Real, and not solved. The person won't report what they don't see | Reading a sample of unflagged, finished work |

## What new evidence could still change an answer

- **G4: one thing.** What happens after a finding. At least 100 results with a finding, each continued three ways (same session, clean helper, finding withheld), end results judged blind. If acting gains nothing, all looks go and only the reading of objections stays. If it gains clearly, the limits come down. More counting of signs would not change the answer: A, B and I got the same picture on different data. Neither A, B nor I found such a comparison published, and a real one costs far more than this step's budget. So another look at sources is unlikely to help; use or a paid test would.
- **G5: none** that changes what to do on the first day. What happens after months of use can only be seen in use.
- **G6: nothing that changes the default.** Whole-job Opus at medium against pieces, on 5 to 20 pieces, would set the bar for splitting. That is a small test (about $5), and it moves one line.
