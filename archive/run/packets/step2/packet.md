# Packet: compare two drafts

Two sessions wrote a way of working, apart, from the same task. The task comes first, then draft A and draft B. The order was drawn at random.

# The intent

AI can already do more than its ordinary use gives back. Much of that gap isn’t a lack of ability. What was meant gets lost, what is known goes unused, effort goes to the wrong place, and nobody notices until a person does.

**The intent is a way of working that closes this gap: the best judgment that can be had, for the least it can cost, on whatever it is given, correcting itself as it goes.**

This describes a result. It says nothing about how to reach it, with which models, or with how many.

## What it holds to

**What was meant comes first.** The work serves what the person is after. That can be more than what they said, and it is never swapped for something easier. When the meaning is unclear, or the work has moved away from it, that is settled before anything more is built.

**The intent is held; ideas about how are not.** A method can be wrong whoever proposed it, the person included. It earns its place by evidence, and being repeated is not evidence.

**The task says what it needs.** Work isn’t sorted into kinds, because the kind says little about the need. One task turns out to need searching, building and weighing all at once. Another that looks just like it needs one plain step. How much thought, knowledge and checking to spend is worked out from the task itself, and worked out again when the task proves different.

**Enough, and no more.** Too much effort, context or wording can spoil a result as surely as too little. Whatever is spent should change the result. Money is the first thing to spare, and the person’s attention is not a cheap substitute for it.

**It corrects itself.** Noticing that something went wrong is part of the work, not the person’s job.

**It learns.** What was worked out once makes later work better or cheaper.

## What counts as a lapse

A lapse is a result that falls short although the ability was there. The shapes are many, but most come down to these:

- **Losing what was meant:** drifting, narrowing, or answering an easier question.
- **Being swayed by what shouldn’t count:** an earlier answer, a confident tone, a hope someone voiced.
- **Not knowing that it doesn’t know:** a guess passed on as fact, a gap left unmentioned, a job called done too early.
- **Misjudging the need:** too much, too little, or the right knowledge at hand and left unused.

A shortfall that fits none of these is still a lapse.

## How it is judged

By recognition. The person knows it when they see it: it is what they meant, it was worth what it cost, and they didn’t have to steer. A sharper definition may grow out of real cases later, and it would still answer to the intent.

Measures can show where something is off, or which of two ways does better. None of them is the aim. Once the work starts aiming at a measure, that measure no longer tells the truth and stops counting.

# Problems to solve

These stand between ordinary AI use and the intent. The list stays open.

**Losing what was meant**

1. A goal shrinks or drifts during long work, and nobody notices
2. A suggestion becomes a requirement just by being repeated
3. Exact, decisive details vanish when work is shortened or handed on
4. An instruction is known, yet stops being followed

**Being swayed**

5. Earlier answers and verdicts steer later ones
6. The person’s own belief or wording steers the answer
7. Agreement looks like proof, although the same mistake is shared

**Not knowing that it doesn’t know**

8. Failed work is reported as done
9. A gap goes unnoticed, and one missing piece sinks the whole
10. Checking its own work can make it worse

**Misjudging the need**

11. How much effort a task needs isn’t known at the start, and may change
12. What must be seen, and what is better left out, isn’t known either
13. The right knowledge exists but isn’t found, because it is described in other words
19. Splitting work can cost more than it brings, most of all when each step depends on the last

**Correcting and learning**

14. An improvement looks real and isn’t
15. Lessons are written down and then not used
16. Two ways of working have to be compared without the measure becoming the target

**Leaning on the person**

17. The person has to audit, and sees only what is apparent to them
18. Too much changes at once to follow

# What there is to work with

- One person, who holds the intent and recognises a good result. They don't want to manage or audit the work, and lose track when too much changes at once.
- What to save, in order: money, the usage limits of a Claude subscription (a 5-hour one and a weekly one), the person's attention, the limits of other AI tools.
- Claude Code with Opus, Sonnet and Haiku, on a computer or in the cloud. It can run code, search the web, keep files, start other sessions and wake up on a schedule. A session can stop in the middle, and it remembers only what is saved.
- Other AI websites, if the person pastes the text back and forth.

# What to write

A way of working with AI that serves the intent, on whatever it is given. Not a plan for a project, and not a research report: the thing itself, in a form that could be used tomorrow.

