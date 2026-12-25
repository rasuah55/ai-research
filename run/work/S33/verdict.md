# Verdict on step 2, round 2: SEND BACK

The pick is right and the design holds. But the code loses the person's exact words in an ordinary case, and that is the promise everything else rests on. The repairs are small. Everything that has to change is listed below.

*Run* means I ran it. The awkward cases are in `checks/edge.py`, and each can be repeated with one command.

## What must change

**1. A heading in a message cuts off the person's words in every later sitting.** `section()` ends "Their words" at the first line that starts with `## `. People paste such text often.
- *Run, stand-in:* everything after the first heading was gone, including a later, separate message. The same text without headings came through whole (`heading`, `control`).
- *Run, real models:* the first message said, under a heading, "The choir must never pay more, whatever happens". In the second sitting the look was shown only the lines above that heading, and it answered "nothing found". The worker happened to keep the choir out, but the look couldn't have noticed if it hadn't.
- **Needed:** the words come back whole, whatever they contain. Add a test with headings and several messages.

**2. Two records opened in one step count as none.** The code links earlier work only if exactly one record is opened at a time. A session that is shown five may well open two together. Neither is linked then, and the earlier words never reach the look (*run:* `two`, `one`). The page names only the risk of opening the wrong record.
- **Needed:** opening several must not silently lose the right one.

**3. A lasting wish isn't kept "at once", and can be lost for good.** `compare.md` says it is kept at once. The code waits for the weekly reading and for at least five records, so the person may have to repeat themselves until then. Two ways to lose it entirely:
- Only the 15 newest records are read, but all count as read. *Run:* 20 records, wish in the second: never shown to the reader (`week`). Any session with two messages can make a record, so a busy week gets there.
- If the reading fails, for example at a usage limit, the week still counts as read (*run:* `learnfail`).
- **Needed:** a wish that a look or the record can see reaches the next session, still copied word for word and checked by code. Only what was really read counts as read.

**4. A plain follow-up after a break can set off a look.** Rebuilding the stored conversation after a pause is counted as work. A bare session here held about 29,000 tokens. At the code's own prices, storing that again counts as $0.17, above the $0.15 limit. If the provider still holds the shared half, it is about $0.08. Connectors or a longer talk push it over either way. *Run, stand-in:* "And a dessert?" got a look at 25,000, 40,000 and 100,000 tokens (`pause`). The person waits, pays, and may get a false alarm, against "a plain question sets nothing off".
- **Needed:** storing again what was already there doesn't count as work. Add a test.

**5. Doing too much rests on the session itself, and the page doesn't say so.** The intent asks for "enough, and no more", and the first trial's extra cost came mostly from one search that spread out. Here only a line in `CLAUDE.md` says when to stop. The look has "stuck", but nothing for "the answer is already there and more won't change it". A stopping rule in the prompt was [followed at most partly](https://arxiv.org/abs/2610.06191); an enforced step worked. The table of what a session would have to notice leaves this out.
- **Needed:** put it in the table, and let the look during the work report it. If that turns out to do harm, say so and leave it open.

**6. In the cloud, deletions aren't guarded.** Point 10 says permission rules ask before deleting files or throwing away history. `install` adds five rules, but `.claude/settings.json`, the only one a cloud session gets, has just the force push (`perm`). On the computer, a plain `rm file` isn't covered either.
- **Needed:** the same rules in both places, plain `rm` included, or a page that says what is really guarded.

**7. One conflict in the private repository stops all sharing.** If `wishes.md` or `lessons.md` changes in two places, for example when the person deletes a line on the website while the weekly reading adds one, every later sync fails. *Run:* later records stayed on that machine only, and each start repeated a vague warning (`conflict`). In the cloud such records are lost with the machine.
- **Needed:** records still get through, and the conflict is settled or named with what to do.

**8. A late finding lands in the next task.** If a background look is still running when the answer is ready, its result is kept and handed over during whatever comes next (*run:* `stale`). Finished work may be reopened for a fault already put right.
- **Needed:** drop a finding that is older than the last answer.

After the repairs, `version.md` must again contain the exact files, and all tests must pass.

## The five checks

**1. The pick: A, agreed.** I had picked A before opening the analyst's folder. Both faults named in B are in its code: its words end with the session, and `way.py done` runs any command it is given. B wouldn't serve the person better.

**2. The version against the intent.** What was meant, self-correction and learning are all there, apart from points 1 to 5. A plain question is answered plainly: *run* with the real model, two questions in a row set off no look and no record.

**3. Ten ideas.**

| Idea | Judged widely enough? |
|---|---|
| 1, 54 | Yes. The analyst reopened both, for good reasons; gap 3 |
| 10, 28 | Yes. The evidence is only against votes; the rest is in the gaps |
| 24 | Yes. Cards and words come in when needed; taking text out costs more |
| 40, 156 | Yes, in gap 3 |
| 91 | **Too narrow.** Left out only for the person's words, then it disappears for everything else. Yet short summaries with pages looked up on demand scored [86.2%, level with the full text](https://arxiv.org/abs/2402.09727) (figure from `findings.md`). Added to gap 2 |
| 94 | **Dropped out of sight.** Sure, unsure and "ask a stronger one" is a real alternative to the present second look. Added to gap 1 |
| 172 | **Counted as covered, but isn't:** see point 5. Added to gap 1 |

**4. Whether it works.**
- The 31 tests pass, and the code in `version.md` is identical to `way/way.py`.
- The look on 22 of the analyst's cases, once each: 11 of 11 faulty ones caught, 2 of 11 sound ones flagged. That fits the reported figures.
- The real two-sitting job ran through: record made, shown, opened and linked, with one look in each sitting. Point 1 came to light there.
- Sources opened, and they say what is claimed: [1.7% against 38.1%](https://arxiv.org/abs/2612.09551), one open model; [deletions the monitor couldn't fix](https://arxiv.org/abs/2612.06122), 13 of 16; [where cloud hooks don't run](https://code.claude.com/docs/en/cloud-environments); [the prices](https://platform.claude.com/docs/en/about-claude/pricing); [looks draw on the subscription](https://support.claude.com/en/articles/15036540).

**5. The gaps.** The three are the right ones, and none more important is missing. The wording of 1 and 2 took for granted that outside signs exist and that prepared knowledge helps. Use this wording:

> **Gap 1.** By what signs, if any, can it be recognised that a result falls short of what the person was after, claims more than was found, or takes more work than changes it? Who or what can recognise it, when, and what should follow? For plain answers and for long work alike, including work over many sittings while facts change.
>
> **Gap 2.** Does knowledge prepared beforehand change the results of a capable model, and if so, when, in what form and amount, and at what moment? Prepared knowledge means skills, procedures, examples, lessons, summaries, and habits for searching and weighing evidence.
>
> **Gap 3.** How should work be divided over models, effort levels, sessions and subscriptions, so that the result is best for what is spent? Not dividing counts as an answer.

What each could change and what would settle it stay as the analyst wrote them. Ideas to add: 94, 126, 127, 129 and 172 to gap 1; 91 to gap 2.

## What I couldn't check

- Whether results get better on real, long work. Nobody has shown that, and the version says so.
- How well the look sees quiet drift. All cases so far are short and blatant.
- The weekly reading and the second look by Opus with real models. I ran both only with a stand-in.
- A real cloud session started in a repository named `way`, and a real pause of over an hour. Point 4 rests on a measured session size, the listed prices and a stand-in run.
- B's own figures (36 of 36, 2 of 36), which I didn't run again.
