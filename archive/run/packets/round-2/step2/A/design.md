# The way of working, round 2

**The change:** the working session no longer decides whether it has gone wrong. Code keeps the person's words, counts, and picks the moment. A fresh model, which sees the words and the work but not the reasoning, judges. A plain question sets nothing off.

Unlinked statements are judgment. What I ran is marked *run*.

## What exists

One private repository, `way`:

| Part | What it does |
|---|---|
| `CLAUDE.md` | The few things only the working session can do |
| `lessons.md` | At most 20 lines, each a question. Read by sessions and by looks |
| `cards/` | Library. First line: when to use it and when not. Starts empty |
| [`way.py`](way/way.py) | All the code, 290 lines, called by hooks |
| `.claude/agents/fresh.md` | A clean, high-effort helper for one hard step |
| `work/`, `cases/` | Written by code: one record per longer session; saved inputs of looks |

`way.py install` connects it to every folder on the computer. In the cloud, a settings file in `way` does the same for sessions started in `way` alone.

**The person** asks in their own words, says "continue …" for older work, and says what is off if something is. Setting up is once. They never start a check, rate anything or keep notes.

## What happens, and what sets it off

**1. Every message: the words are copied.** Code saves each one exactly, before anyone knows how long the work will be. Messages from machines are kept apart, so a suggestion can't become the person's requirement. This costs no tokens.

**2. After each step: code counts.** It reads the session's own record for money spent, steps and failures. It says nothing below the limit.

**3. After each $1 of work, or after a shortened conversation: a look.** It runs in the background on Sonnet and gets:

- the person's words
- the steps and their results
- the files as they are now
- earlier replies
- the lessons

It reports what was lost, added, unproven, missed or stuck, and "nothing" is a normal answer. Every finding must quote the person or the work. **Code drops findings whose quotes don't exist.** The rest reach the session at its next step, as open questions rather than orders. The same call picks at most two library cards, or none.

**4. When the session calls longer work done: one last look,** if $0.50 or more was spent since the previous one. If something is found, code sends the session back once. There is no second round.

**5. Three failures in a row:** code says so, names the `fresh` helper and makes a look due earlier. The first worker finishes afterwards.

**6. After a shortened conversation:** code puts the exact words back and names the full record, which can be searched.

**7. Longer work, or any reply the person answers:** code writes and pushes the record: words, what is still open, files, looks, last reply. A new session is told which work is open. If it opens that record, the first ask comes along into its looks. No session has to write a good handover.

**8. Once a week, if there is new material: one lesson.** Opus reads the records and proposes at most one, as a question a checker can answer. The gate is code:

- the look must miss the old mistake without the lesson
- it must catch it twice with the lesson
- it must stay quiet on two to four good cases

Otherwise the lesson is refused. When 20 are in, the oldest leaves.

## Why these choices