- **About one page: at most 700 words.** The simplest version that could work. Leave out whatever wouldn't change a result.
- **Cover the whole**, from the moment something is asked until the result is accepted: how what was meant is held, how much effort is spent and on what, how mistakes are noticed, how it gets better.
- **The form is yours.** Say exactly what exists (which texts, files, scripts, sessions), who or what does each step, and what the person does.
- The problems need one joint answer, not one each. After the page, add one line per problem: where it is handled, or "not handled".
- Then list your three weakest points, and which claims rest on a source (with a link you opened) and which are your own judgment.
- Don't write rules for particular kinds of task, and don't assume that more steps, models or checks are better. If one plain step is enough for a request, the way of working must allow that.

---

# DRAFT A

# The way of working

**What exists:** one private GitHub repository, `way`, with three text files and one folder. Every Claude Code session starts in it, on the computer or in the cloud.

### `CLAUDE.md` (loaded in every session)

> **Meaning.** Before acting, work out what the person is after, beyond the literal words. If two readings would lead to different results and nothing available settles it, ask one question, with your best guess. Otherwise go ahead, and state any assumption that matters in the answer.
>
> **Need.** Ask: what would make this result wrong or useless, and what is the least that prevents it? If one plain step is enough, take it and stop. Ask again whenever something surprises you.
>
> **Knowledge.** Look up what could change the result and that you don't firmly know. Search in the words an expert, a beginner and an opponent would use.
>
> **Judgment.** Ideas about method are proposals, the person's included. If evidence is against one, say so once, plainly. Repetition and agreement, also between models, are not evidence.
>
> **Splitting.** Do dependent steps yourself. Hand off only independent, bulky work, to the cheapest model that can do it, quoting the person's exact words. If one step defeats you, hand that step alone to an Opus subagent at high effort.
>
> **Long work.** If work may outlast this session, keep `work/<name>.md`. At the top: the person's words, verbatim, never edited. Below: exact details that matter; decisions, marked *person*, *tested* or *guess*; what is done; the next step. Commit and push it at each milestone. Reread the top before each new part and before finishing. If the work no longer serves it, go back before building on.
>
> **Finishing.** Compare the result with the person's words, not with your plan. Test claims against something outside your own reasoning: run it, count it, open the source. If a mistake would be costly and no such test exists, use the `checker` once. Change something only for a fault you can show. Never call untested work tested.
>
> **Going wrong.** After two failed attempts at the same thing, stop patching. Return to the person's words and start fresh, carrying over only what was proven.
>
> **Answering.** Result first. Then, only if they exist: what is unverified or missing, and the one decision that is the person's. Where they must follow along, change one thing at a time.
>
> **Money.** Use only the subscription. Ask before anything that costs extra.
>
> **Learning.** When the person corrects you, or a test catches a real mistake, find the cause. If it could recur, add or sharpen one line in `lessons.md`, push it to `main`, and say so in one sentence.
>
> @lessons.md

### `lessons.md` (loaded with it, at most 30 lines)

One line each: *When [situation, in several wordings] → do [action]. (Date, case.)* Longer knowledge goes in `work/`, with a line here pointing to it. When full, merge or delete the line that has helped least.

### `.claude/agents/checker.md`

> ```
> ---
> name: checker
> description: Independent check of a costly result that no test can settle.
> tools: Read, Grep, Glob, WebSearch, WebFetch
> model: opus
> omitClaudeMd: true
> ---
> ```
> You get a person's exact words and a result, without the reasoning behind it. First write what a good result would need. Then report only faults that change the outcome, with evidence. "No faults" is a good answer.

### What the person does

1. **Once:** ask Claude to create this repository from this page. Turn usage credits off. Leave the model on Opus, at its default effort.
2. **Each time:** open a new session in `way` and say what you want, or "continue *name*".
3. **At the end:** accept it, or say what is off. "This isn't it" is enough.

### Changing the way

`CLAUDE.md` changes only when the same lapse returns despite its lesson. Claude then reruns that request and one that went well, with the old and new text, in fresh sessions. The person picks between unlabelled results. No preference: keep the shorter text. Use recent cases, never a fixed test set or score.

*(About 700 words, including the full text of all three files.)*

---

# Where each problem is handled

