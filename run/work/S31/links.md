# How the ideas connect

Numbers refer to `run/packets/round-2/ideas.md`. Only connections that change the design are here. Unlinked statements are judgment.

## One idea in several wordings

1. **Something outside the session sets things off.** 44, 59, 73, 101, 130, 170, 171. The orchestrator can be plain code, because most of what it does is count, copy and compare. It needs a model only to judge.
2. **Exact words are carried by code.** 92, 103, 105, 106, 108, 109, 110, 111, 166. One record that models read and point into, but don't retype.
3. **Judge once, ask many times.** 29, 62, 64, 78, 93, 99. The strong model turns a judgment into a question. A cheaper one asks it from then on.
4. **Clean eyes.** 7, 23, 25, 74, 113, 121. Whoever judges or retries shouldn't inherit the path that led there.
5. **Nothing extra is a real choice.** 42, 85, 90, 126, 127, 169, 172.

## Connections that change the design

**171 is worthless without 105.** A judge spots departures from what was asked (AUROC 0.81 to 0.83) [only if the lost requirement is in its input](https://arxiv.org/html/2612.26947). So the person's words must be saved by code from the first message, before anyone knows whether the work will be long. Round 1 let the working session save them, and only once it had decided the work was long.

**170 and 73 together answer "when".** In one coding study, [rules in code decided when, and a model was asked only then](https://arxiv.org/html/2608.06701). That solved 34.1% of tasks, against 28.8% when the same adviser looked at fixed intervals and 21.8% with none. The timed adviser also lost 16 tasks that plain runs had solved. The triggered one lost 2.

**114 and 119 cover the weak spot of 123 and 171.** Fresh reviewers raise [about two false alarms per real error](https://arxiv.org/abs/2603.12123), and [rewriting on feedback breaks what was right](https://arxiv.org/abs/2601.13217). If every finding must quote the person *and* the work, code can throw out invented ones before the worker sees them. It can't throw out a misreading.

**21, 29, 80, 92 and 142 are one loop.** A correction becomes a lesson, the lesson becomes a question the outside look asks, and the failure stays as a test. The reason is a measured gap: [rules given as text were followed 55% of the time, the same rules with checks 70%](https://arxiv.org/html/2606.13174). This is the best answer found to "written down and not used".

**14, 19, 24, 25, 86 and 170 make a library cost nothing until it's needed.** The usual failure of a library is [loading nothing](https://arxiv.org/abs/2610.18522), because the busy session must think of it. If code waits until a request has proved not to be plain, and a separate cheap call then chooses, plain questions never pay for it and busy sessions can't forget it.

**57, 94 and 134 meet an old formula from computing (83).** How often to save a long calculation depends on what saving costs and how often things fail. The same sum says how often to look: often if looks are cheap. So the price of a look, not the importance of the task, sets the rhythm. Nobody has to guess how long the work will be.

**95, 96 and 124 get their answer key free.** Each time the person corrects something no look had flagged, that is a proven miss. Each finding that evidence refutes is a proven false alarm. The checker gets checked without asking the person for ratings.

**118 and 173 need a list, not a favourite.** Going back over earlier candidates works only if they were kept. Code keeps every suggestion the session made, and the look asks whether an earlier one fits better.

**9, 76, 66 and 130 share one switch.** Work runs at a middle effort. A hard sign (the same failure twice) sends the one narrow step to a fresh, high-effort helper, and the first worker finishes.

## Ideas that can't both hold everywhere

- **One long session (4) or fresh ones (3, 74)?** A chain of dependent steps stays in one session: rereading is cheap. Judging and retrying go to a fresh one.
- **Condense for the brain (2, 67) or copy exactly (105)?** Condense bulky material, never the ask, decisions, numbers or limits.
- **One shared board (104) or no contact (7, 121)?** Share facts and words. Hide verdicts.
- **Agreement (10, 28) or disagreement (96)?** Nine judges were worth [about two](https://arxiv.org/abs/2605.29800). Agreement buys almost nothing; a disagreement shows where to look something up.
- **Learn which skill works (33) or no self-tuning (34)?** One person makes too few cases for statistics. So: no tuning while running, and changes only between jobs, from real failures.
- **Bigger steps (58) or one change at a time (147)?** Build big. Change the way of working in single steps, or nobody can tell what helped or follow it.
- **A model from another maker (97, 122) or little attention spent (137)?** Without extra money it costs the person copying and pasting. Only for a costly judgment nothing can test.