**Someone outside has to notice.** In 20,574 real sessions, only 9% of the episodes where an agent went against its user were visibly put right, and [91% of those took the person's pushback](https://arxiv.org/abs/2605.29442).

**Exact words come first.** A judge finds a departure [only if the lost requirement is in front of it](https://arxiv.org/abs/2612.26947).

**Code picks the moment.** In coding work this beat looking at fixed intervals and [broke far fewer runs that were going well](https://arxiv.org/abs/2608.06701). That study's signs were about being stuck. Lost meaning gives code no sign, so the money limit covers it.

**Lessons become checks.** Rules as text were followed 55% of the time, [with checks 70%](https://arxiv.org/abs/2606.13174).

**Why $1.** *Run:* I [simulated](way/rhythm.py) work that goes wrong at random. If that happens once per $10, $20 of work wastes $11.32 without looks and $3.38 with a look every $1. The best interval stayed between $0.50 and $4, while the rate of going wrong varied more than thirtyfold and the look's quality was halved. So $1 is a safe start. If things almost never go wrong, looks save little. All inputs are assumptions.

**Cost.** A full look is about 17,000 tokens, or $0.05 at [Sonnet's price](https://platform.claude.com/docs/en/about-claude/pricing). That is about 5% on top of longer work and nothing below $0.50. On a subscription it [draws on the same limits](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), not on extra money.

**One good model, moderate effort.** Work starts on Opus at medium effort. Trying low and redoing the failures at high effort [solved about as much for less](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) where results could be checked. Chains of dependent steps stay in one session. Helpers get bulky, separate work.

## Does it work?

*Run,* in this cloud environment:

- [18 mechanical tests](way/test.py) with a stand-in model pass, including the lesson gate.
- Two real sessions ran with the hooks on. The plain question set off no look. The small job, with the limit lowered on purpose, got one look, which correctly found nothing.
- [A probe](way/probe.py) with real models: five jobs with a planted fault, five sound ones, twice each.

| Look by | Planted faults caught | Sound jobs flagged | Cost per look |
|---|---|---|---|
| Haiku | 10 of 10 | 2 of 10 | $0.001 |
| Sonnet | 10 of 10 | 2 of 10 | $0.009 |
| Opus | 10 of 10 | 2 of 10 | $0.018 |

Sonnet's and Opus's flags were fair: my "sound" reply claimed to have checked a picture, and no step showed it. Haiku's were nitpicks. The cases were short, clear and written by me, so this shows that it runs, not how good it is.

## `CLAUDE.md`

> **Meaning.** Work out what the person is after, beyond the literal words, and give most of the answer to that. Ask one question only if two readings lead to different results and a wrong guess costs more than asking. Otherwise take the likelier and say so.
>
> **Need.** What would make this result wrong or useless, and what is the least that prevents it? If one plain step is enough, take it and stop. Ask again when something surprises you.
>
> **Knowing.** Look up what could change the result and you don't firmly know. Stop when more wouldn't change it. Hold each new clue against everything suggested so far, not only the favourite. Remembered details may be wrong. Before building, open or run each thing the result needs.
>
> **Ideas about how** are proposals, the person's included. If evidence is against one, say so once.
>
> **Helpers.** Work alone by default. Hand off only bulky, separate work, to the cheapest model that can do it. Quote the person's words and get back exact passages with their place.
>
> **Answering.** Result first. Then what is unproven or missing, and the one decision that is theirs. Where they must follow changes, make one at a time.
>
> **Money.** Ask before anything that costs extra.
>
> **Outside looks.** A program keeps the person's words and may send back findings. Settle each with evidence, not opinion.
>
> @lessons.md

`fresh.md` stays as in round 1. `.claude/settings.json` sets `"model": "opus"`, `"effortLevel": "medium"` and `way.py` on `SessionStart`, `UserPromptSubmit`, `PostToolBatch` and `Stop`.

## What it doesn't rest on

| A session would have to notice | Now |
|---|---|
| that work has become long | closed: code counts money |
| that it drifted, or claims too much | closed above the limit: a look |
| that a rule was forgotten after shortening | closed: code puts the words back |
| that it is stuck | partly closed: failures are counted; circling without errors is left to the look |
| that a lesson applies | closed above the limit: the look asks |
| that it should write things down | closed: code does |
| that a finding is wrong | **open.** The worker judges. Only invented quotes are stopped by code. |
| that a short answer missed the point | **open on purpose.** Checking each would cost every plain question. The person's next message becomes learning material. |
| that the ask was misread by both | **open.** Worker and look are related models. Only the person or a test in the world can show it. |
| anything where hooks don't run | **open.** [Project threads run none, nor do cloud sessions with several repositories](https://code.claude.com/docs/en/cloud-environments), nor other AI websites. There, only `CLAUDE.md` or pasted words help. |

## What is still to be found out

In order of how much the answer would change:

1. **How well does a look catch lost meaning in long, real work, and how often is it wrong?** Small test: replay finished sessions up to the point where the person objected, and equally many where they didn't. Results stay private.
2. **Do sessions handle findings well?** Test: give true and false findings on finished work; count repairs and damage.
3. **Can hooks run in every cloud session?** Small test: an environment setup script that runs `way.py install`.
4. **Can Haiku look?** It costs a tenth. Same test as 1.
5. **How often does work go wrong per dollar?** This sets the limit. The records will show it.
6. **When is a library card worth loading?** Research, then the lesson gate with cards.
7. **Would a look at the *plan*, before any work, catch misreadings sooner?** Same test as 1.

1, 3 and 6 can be worked on side by side. 4, 5 and 7 share the cases from 1. 2 needs findings from 1.

## My three weakest points

1. **The look itself is unproven on real, long work.** Everything leans on it. My probe was easy.
2. **The gate for lessons rests on few cases.** Two catches and two to four quiet ones stop gross mistakes, not subtle ones.
3. **It is a program of 290 lines.** Someone must keep it working when Claude Code changes, and it reads a session record whose format isn't promised. When it breaks, the work goes on unwatched and only the next session says so.
