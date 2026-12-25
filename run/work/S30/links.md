# How the ideas connect

Numbers refer to `run/packets/round-2/ideas.md`. Links without a source are my judgment.

## One idea in several wordings

- **Noticing must come from outside.** 28, 29, 62, 64, 114, 121, 130, 170 and 171 share one shape: something other than the worker decides that something is wrong. It splits three ways: code counts, a cheap model answers small questions, a stronger one judges. [An outside monitor of this shape](https://arxiv.org/abs/2612.06122) removed every unrequested file and took passed checks from 84 to 99%, with 29% of the strong-model calls of reviewing each turn. (Small tasks, drift planted on purpose.)
- **One record.** 4, 5, 26, 38, 103–106, 108–111, 166 and 167 all ask that nothing be retold. Code can keep the person's messages and the tools' results word for word. The diary, shared board, handover, memory and audit trail then become views of one file.
- **Start plain, add on evidence.** 9, 42, 85, 126–132, 146, 170 and 172 are one rule about spending: the extra step must be triggered, and it must end.
- **The process decides, not a model.** 3, 6, 44, 73, 77 and 101 are one idea. Where code held the state of a job, success went [from 38 to 98%](https://arxiv.org/abs/2609.25686).

## Pairs that change the design

- **171 needs 105.** An outside reader can only compare with the person's exact words if code copied them. A month of messages costs a cheap model about a cent to read, so they never need shortening at all. Problem 3 disappears for the one text where it matters most.
- **93 makes 171, 19 and 21 cheap together.** The outside call is already paid for. The same call can say whether the person just corrected something, which procedures fit, and what else the subject is called. One glance, many small questions.
- **170 supplies the moment for 11–23.** A plain question never uses a tool. The first real tool use is the free sign that a task has stopped being plain, so choose procedures then, not at the prompt. Choosing from outside also cures the usual failure, [loading nothing](https://arxiv.org/abs/2610.18522).
- **74 joins 23 and 171.** What should happen after drift? One model that got a request in pieces scored 59, 77 when the pieces were repeated at the end, and [91 when they came as one fresh message](https://arxiv.org/abs/2505.06120). So the second correction should be a fresh session with the person's words and the checked facts, without the old draft. That also removes the pull of the earlier answer (5, 121).
- **33 is solved by the person's next message.** People already correct AI without being asked. Those messages mark lapses, with no rating and no audit. They are [noisy as a learning signal](https://arxiv.org/abs/2507.23158), so they may propose a change, never prove one. That needs 141, 142 and 151.
- **166 splits learning in two.** About what they mean, the person is the authority: keep it at once. About how to work, nobody is: test it first. Mixing the two is how a passing suggestion becomes a rule (problem 2).
- **124 covers the weak spot of 170.** If only flagged work is checked, misses stay invisible. Checking one unflagged piece in ten shows how often the glance fails.
- **78, 133 and 41 join.** Say what would show the job is done, before the work, from the person's words, in a session that doesn't do the work. Tests grounded in the stated rules were right [38 points more often](https://arxiv.org/abs/2607.06636).
- **114 feeds 171.** A reader who sees only the final text can't tell a tested claim from a hopeful one. It needs the list of what really ran.
- **134 orders the checks:** code, glance, reader, fresh start. Each runs only if the one before it gave a reason.
- **138 needs the one record.** "Where was it last present?" is a search if everything was kept, and a guess if not.

## Where one covers another's weak spot

- A cheap glance raises false alarms; 137's rule for people also fits models: the stronger reader may answer "nothing to do", and only then is the worker disturbed.
- Cheap helpers miss things invisibly (8). Give them work where a miss shows itself (1: running, building, testing) or where every hit is quoted.
- Advice can't undo a deletion. In the same monitor study, 13 of 16 watched sessions still ended badly there. So 73, permissions held by code, must stand before the act.

## Can't both be right

- **3 against 4 (a queue, or one long session).** Decided by dependence (72): carry on while steps build on each other; start fresh where only checked results carry over. [Our sums](../../../streams/05-shrinking-ai-context/report.md) say a retold handover rarely pays, but one kept by code does.
- **7 against 109 (nobody sees everything, or hand over the goal).** Everybody gets the goal; only judges are kept from earlier verdicts and from the reasoning.
- **10 and 28 against 7's evidence.** [Nine judges were worth about two](https://arxiv.org/abs/2605.29800). Many *questions* to one judge stay; many judges on one question go.
- **41 against 78 (hide the test, or write it first).** Show the worker what must be true; keep back what the reader will probe.
- **57 against 124.** Both hold if the random look is rare.
- **58 against 147.** Big steps for building, single changes for measuring.
- **69 against 70 (simple goal, or fixed role).** A goal plus one limit: what must come back, and what not to touch.
- **34 against 59.** Collecting runs by itself; changing the rules doesn't.