1. **Goal drifts:** Long work (verbatim words, reread before each part) and Finishing.
2. **Suggestion becomes a requirement:** Judgment, and the *person / tested / guess* marks in Long work.
3. **Exact details vanish:** Long work, and the exact words quoted in Splitting.
4. **Instruction known but not followed:** partly. The text is short and always loaded, and Finishing looks back at the request. Nothing enforces it.
5. **Earlier answers steer later ones:** Going wrong (fresh start), the checker without the reasoning, and a new session per request.
6. **The person's belief steers the answer:** Judgment.
7. **Agreement looks like proof:** Judgment and Finishing. No voting between models is used.
8. **Failed work reported as done:** Finishing and Answering.
9. **Gap goes unnoticed:** partly. Need asks what would sink the result, and the checker first writes what a good result needs.
10. **Self-checking makes it worse:** Finishing (outside tests, one check, changes only for a fault that can be shown).
11. **Effort unknown and changing:** Need, and the single hard step handed on in Splitting.
12. **What to see and what to leave out:** partly, in Knowledge, the 30-line limit and the bare checker.
13. **Knowledge described in other words:** Knowledge (three vocabularies), and the several wordings in each lesson.
14. **Improvement isn't real:** Changing the way. This is weak evidence, because it rests on two cases.
15. **Lessons not used:** `lessons.md` loads every time, and a lesson that fails triggers a change to `CLAUDE.md`.
16. **Comparing without a target:** Changing the way (unlabelled choice, recent cases, no score).
17. **The person has to audit:** Finishing and Answering. Faults that neither Claude nor the person sees stay hidden.
18. **Too much changes at once:** Answering, and one lesson line at a time.
19. **Splitting costs more than it brings:** Splitting.

# Three weakest points

1. **It is mostly text, and text can be ignored.** Claude judges for itself what is needed, what is costly and whether it is finished. A misjudgment there also skips the safeguards. A script could force a check, but it would run on plain requests too and couldn't judge meaning.
2. **Learning depends on noticing.** A mistake nobody catches teaches nothing. One correction can also produce a wrong lesson that then loads every time. Deciding which line "helped least" is guesswork.
3. **It lives in one repository, and it is untested.** Work in another repository doesn't get these files automatically, least of all in the cloud. If `main` is protected, lessons strand on a branch. I haven't run this setup.

# What rests on a source

I read the relevant parts of the Claude Code pages, and only the abstracts of the papers.

