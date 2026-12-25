# G6: how to divide the work

## 1. Answer

**By default, don't divide.** One good session does the job, and effort is the first dial. Divide by the shape of the *material*, not by "thinking" and "doing". Four exceptions earn their place.

1. **Default: Opus 5.6, medium effort, one session, planning included.** Use low where code can check the result (tests, sums, format) and redo only failures at high. Don't use low for research or fault-finding without such a check [A].
2. **Many separate pieces, each needing full attention:** let code make one call per piece, on Sonnet 5.6 at medium, with the piece in the prompt; the main session judges the results. This holds only if a piece can be judged without the others. Below about three pieces, don't bother [T].
3. **Long legwork (from about ten calls) whose output isn't needed later:** one Sonnet helper, which returns exact passages with their place. The main session keeps its own tools. Use Haiku 5.5 only if code can check its output or misses don't matter.
4. **Start afresh from saved notes** when the task changes, the session passes about 100,000 tokens with 20 or more calls to go, or it has sat idle past its cache time (one hour within a subscription's included use, five minutes otherwise [G]). For a short, unfinished chain, go on.
5. **After a noticed failure:** a clean session with a stronger setting, given the failure itself, not the whole failed attempt.

**Leave out:** a strong model that only directs; a separate planner model; a standing adviser; panels; a model as orchestrator (code can count, start and stop). Several sessions at once buy time, not quality. Use them for independent pieces or one outside check.

**Subscriptions:** all Claude products count towards the same limits [H], so moving work between sessions or devices frees nothing; a cheaper model or less context does. Another provider's spare room suits independent pieces only.

## 2. Evidence

- **Effort first [A]** (vendor's own, "directional", Sept–Nov 2026, mostly Opus 5.5). 478 coding tasks: low 87.4% at $0.11, medium 92.8% at $0.21, high 95.3% at $0.29. Low with failures redone at high: about 97% at $0.17. Low instead of medium lost 13.3 points on a research benchmark.
- **Helpers follow the same curve [A].** 134 coding tasks: Opus 5.5 medium alone 72.1% at $4.78; with Haiku helpers 67.9% at $3.27; low alone 63.0% at $1.84.
- **Dividing pays when the job is larger than one context [A].** 22 million tokens: Opus with Sonnet 0.831 at $139; Opus alone 0.827 at $200; Opus with Haiku 0.677 at $47.
- **Independent, coding [B]** (Nov 2026, GPT-5.6 to 6.1; part repeated on Opus 5.5): helpers gained 1 to 5 points at 2.6–3.8 times the cost. At equal cost one agent did as well or better. Chains of fresh sessions led in the first hour in all six comparisons, but ended clearly ahead in only one.
- **Legwork helper [C]** (Nov 2026, GPT-6.1 with a 27B helper): total cost fell to 38% on long tasks without losing tasks; with Opus 5.5 it fell to 69%, helper not counted. Of the shortest tasks, 11% cost more. No low-effort rival was tested.
- **Planning scaffold, same model [D]** (Sept 2026, open models): +11.6 points for the weakest; about 30% cheaper but 0.4–2.0 points worse for stronger ones.
- **Many published wins fade at equal cost [E]:** 53 of 123 multi-agent wins disappeared (abstract only).
- **Newest models [F]** (Dec 2026, read through a summarising tool): Opus 5.6 low scored 59 at $1.42 a task; Sonnet 5.6 high 54 at $1.40.

## 3. What I tested

Small faults planted by a script in files of Python's own library; criteria fixed first (`plan.md`). One run each, helpers included in cost. No way gave a false report.

| 10 files, 20 faults | Found | Cost |
|---|---|---|
| Whole, Opus 5.6 low | 18 | $0.89 |
| Whole, Sonnet 5.6 medium | 17 | $0.47 |
| **By file, Sonnet medium** | **20** | **$0.53** |
| By file, Opus low | 20 | $1.00 |
| Opus medium, Sonnet helpers | 20 | $0.84 |
| Opus medium, Haiku helpers | 20 | $0.85 |
| By file, Haiku 5.5 medium | 9 | $0.04 |
| Haiku's list, judged by Opus low | 9 | $0.11 |

With 3 files and 12 faults, Sonnet found all 12 whole ($0.14) and by file ($0.15); Haiku found 8 ($0.01).

- By file with Sonnet met my criterion against the best whole-job run: two more faults for 60% of the money.
- Haiku helpers saved nothing: Opus spent $0.82 itself over 25 turns.
- A strong judge couldn't recover what Haiku never reported.

**It can't show** small differences (two or three faults may be luck), linked work, or writing. The models may know these files by heart. By-file runs had the text in the prompt; whole-job runs opened it with tools. Whole-job Opus medium wasn't run, to stay near $5. It couldn't have found more than 20, and very likely costs more than low.

**Sums** (`sums.py`, assumed sizes, list prices): 20 more calls in a 200,000-token session cost $1.31, or $2.87 with an expired cache; fresh, $0.68. At 50,000 tokens it's even. Ten calls of legwork cost $0.60 kept in the main session, $0.19 with a Sonnet helper.

## 4. Against it

- My test favours dividing, at a size that still fits one context. The vendor's rule would have said not to.
- Weak workers under a strong manager reached 62% against 60% for the strong model alone (abstract only [I]).
- On hard coding tasks, Opus 5.5 with helpers gained 12.6–18.6 points, at 2.6–5.2 times the cost [B].

## 5. Doubts

- Nothing found compares divisions on Opus 5.6 over days or weeks.
- How much each model takes from a subscription isn't published, as far as I found; I used list prices.
- My own judgment: the thresholds of three pieces, ten calls and 100,000 tokens, and carrying results from Opus 5.5 to 5.6.
- "Low, then redo" depends on noticing failures. An agent's own word isn't enough.
- **What would settle it:** ten real jobs of three lengths, each done whole, by piece and with a helper, three times, judged blind.

## 6. Elsewhere

- Coverage fades in long reading: check a list of pieces, not one "read everything".
- Count helpers' spending; a budget that sees only the main session misleads.
- A cheap filter before a strong judge sets the ceiling on what is found.
- Telling a model to delegate doesn't mean it stops doing the work itself.

## Sources

Opened, unless marked as abstract only.

- [A] Anthropic, cost and intelligence: https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
- [B] Parallel subagents for coding (read in part): https://arxiv.org/abs/2611.33893
- [C] Delegent: https://arxiv.org/abs/2611.33098
- [D] Harness design: https://arxiv.org/abs/2609.20804
- [E] PACE, abstract only: https://arxiv.org/abs/2611.17610
- [F] Artificial Analysis, Opus 5.6 and Sonnet 5.6: https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
- [G] Claude Code, prompt caching: https://code.claude.com/docs/en/prompt-caching
- [H] Usage limits: https://support.claude.com/en/articles/11647753
- [I] Manager and worker, abstract only: https://arxiv.org/abs/2603.26458
- Prices used in the sums: https://platform.claude.com/docs/en/about-claude/pricing
- [R] Earlier findings in this repository, used in the lines below: `streams/07-several-models/`, `streams/08-strong-brain-cheap-workers/`
- [T] Own test: `plan.md`, `make.py`, `run.py`, `results.jsonl`, `large-key.json`, `small-key.json`, `sums.py`

# The ideas, one line each

- **1** Strong decides, cheap does: pays for large separable material, not for one linked chain. Open: Opus 5.6 on linked work.
- **2** Cheap condenses for strong: only exact passages with their place; what the reader misses is lost (9 of 20). Open: how to notice misses.
- **3** Orchestrator that only queues: code can do this. Open: whether any queue needs judgment.
- **4** One long strong session: good while its cache is warm and it is short; past about 100,000 tokens it costs more than starting afresh. Open: loss of quality with length on 5.6.
- **5** Diary and batched calls: notes make fresh starts possible, and batches halve list prices through the API. Open: whether scenarios planned ahead get used.
- **6** Decision steps for an orchestrator: put them in code where they can be counted. Open: which can't be.
- **7** No model sees everything: narrow views helped coverage in my test; no evidence here on bias. Open: a test with a planted wrong belief.
- **8** Cheap workers only read and extract: Sonnet was good enough, Haiku missed a third to a half. Open: Haiku on plain look-ups with a code check.
- **9** Limit by effort, not a hard cap: supported, effort is the best first dial. Open: whether a system picks effort better than a fixed medium.
- **10** Panels, roles, cascades: a cascade after a real check works; panels mostly lose at equal cost. Open: a panel of different providers on judgment questions.
- **36** Simulations on free machines: sums settled the cache questions cheaply. Open: anything about quality needs real runs.
- **38** Fresh session from saved status with limits agreed: supported on cost and early progress. Open: what the notes must hold.
- **40** One writer, one checker, stop: one outside check in a fresh session is the part worth keeping. Open: its yield per dollar on ordinary work.
- **42** Limit the strong model without harm: less context first, then effort, never a tight cap. Open: the safe floor on research.
- **43** Own notes and steps for the brain: helps weaker models more; costs strong ones a little quality. Open: Opus 5.6.
- **49** First analysis chooses thinking or searching: sensible inside the one session. Open: no direct test found.
- **53** Strong can be cheaper: yes against Sonnet at high effort; no against Sonnet by piece. Open: long jobs.
- **54** Plan with one model, carry out with another: switching re-reads everything uncached; no gain shown for strong models. Open: a plan handed to a fresh Sonnet session.
- **55** Use whichever subscription has room: works only between providers, for independent pieces. Open: real weights, handover loss.
- **62** Strong model at the edges: rescue after a real check is supported; rules set in advance less so. Open: which edge gives most.
- **63** Short advice calls: advisers were rarely asked and gave +1.7 points for 2.1 times the cost at best. Open: calls forced by code at fixed points.
- **64** Judgment turned into rules once: pays on repeated tasks only, after some 31–50 runs in one study [R]. Open: how often tasks here repeat.
- **65** Planner, reviewer or rescuer, all else same: the right test; directing beat reviewing by 11 to 2 points in one abstract [I]. Open: today's models.
- **66** Strong repairs only the narrow failure: cheap if the fault is located. Open: against a clean restart.
- **67** Better condenser before bigger decider: supported by my test (Sonnet readers 20, Haiku readers 9 even with Opus judging). Open: tasks where deciding is the hard part.
- **68** Small steps side by side: supported for independent pieces, not for linked ones. Open: the best piece size.
- **69** Simple goal for weak workers: not tested. Open: goal against steps with Haiku.
- **70** Cheap with fixed roles, strong organise themselves: scaffolds helped the weakest most, so plausible. Open: Sonnet 5.6's side of the line.
- **72** Split only what is independent: the best supported idea of all. Open: telling beforehand what is independent.
- **73** Plain code for anything mechanical: supported; code did the splitting here at no model cost. Open: nothing important.
- **74** Restart from a clean page: fits the fresh-session results. Open: where "tiny error" ends.
- **75** Reuse plans: saves only on real repeats. Open: how often a reused plan is wrong.
- **76** Effort per step: changing effort keeps the cache on recent models, so it is cheap to do. Open: whether it beats steady medium.
- **77** Code checks the plan first: cheap where a plan has checkable parts. Open: how many bad plans it catches.
- **101** Orchestrator is code: supported; it was the best way in my test. Open: vague work without a list of pieces.
- **143** Save where cheap failed, replay stronger: like "low, then redo", if the failure is noticed. Open: replaying from the middle against from the start.
- **144** Total spend per good answer: necessary; it overturns several published wins. Open: weighing answers that are wrong and unnoticed.
- **156** Prompt endings against overthinking: a time prompt cut cost 60% but lost 4.1 points on research [A], so use effort first. Open: effect on 5.6 at medium.

**Together:** 73 + 101 + 72 + 67 (code splits what is independent, a good reader takes each piece, the main session judges), with 9 + 143 + 74 for failures, 38 for long work and 144 as the measure.
