# A strong brain directing cheap workers

## In short

- **Hand down the legwork, not the job.** In the best independent study, the strong model kept the task and its own tools. Small helpers only read code, ran tests and searched. It solved [as many of 175 coding tasks for 38 to 57% of the cost](https://arxiv.org/abs/2611.33098).
- **A brain that only reads reports didn't rescue cheap workers.** In one small test, Sonnet 5 with no tools of its own, leading Haiku 4.5, got 66.8% for $1.51 a question; Sonnet 5 alone got [79.6% for $1.25](https://arxiv.org/abs/2612.28759). With Sonnet 5 workers, the same design scored level with Sonnet 5 alone (82.3% against 82.1%) but cost more.
- **With Claude as the brain, expect to save about a third.** Two separate tests agree on that: [31%](https://arxiv.org/abs/2611.33098), not counting the helpers, and [32%](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). In the second it cost about 4 points, about what turning effort down would have cost.
- **When results can be checked, "try low, redo the failures high" is better still.** It solved about 97% of coding tasks for about $0.17 each, against [95.3% for $0.29](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) at high effort throughout. By [our sums](analysis/redo_check.txt), the check must catch at least 82% of the failures.
- **The split also pays when the material is too big for one session.** On 22 million tokens of code with planted faults, Opus 5.5 with Sonnet 5.5 workers matched Opus alone at medium effort (0.831 against 0.827, where 1 is perfect) for [$139 instead of $200](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). With Haiku 5.5 workers it fell to 0.677 but cost only $47.
- **For repeated jobs, let the strong model write the procedure once.** Procedures compiled from past runs cost [98 times less per run](https://arxiv.org/abs/2611.36322) and paid back after 31 to 50 runs. That was a small test: 30 runs of three simple jobs.
- **Brain: Opus, not Fable. Helpers: Haiku 5.5 or Sonnet, not DeepSeek.** Opus 5.6 at its second-highest effort is level with Fable 5.2 at full effort on one public index, [$3.35 against $32.63 a task](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6).
- **A word-for-word quote is not proof.** Opus 5 attached real quotes to 98.0% of its claims, but only [37.1% were fully backed](https://arxiv.org/abs/2609.15964).

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| F1 The split itself | Yes, widely | In one form | `change` | The strong model keeps the job and its tools; helpers do legwork only. Compare it with lower effort first. [For](https://arxiv.org/abs/2611.33098), [against](https://arxiv.org/abs/2612.28759), [vendor tests](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). |
| F2 Where the strong model sits | Partly | Depends on the job | `test` | No study moves one strong model through all the roles at a fixed budget. In [one study](https://arxiv.org/abs/2606.20629) the planner mattered most in medical tasks and the doer in finance. |
| F3 What comes back | Yes | Yes, if filled in correctly | `keep` | A separate "where this came from" field cut weak claims passed off as solid from [76 to 3 in 100](https://arxiv.org/abs/2611.38579) with GPT-4o, but only from 96 to 73 with GPT-4o-mini. When a stronger model filled it in, all four models fell to 0. |
| F4 One growing session | Yes | Yes for cost, untested for quality | `keep` | Caching cuts the cost of long sessions by [41 to 80%](https://arxiv.org/abs/2601.06007). Start fresh for each job. |
| F5 Effort, not caps | Yes | Yes | `keep` | The model [can't see a cap](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), so it doesn't economise. Cut-off work is still billed. |
| F6 Structured notes | Yes | Weakly | `change` | [Over 8,000 runs](https://arxiv.org/abs/2612.04274) found no format effect that held. Use free text plus a few fixed fields. |
| F7 Think first, format after | Yes | Depends how | `change` | A heavy JSON form in the prompt [hurt Haiku 4.5](https://arxiv.org/abs/2606.09410) on hard maths, mostly because answers hit a 2,048-token limit. A light form did no harm. In a second study, [neither way of asking for JSON hurt it](https://arxiv.org/abs/2604.03616). |
| F8 Search the full record | Yes | Promising, thin | `keep` | Without the rule, agents holding a summary skipped the search on [48 to 89% of questions about the gist](https://arxiv.org/abs/2611.39334). On exact details, the Claude models searched over 90% of the time. One author, own product, 309 questions. |
| F9 Checks in code | Yes | Needed, not enough | `keep` | Rules in code caught [27 of 55 cheats](https://arxiv.org/abs/2611.23335). A model reading the record caught all 55. In [our test](../../results/Tests-1-and-2.md), Haiku 5.5 caught all 40 faulty claims when it got one claim and its passage at a time. |
| F10 Tuning itself | Other streams | Not studied here | none given | See streams 02, 03 and 13. |
| F11 Strong model as compiler | Yes | Yes for repeated procedures, in small tests | `reuse` | [98 times cheaper](https://arxiv.org/abs/2611.36322) on three simple jobs; [93.8 against 96.8% finished at 24% less cost](https://arxiv.org/abs/2611.14492). Not for checking claims: [checklists lost](../../results/Tests-1-and-2.md) to one plain question. |
| M4 Step up on failed checks | Yes | Yes, with a real check | `keep` | [Low first, failures at high](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). The check must catch [at least 82% of failures](analysis/redo_check.txt). [Our test](../../results/Tests-1-and-2.md) on 40 look-ups: Haiku checked by Haiku, rejects to Sonnet, none wrong at a seventh of Sonnet's cost. No test compares it directly with stepping up on confidence. |
| Spend on the condenser (no code) | Yes | Yes for long documents, on older models | `keep` | A larger summariser was [1.6 times as accurate](https://arxiv.org/abs/2512.21720). A much larger answerer added 12% at most. |
| M7 Fixed or free roles | Yes | Unsettled | `keep` fixed | The evidence is [two models in groups of 8 agents](https://arxiv.org/abs/2603.28990), with no run count given. Fixed roles helped the weaker one (0.574 against 0.519). |

## What works, what doesn't, and when

**Works: very large material that divides cleanly.** Each worker gets one part and none needs another's answer. This is the case Anthropic [measured as a win](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). The company sells all the models involved, and it is one test set, run ten times.

**Works sometimes: a strong plan for a cheap doer in code.** GPT-5.4 planning for MiniMax-M2.7 solved 76.2% of tasks, against [68.2% for GPT-5.4 in both roles](https://arxiv.org/abs/2606.20629), for less money. But no plain single model was tested, and this was the best of 64 pairings. Another pairing, Opus 4.6 planning for GLM-5.1, lost 36 points against an equal-cost blend. The match matters, and you can't guess it in advance.

**Works: legwork handed down on long jobs.** A Waterloo team let GPT-6.1-Sol hand off code reading, test runs and searches, with a short instruction to keep the real work for itself. On 50 long tasks it solved [the same 29 for $0.81 instead of $2.11](https://arxiv.org/abs/2611.33098). Four details matter:

- *Most of the saving isn't from cheap helpers.* Handing the legwork to fresh sessions of the same strong model already cut its cost to 60%. The cheap model brought that to 33%.
- *The instruction matters.* Without it, the smallest helper cost 7 of the 29 solved tasks.
- *It depends on the brain.* Opus 5.5 plans first and does less legwork, so its cost fell only to 69%. It solved 38 tasks instead of 34.
- *Short jobs gain nothing.* On web questions the helpers made 305 calls each to save the brain 4 cents. Their own cost wasn't counted.

They never tried simply lowering the effort.

**Mixed: asking a stronger adviser.** Sonnet 4.6 with an Opus adviser scored [2.7 points more for 11.9% less](https://claude.com/blog/the-advisor-strategy). In newer tests the adviser was often never asked. It then added [12 to 25% to the cost for nothing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence).

**Doesn't work: one chain of dependent steps.** Anthropic found the lead model alone at lower effort ahead in [every such case it measured](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), on earlier models.

**Doesn't work: assuming "wide reading" is enough.** On a wide-search test, one agent with a notebook beat a tuned team by [3.3 to 6.9 points](https://arxiv.org/abs/2612.28759) with all four models, though one gap was not clear. The team used one model throughout. So wide reading alone is no reason to split.

**Works: a strong plan with cheap hands, where a tool checks every edit.** On chip layouts, the cheapest model fixed 1 of 11 alone and [16 of 17 under a flagship planner](https://arxiv.org/abs/2610.24234). No fixed split was cheapest on every task. Without such a check it can lose: Opus 5.5 coding by itself passed 15 of 15, against [12 and 14 of 15](https://arxiv.org/abs/2610.34241) when a small open model did the coding.

**Promising: a small model that asks a strong one for advice.** It matched or beat the strong one on most of 11 benchmarks, for [up to 94% less spent on the strong model](https://arxiv.org/abs/2612.08353). The small model's own cost isn't counted. In search tasks, delegating brought [no steady gain in accuracy](https://arxiv.org/abs/2611.16526).

**Doesn't work: assuming cheap tokens mean a cheap job.** In a small test, Opus with a free worker cost [more per run than Opus alone on all three tasks](https://zenodo.org/records/20998558/files/01-main.pdf). The brain had to re-read the workers' reports on every later turn.

**Writing in one voice.** We found no measured test of split writing against one writer.

**Human teams.** Closer supervision by senior doctors [did not clearly reduce errors](https://pmc.ncbi.nlm.nih.gov/articles/PMC6145715/). Treat this as an analogy, not evidence.

## Matched comparisons

"Alone" means one plain agent, unless the row says otherwise.

| Test | Split | Rival | Who wins | Catch |
|---|---|---|---|---|
| [Hard web questions, 368](https://arxiv.org/abs/2612.28759) | Sonnet 5 + Haiku 4.5: 66.8%, $1.51 | Sonnet 5 alone: 79.6%, $1.25 | Alone | The brain had no tools. The authors call it a small test |
| [Fault search, 22M tokens](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) | Opus 5.5 + Sonnet 5.5: 0.831, $139 | Opus 5.5 alone, medium: 0.827, $200 | Split | Vendor, one test set |
| Same | Opus 5.5 + Haiku 5.5: 0.677, $47 | Sonnet 5.5 alone: 0.760, $103. Haiku alone: 0.577, $25. Opus low: 0.489, $38 | Neither: more money, more score | No rival at $47 |
| [Coding, 134 tasks](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) | Opus 5.5 + Haiku 5.5: 67.9%, $3.27 | Opus alone: 72.1%, $4.78 (medium); 63.0%, $1.84 (low) | Tie with lower effort | Vendor, no Sonnet |
| [Long coding, 50 tasks](https://arxiv.org/abs/2611.33098) | GPT-6.1-Sol + Qwen: 29, $0.81 | Sol alone, high: 29, $2.11 | Split | No low-effort rival |
| [Shorter coding, 75 and 50 tasks](https://arxiv.org/abs/2611.33098) | Same: 63, $0.27 and 46, $0.14 | Sol alone, high: 63, $0.62 and 46, $0.24 | Split | As above |
| [Long coding, Claude](https://arxiv.org/abs/2611.33098) | Opus 5.5 + small helpers: 38 of 50, 69% of the cost | Opus 5.5 alone: 34 of 50 | Split | Helpers not priced, no low-effort rival |
| [Code fixes](https://arxiv.org/abs/2606.20629) | GPT-5.4 + MiniMax: 76.2%, $0.021 | GPT-5.4 in both roles: 68.2%, about $0.030 | Split | No plain single agent |
| [Database rebuild](https://cursor.com/blog/agent-swarm-model-economics) | Opus 4.8 planner + cheap workers: $1,339, about 85% at 4 hours | Grok 4.5 in both roles: $1,928, 80% | Split, narrowly | Vendor, one run, read from charts |
| [Same, second mix](https://cursor.com/blog/agent-swarm-model-economics) | Fable 5 planner: $2,234, about 73% | Grok 4.5 in both roles | Rival | As above |
| [1,000 documents, 150 questions](https://arxiv.org/abs/2512.24601) | GPT-5 + GPT-5-mini: 91.3, $0.99 | GPT-5 with the same tools, no helpers: 88.0, $0.44 | More money, slightly more score | Mini alone never run |
| [Code fixes, 50 tasks](https://arxiv.org/abs/2610.13870) | Cheap Gemini + strong adviser: 41.3%, $21.50 | Adviser model alone: 62.0%, $45.90 | Split beats blending the two | No mid-priced rival |
| [Long documents](https://arxiv.org/abs/2502.15964) | GPT-4o + small local model: 0.709, $0.042 | GPT-4o alone: 0.724, $0.233 | Split | Worker counted as free |

## Break-even sums

The code is in [`analysis/breakeven.py`](analysis/breakeven.py), with prices from 23 December 2026. The token counts are our assumptions. Each worker starts with 14,000 tokens of instructions, as measured in this project.

| Job | Sonnet 5.6 alone | Opus 5.6 + Haiku 5.5 | Brain's share | Brain can write up to |
|---|---|---|---|---|
| 5 pages | $0.22 | $0.15 | 91% | 5,800 tokens |
| 25 pages | $1.00 | $0.32 | 80% | 32,700 tokens |
| 100 pages | $5.92, or $3.53 with a fresh session every 100,000 tokens | $0.83 | 71% | 212,000 tokens (against $5.92) |

The last column is where the split stops being cheaper than Sonnet alone. For Opus 5.6 alone at low effort, use the Sonnet column as a rough guide. On one public index it costs [the same as Sonnet at high effort, $1.42 against $1.40, and scores higher, 59 against 54](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6).

**How good must the workers be?** It depends on what a wrong answer costs you. Say a mistake costs $5. On the 5-page job the split may be wrong only 1.4 points more often than Sonnet before the saving is gone. On the 25-page job it is 13.5 points. The direct test above showed a gap of 12.8 points, so small jobs lose and medium ones are a coin toss.

These sums flatter the split. They assume one round of work and no repairs.

## Design sheet, for when you do split

| Choice | Decision | Basis |
|---|---|---|
| F2 Role of the strong model | Keeps the job and its own tools: plans, decides, writes, spot-checks. Helpers read, search and run tests. No live adviser. | [One study for](https://arxiv.org/abs/2611.33098), [one against](https://arxiv.org/abs/2612.28759) the version without tools |
| F3 What comes back | Finding, exact quote, source, and a line saying whether the search worked. That line cut made-up values from [14.10% to 0.87%](https://arxiv.org/abs/2609.14758). | Evidence |
| F4 Session | One growing session per job, a fresh one for the next. | Cost: evidence. Quality: inference |
| F5 Limits | Opus 5.6 at low or medium effort. A high cap only as a safety stop. | Evidence |
| F6 Notes | Free text plus fixed fields for source and status. Copy the person's limits word for word into every brief. | Evidence for the fields and limits, inference for the rest |
| F7 Output | The vendor's built-in format setting. No second formatting call. | Evidence on Haiku 4.5, not 5.5 |
| F8 Before finishing | One standing line: search the full record first. | Thin evidence |
| F9 Checks | Code checks first. Then Haiku checks each claim against its passage, and the brain looks at what Haiku rejects and at the claims that decide the answer. Hide the worker's own "success" message from it. | Evidence |

Three more settings:

- **Workers:** 2 to 4 at first. In one study, two existing systems gained [almost nothing from two to eight](https://arxiv.org/abs/2612.30721). The study's own system, which starts later work early on a guess, went from about 1.75 to 2.86 times faster. Go higher only when the parts are fully separate.
- **Depth:** one layer. Most loss happens in the [first two or three hand-offs](https://arxiv.org/abs/2612.21020).
- **Permissions:** check each action against the person's original request. In one study, a strong lead with cheap workers overstepped in [12.5% of tasks, against 0.6%](https://arxiv.org/abs/2608.07556) for an all-strong team.

## Plain verdict on F1

Not proven as a way to get top judgment cheaply. Shown once as a way to get the legwork done cheaply. The order to try:

1. One good model at low effort. If there is a real check, redo what fails at higher effort.
2. On long jobs, tell it to hand reading, searching and test runs to Haiku helpers, and to keep the thinking. Expect about a third off.
3. When the material won't fit in one session, split it. Use Sonnet workers where a missed detail matters, Haiku where gaps are acceptable.

Never use a brain that only reads reports.

## Our analysis

**Our reading: the split competes with the effort dial.** Both trade score for money, and a split earns its place only when it beats every effort setting of one model. Anthropic gives [the same rule](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). Side by side, for coding ([sums](analysis/redo_check.txt)):

| Way to save | Change in tasks solved | Cost |
|---|---|---|
| Opus 5.5 at low instead of high | -7.9 points | 38% |
| Low, failures redone at high | +1.7 | 59% |
| Haiku 5.5 workers, against medium effort | -4.2 | 68% |
| Small helpers for legwork, Opus 5.5 | +8.0, on 50 tasks | 69%, helpers not counted |
| Small helpers for legwork, GPT-6.1-Sol | 0 | 41% |

The rows come from different test sets, so only big gaps mean anything. *Wrong if* a test on the same tasks shows legwork helpers ahead of "low, then redo".

**Our reading: how good must the check be?** With the task's own tests, redoing failures saves 41% and gains 1.7 points. If the check misses one failure in five, it only ties with high effort throughout. An AI judge that catches 85% of failures but wrongly rejects 30% of good work also ties, and saves about 21% before its own cost. *Wrong if* newer models at low effort fail in ways that are harder to notice.

**Our reading: why the two best studies disagree.** On the same web questions, one split held its score (192 against 193 of 200) and the other lost 13 points. In the first, the brain kept its tools and code checked every quote. In the second, it could only read reports. The first also had a stronger brain. *Wrong if* a brain with tools loses as much when the helpers are of Haiku 4.5's class.

**Our reading: Haiku workers did add something on oversized work.** Draw a straight line between Haiku alone ($25, 0.577) and Sonnet alone ($103, 0.760). At $47 it gives about 0.63. The Opus and Haiku team got 0.677. *Wrong if* Sonnet at low effort, which wasn't run, does as well at that price.

**Our reading: helper quality matters where a miss stays invisible.** In coding, a tiny model that solved 0 of 30 tasks alone was [as good a helper](https://arxiv.org/abs/2611.33098) as one that solved 5. A failed test shows itself. In the fault search, Haiku instead of Sonnet workers cost 0.154, while a stronger lead over Haiku workers added only [0.039](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). A brain can't judge what a worker didn't notice. *Wrong if* a second worker pass closes the gap for less than the price of better workers.

**Our reading: new prices help the split, but by an unknown amount.** Haiku 4.5 cost half as much as Sonnet 5. Haiku 5.5 costs a twentieth of Sonnet 5.6 on prompts up to 100,000 tokens. The old direct test may therefore be too harsh on cost. It says nothing about today's quality gap.

**Our reading: paying the brain less won't save much on small jobs.** The brain is already 71 to 91% of the bill in our sums, so cheaper workers hardly matter. Fewer and shorter brain turns do. In this project, the Opus lead's first three minutes cost about $2. That is one anecdote.

## Tests worth running later

1. **Does the split beat one model today?** Compare Opus 5.6 low, Sonnet 5.6 low and high, Haiku 5.5 alone, and Opus 5.6 with Haiku helpers for legwork only, keeping its own tools. Use 40 questions with known answers, half fitting in one session and half not. If the split isn't above the single-model curve on the big half, drop it.
2. **Low first, redo failures.** Use the same 40 questions. Compare redoing on a failed check, on low confidence, and at random, with equal numbers redone. *Partly answered by [test 2](../../results/Tests-1-and-2.md): redoing on a failed check works for look-ups. Confidence and chance weren't compared.*
3. **Haiku or Sonnet workers?** Take 20 oversized jobs with the same Opus lead. Include two Haiku passes as a third arm. This decides where the money goes.
4. **Where should the strong model sit?** Take 30 jobs with fixed workers and budget. Compare planner, final checker and rescuer. This settles F2. Run it only if test 1 favours the split.
5. **Do compiled procedures last?** Have Opus write a procedure for one repeated job, run it with Haiku for 50 cases, and recheck a month later. This shows whether F11 fades.

All five can run inside Claude cloud sessions with Claude models, so no API money is needed.

## Corrections to the plan

- **DeepSeek Flash is no longer the cheap choice by default.** Haiku 5.5 costs [$0.10 in and $0.50 out](https://platform.claude.com/docs/en/about-claude/pricing) per million tokens up to 100,000-token prompts. Flash costs [$0.15 and $0.60](https://api-docs.deepseek.com/quick_start/pricing) off-peak, and is cheaper only on cached input. Its [privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html) also stores data in China.
- **Fable as the brain is hard to justify.** Use Opus 5.6.
- **The 5.3% figure isn't about confidence.** It is how often the bigger model [turns a right answer wrong](https://arxiv.org/abs/2609.07786) if you always step up. It fixes 12.4%.
- **The 52% figure isn't about when to step up.** It measures whether a model [knows to call a tool at all](https://arxiv.org/abs/2609.26532).
- **The 48 to 89% figure** comes from [2611.39334](https://arxiv.org/abs/2611.39334), not Compact-Bench.
- **The goal-over-guidelines result is a maths test** on a [very small model](https://arxiv.org/abs/2506.11578). It doesn't show how to brief workers.
- **The 91% catch rate** was on [errors the authors planted themselves](https://arxiv.org/abs/2603.10060). It was 78.4% on made-up sources.
- **The +80.8% result** compares [teams with single agents](https://arxiv.org/abs/2512.08296), not strong leads with cheap workers.

## Open and unverified

- No test of Opus 5.6, Sonnet 5.6 or Fable 5.2 leading DeepSeek Flash turned up. Our later arXiv searches failed, so recent papers may be missing.
- Nobody has compared legwork helpers with lower effort on the same tasks, or combined the two. This is the most useful missing test.
- No test at exactly equal money against a mid-priced model alone, using today's cheap models.
- The best evidence for and against comes from Anthropic, which sells every model in those tests.
- No matched test of one growing session against fresh calls for quality.
- Nobody has measured how errors divide between brief, work, report and merge.
- Whether compiled procedures go stale is unknown.
- Most design-sheet claims were read by one helper with quotes checked by script. The tests behind the F1 verdict were opened twice.