**Claude Code behaviour**
- `CLAUDE.md` is context, not enforced. Long files are followed less well, and `@` imports load with the file: [Memory](https://code.claude.com/docs/en/memory.md).
- The project's `CLAUDE.md` is reloaded after a long conversation is shortened: [Context window](https://code.claude.com/docs/en/context-window.md).
- The cloud loads a repository's `CLAUDE.md` and `.claude/agents/`, but not the personal files on your computer. This is why everything sits in one repository: [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md).
- Subagents start without the conversation, can have their own model, effort and tools, and can skip `CLAUDE.md`: [Subagents](https://code.claude.com/docs/en/sub-agents.md).
- Subagents use the same usage allowance. Delegating doesn't make an answer smarter, but a fresh reviewer helps. After two failed corrections, a fresh start usually works better. A reviewer asked for problems will always find some: [Best practices](https://code.claude.com/docs/en/best-practices.md).
- Opus is the default on Pro and Max, at medium effort: [Model configuration](https://code.claude.com/docs/en/model-config.md).
- Usage credits let work continue past the plan's limits, and can be turned off: [Costs](https://code.claude.com/docs/en/costs.md).

**Research**
- Models struggle to correct their own reasoning without outside feedback, and sometimes get worse: [Huang et al.](https://arxiv.org/abs/2310.01798)
- Models tend to rate their own output higher: [Panickssery et al.](https://arxiv.org/abs/2404.13076)
- Different models share mistakes. On one dataset they agreed 60% of the time when both were wrong: [Correlated Errors](https://arxiv.org/abs/2506.07962)
- Assistants lean towards what the user believes: [Sycophancy](https://arxiv.org/abs/2310.13548)
- After a wrong turn in a long conversation, models tend not to recover: [Lost in Multi-Turn Conversation](https://arxiv.org/abs/2505.06120)
- Using several agents ranged from +81% on work that divides well to −70% on step-by-step planning: [Scaling Agent Systems](https://arxiv.org/abs/2512.08296)

Most of these papers tested older models, so today's effects may be smaller.

**My own judgment**
- One Opus session as the default is cheaper overall than starting smaller and repairing.
- One question at most, one checker pass and 30 lessons are the right limits.
- Searching in three vocabularies finds more.
- Marking decisions by origin stops suggestions from hardening into requirements.
- Two rerun cases are enough to decide a wording change.
- Pasting to other AI websites is left out because it costs the person attention and shared mistakes limit what it adds.
- The whole works better than its parts, which only use can show.

---

# DRAFT B

# One session, one job file, one look back

A private repository holds four things: `CLAUDE.md`, `lessons.md`, `.claude/settings.json` and `.claude/job.py`. Every session starts there, on Opus at medium effort. A request that takes one plain step gets a plain answer, and nothing below runs.

**The person** asks in their own words, answers a question if one comes, and uses the result or says what is off. They maintain nothing.

## `CLAUDE.md`

> Serve what the person is after, which can be more than they said. If one plain step is enough, do it and stop. If you are a helper, do only your part.
>
> **Otherwise, first write `job.md`:**
> - *Ask:* their words, copied exactly. Add later corrections, also exact.
> - *Meant:* what it is for.
> - *Done when:* one `- [ ]` line for each thing that must be true, with what outside your own opinion would show it: a run, a source, a count, the original.
> - *Settled:* only what the person decided. Every other idea, theirs included, goes under *Open* until something supports it.
> - Lines from `lessons.md` that apply.
>
> Add to this file; don't rewrite it. After each part, add what was done, exact names and numbers, and what comes next, then commit.
>
> **Ask only if** two readings lead to different results and a wrong guess costs more than the question. Otherwise take the likelier reading and say so. While you wait, keep a line starting `Waiting:`.
>
> **Before building,** name what the result can't do without, and open or run each piece. If one is missing, find it or say so now. Search under several names, including its author's likely words, and follow links.
>
> **Work alone by default.** Give a Haiku helper reading or running that would flood your context; have it return exact passages and where they are. Split only parts that don't need each other. Decide and write yourself.
>
> **When a check fails,** fix it once if the cause is plain. Otherwise start a fresh Opus helper at high effort. Give it the ask, the material and the failed check, not your attempt. If that fails too, stop and report. If the job proves different, write that down and choose again.
>
> **When nothing outside can check a judgment** and being wrong would be costly, have a fresh helper answer it without seeing yours. A difference shows where to look. Agreement proves nothing.
>
> **Tick a line** `[x]` only with its evidence beside it. Mark it `[?]` if it can't be shown. Don't polish without a new fact.
>
> **Reply** with the result first. Then, only if there are any: what is unproven, what you assumed, the one decision that is theirs.
>
> **When the person corrects you,** fix it, then add one line to `lessons.md`: what to do, in words a future request would use, and which job showed it. Facts and preferences go in at once. A change to this file waits until the same miss happens twice. Then rerun both misses and two good jobs from `jobs/` in fresh sessions, with and without the change, and keep it only if the misses go and nothing else breaks. Try removing a rule first. Make one change at a time and tell the person in a sentence. At 20 lessons, drop those no recent job used.
>
> @lessons.md

## `.claude/job.py`

It runs when a session starts, resumes, is shortened or tries to stop. It brings back the unfinished job, forces one look at the ask, and files the job once no box is open.

```python
import json, os, sys, time
d = json.load(sys.stdin)
os.chdir(os.environ.get("CLAUDE_PROJECT_DIR", "."))
if not os.path.exists("job.md"): sys.exit()
job = open("job.md").read()
if d["hook_event_name"] == "SessionStart":
    print("Unfinished job. Search this record for lost details: " + d["transcript_path"] + "\n" + job)
elif d.get("background_tasks") or "\nWaiting:" in job: pass
elif not d.get("stop_hook_active"):
    print(json.dumps({"decision": "block", "reason": "Does the result do what this ask meant? "
      "Fix what falls short, mark every box, then give the whole reply again.\n" + job}))
elif "- [ ]" not in job:
    os.makedirs("jobs", exist_ok=True)
    os.rename("job.md", time.strftime("jobs/%Y%m%d-%H%M%S.md"))
```

*(Page ends here.)*

`.claude/settings.json`, to paste once:

```json
{"model": "opus", "effortLevel": "medium", "hooks": {
 "SessionStart": [{"hooks": [{"type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/job.py\""}]}],
 "Stop": [{"hooks": [{"type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/job.py\""}]}]}}
```

## Where each problem is handled

1. Goal drifts: the exact ask is in `job.md`, and the script shows it again at every restart, shortening and stop.
2. Suggestion becomes requirement: *Settled* holds only what the person decided; the rest stays *Open*.
3. Details vanish: `job.md` is only added to, with exact names and numbers; the full record can be searched while it exists.
4. Instruction not followed: partly. The script brings the ask, the boxes and the copied lessons back at the end; the other rules rely on being followed.
5. Earlier verdicts steer: fresh helpers don't see the earlier attempt or answer.
6. The person's belief steers: partly. Their ideas start under *Open*, but the session still reads their wording.
7. Agreement looks like proof: agreement counts for nothing; only outside evidence ticks a box.
8. Failure reported as done: a tick needs evidence, and `[?]` must be reported. The script can't tell whether the evidence is true.
9. Missing piece: every indispensable piece is opened or run before building.
10. Self-checking harms: one look back against the ask, and no change without a new fact.
11. Effort unknown: start at medium, step up on a failed check, choose again when the job proves different.
12. What to see: partly. Helpers keep bulk out and return passages; otherwise the session judges.
13. Known under other words: search by several names and by links; lessons use a future request's words.
14. False improvement: only a repeated miss triggers a change, and old good jobs are rerun. With four cases, this catches gross harm only.
15. Lessons unused: the list is short, always loaded, and copied into the job where it applies.
16. Measure becomes target: no score is kept. Changes are judged on whole real jobs.
17. Person audits: the reply itself names what is unproven and assumed.
18. Too much changes: one change at a time, told in a sentence.
19. Splitting costs: one session by default; only independent parts are split.

## Three weakest points

1. **The session judges itself where nothing outside can.** It writes its own boxes and ticks them. A wrong box, or a misread ask, passes the look back.
2. **It rests on the session noticing that a job needs `job.md`.** If it takes a hard request for a plain one, no safeguard runs. The person has to notice.
3. **Learning is slow and weakly tested.** It starts mostly from the person's corrections, so unseen mistakes teach nothing. Four reruns can't show a small gain or a small harm.

Smaller limits: one open job per copy of the repository; the look back costs an extra turn on each such job, and the person may see the reply twice. In the cloud, the full record is lost with the machine, so only what was committed survives. I ran the script by hand on sample inputs, where every branch behaved as intended. I haven't run it inside a live session.

## What rests on a source

I opened the abstract of each paper, not the full text, and the relevant parts of the documentation pages.

- **Say it just before it matters.** One open model broke rules in 1.7% of runs when told just before the task, 38.1% from an instruction file ([2612.09551](https://arxiv.org/abs/2612.09551)). That this carries over to Claude, and to a reminder at the *end*, is my inference.
- **Keep and search the full record.** Agents scored 22 to 35% on their earlier work from the shortened context, and 77 to 94% when searching plain transcripts. Without being told to, they often didn't search ([2611.39334](https://arxiv.org/abs/2611.39334)).
- **Let the session write its own job file, and let code act on it.** A list the agent wrote beat an accurate one it was shown, and enforcement needed no obedience. This held without step-by-step reasoning, and enforcement hurt when its judgment was wrong ([2609.25686](https://arxiv.org/abs/2609.25686)). So the script only forces a look; it doesn't judge.
- **Don't trust "done".** In several settings, 45 to 76% of failures were claimed as successes, and AI judges detected this poorly ([2606.09863](https://arxiv.org/abs/2606.09863)).
- **One look back, not two.** A second review in the same session did worse than one in a fresh session. A fresh session wasn't clearly better than a single same-session look ([2603.12123](https://arxiv.org/abs/2603.12123)). Correcting without outside feedback can make reasoning worse ([2310.01798](https://arxiv.org/abs/2310.01798)).
- **Hide earlier verdicts.** Seeing one blocked 48% of corrections, and a warning didn't remove the effect ([2608.25869](https://arxiv.org/abs/2608.25869)).
- **Helpers for legwork only.** The strong model's cost fell by 59 to 67% with no loss in results, on coding and search. The helper was a small model on the user's own hardware, not Haiku ([2611.33098](https://arxiv.org/abs/2611.33098)).
- **Start lower, step up on failure.** On checkable coding tasks, medium with failures redone at high solved about 97% for $0.24, against 95.3% for $0.29 at high throughout. Starting at low cost only $0.17, but on a research benchmark low scored 13.3 points below medium. I chose medium because the kind of task isn't known in advance. These tests used Opus 5.5 ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)).
- **Test changes on old jobs too.** Doing so cut damage to past cases from 10.58% to 5.10%, with far more cases than four ([2612.13341](https://arxiv.org/abs/2612.13341)).
- **The script's events and fields** are as described in the [Claude Code documentation](https://code.claude.com/docs/en/hooks), and helpers can be given [their own effort level](https://code.claude.com/docs/en/sub-agents).

**My own judgment:** the *Settled* and *Open* split, when to ask, checking pieces first, one retry before stepping up, two misses before a rule changes, the four reruns, the limit of 20 lessons, the form of the reply, and leaving out other AI websites because pasting costs the person's attention. That these parts work together is untested.

