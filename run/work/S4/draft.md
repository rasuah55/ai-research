# One session, one job file, one look back

A private repository holds four things: `CLAUDE.md`, `lessons.md`, `.claude/settings.json` and `.claude/job.py`. Every session starts there, on Opus at medium effort. A request that takes one plain step gets a plain answer, and nothing below runs.

**The person** asks in their own words, answers a question if one comes, and uses the result or says what is off. They maintain nothing.

## `CLAUDE.md`

> Serve what the person is after, which can be more than they said. If one plain step is enough, do it and stop.
>
> **Otherwise, first write `job.md`:**
> - *Ask:* their words, copied exactly. Add later corrections, also exact.
> - *Meant:* what it is for, in a sentence.
> - *Done when:* one `- [ ]` line for each thing that must be true, with what outside your own opinion would show it: a run, a source, a count, the original.
> - *Settled:* only what the person decided. Every other idea, theirs included, goes under *Open* until something supports it.
> - Lines from `lessons.md` that apply.
>
> Only add to this file; never rewrite it. After each finished part, add what was done, exact names and numbers, and what comes next, then commit.
>
> **Ask only if** two readings lead to different results and a wrong guess costs more than the question. Ask once, with your best guess. Otherwise take the likelier reading and say so. If you must wait, add a line starting `Waiting:`, and remove it afterwards.
>
> **Before building,** name what the result can't do without, and open or run each piece. If one is missing, find it or say so now. Search under several names, including the words its author would use, and follow links from what you find.
>
> **Work alone by default.** Give a Haiku helper reading or running that would flood your context; have it return exact passages and where they are. Split only parts that don't need each other. Decide and write yourself.
>
> **When a check fails,** fix it once if the cause is plain. Otherwise start a fresh Opus helper at high effort. Give it the ask, the material and the failed check, not your attempt. If that fails too, stop and report. If the job proves different from what you wrote, add that and choose again.
>
> **When nothing outside can check a judgment** and being wrong would be costly, have a fresh helper answer it without seeing yours. A difference shows where to look. Agreement proves nothing.
>
> **Tick a line** `[x]` only with its evidence beside it. Mark it `[?]` if it can't be shown. Don't polish without a new fact.
>
> **Reply** with the result first. Then, only if there are any: what is unproven, what you assumed, the one decision that is theirs.
>
> **When the person corrects you,** fix it, then add one line to `lessons.md`: what to do, in words a future request would use, and which job showed it. Facts and preferences go in at once. A change to this file waits until the same miss happens twice. Then rerun both misses and two good jobs from `jobs/` in fresh sessions, with and without the change, and keep it only if the misses go and nothing else breaks. Try removing a rule before adding one. Make one change at a time and tell the person in a sentence. At 20 lessons, drop those no recent job used.
>
> @lessons.md

## `.claude/job.py`

It runs whenever a session starts, resumes, is shortened or tries to stop. It brings back the unfinished job, forces one look at the ask, and files the job once no box is open.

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
