# Harnesses people have built: what to reuse, and what is worth adding

A harness is everything around the model: code, tools, memory, checks and loops.

## In short

- **Don't build a harness.** Swapping one finished harness for another mostly changes the bill. On one task, two agents on the same model differed [more than twentyfold in cost](https://arxiv.org/abs/2609.33812), mostly through the prompt cache. Across 7,092 runs, the typical spread in success was 1.8 points between harnesses and 15.9 between models ([HarnessTax](https://arxiv.org/abs/2612.05657)). For a single model the study could only see gaps of about 12 points or more.
- **Finished harnesses usually differ less than models do, but not always.** In 21 published gaps we sorted by hand, the middle value was 7.5 points between finished harnesses and 14.1 against a bare or ill-fitting setup ([our script](analysis/swings.py)). That difference could still be chance, and some finished pairs differed by over 10.
- **Time limits can pass for skill.** A 20-point gap between two harnesses fell to about zero when both got up to 32 times longer. With a smaller model, 5 of 30 points remained ([2611.08417](https://arxiv.org/abs/2611.08417)).
- **Cheap workers under a strong brain are promising, with mixed results.** On 694 search questions, a strong model got 663 right both alone and with a small worker, and its own cost fell to 41% ([2611.33098](https://arxiv.org/abs/2611.33098)). The worker ran on the authors' own graphics card, about 194 calls a question, and its cost was not counted. In a coding study by others, a cheaper helper gave -2.4 points [-5.5, +0.4] at 1.7 times the cost ([2611.33893](https://arxiv.org/abs/2611.33893)). We found no test on writing.
- **The rival to beat is one cheap model alone.** In a small reading test, Sonnet with DeepSeek workers cost $0.017 a task against $0.087 for Sonnet alone. Haiku alone cost $0.0044, with the same perfect score ([OpenRouter](https://openrouter.ai/blog/tutorials/subagents/); 10 questions, 3 runs).
- **A rule may hold better when said just before the task.** On one open model, rules were broken in 1.7% of runs when said in chat just before the task, and 38.1% from an instruction file. Counting aborted runs as breaks narrows it to 17.8% against 43.2%, and a second model still broke one rule 23 times in 29 ([2612.09551](https://arxiv.org/abs/2612.09551)).
- **A check pays when the checker knows something the worker doesn't:** a test, a script, a matching quote, a clearly stronger model. Same-model second opinions gave +0.4 to +6.2 points ([2609.33987](https://arxiv.org/abs/2609.33987)).
- **Recommended base:** Claude Code as the brain, calling Pi (free, MIT licence) with DeepSeek Flash as a plain command. Nobody has shown this pair working, so run one small test first.

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| H1 Harnesses | Yes, dozens | Finished ones usually score close; costs differ | `reuse` | Model choice usually matters more ([HarnessTax](https://arxiv.org/abs/2612.05657)). Spend effort on checks and fit, not on a new loop. |
| F1 Strong brain, cheap workers | Yes, by settings in [OpenCode](https://opencode.ai/docs/agents) and [Goose](https://raw.githubusercontent.com/aaif-goose/goose/main/documentation/docs/guides/environment-variables.md); in Claude Code for Claude models only | Mixed in coding, promising for search, untested for writing | `test` | It saves when the brain reads and does less ([2611.33098](https://arxiv.org/abs/2611.33098)). Alone, the small models solved 5 and 0 of 30 coding tasks; on search they were not tried alone. So it must still beat Haiku alone. |
| F6 The brain's diary | Partly: Claude Code keeps [memory files](https://code.claude.com/docs/en/memory.md) and resumes sessions | Handoff notes save effort; patches, data format and backup plans are unproven | `change` | Notes cut prompt tokens by 42 to 63%, against handing over the files alone; the raw log did as well ([2606.02875](https://arxiv.org/abs/2606.02875)). Keep one short handoff file. |
| F8 Search the record, check for missed evidence | The rule is one line; a Claude Code [stop hook](https://code.claude.com/docs/en/hooks) can enforce it | Rule: small gain on Claude. Check: untested for AI agents | `keep` the rule, `test` the check | +5 to +8 points on Claude, with ranges that touch zero ([2611.39334](https://arxiv.org/abs/2611.39334)). |
| F9 Checks in plain code | Yes: [Claude Code hooks](https://code.claude.com/docs/en/hooks) run them | Yes, if they report rather than block on doubt | `keep` | In one small study every repair came from a plain-code check and none from the second model ([2612.31933](https://arxiv.org/abs/2612.31933)). |
| P1 Small index, skills on demand | Yes: Claude Code [skills](https://code.claude.com/docs/en/skills.md) and path-scoped rules | The mechanism works; success gains are uneven | `reuse` | Nothing to build. Repeating must-follow rules next to the task is cheap and may help. |
| P2 Process library | Similar packs exist, all aimed at coding | No independent proof for any pack | `change` | Keep only cards that fix a failure already seen, stored as skills. |
| P7 Mixing frameworks through an index | Plugins and rule folders do the mechanics | We found no test of mixing, for or against | `drop` | Upkeep with no shown benefit. Even single skill libraries gave a significant gain in only 9 of 54 settings ([2612.26833](https://arxiv.org/abs/2612.26833)). Copy a single useful part by hand when needed. |

## What works, what doesn't, and when

### The conflict: no difference, or 13 to 21 points?

Both sides are mostly right, about different comparisons.

| When the harness changes success | When it mostly changes cost |
|---|---|
| The comparison is a bare loop or generic default | Both are finished products |
| Something is broken: wrong tool names, an edit format the model can't use, a short output limit | The basics work |
| The time limit bites | There is time to finish |
| It was tuned on the tasks it is scored on | The tasks are new |

- **Null side.** [METR](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/) found no significant difference between Claude Code or Codex and its own setups, with one model each. Swapping harness usually flips about as many results as a rerun, though some pairings differ by 8 to 14 points ([2610.04433](https://arxiv.org/abs/2610.04433)).
- **Swing side.** LangChain moved one model from 52.8 to 66.5, but tuned on the test it reported ([LangChain](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)). In 21 settings, overfitting explained 54% of the gains from automatic harness tuning ([2610.22466](https://arxiv.org/abs/2610.22466)).
- **Not everything is explained.** In one machine-learning contest, a minimal agent beat four others by 15 to 38 medal points at equal time on GLM 5.2, but on DeepSeek V4 Flash it was level with two of them ([2609.40303](https://arxiv.org/abs/2609.40303), its authors' own agent).

### Outside coding

- On 100 everyday assistant tasks, the middle spread was 47.9 points between models and 8.3 between harnesses ([ShellBench](https://arxiv.org/abs/2611.32946)). Among the five best models it reversed: 7.9 between models, 9.6 between harnesses. Both include noise.
- A legal harness beat Codex and Claude Code by 6.2 to 13.8 points, but carried one skill file per scored case ([2606.04602](https://arxiv.org/abs/2606.04602)). A science one beat its best rival by 22.4, with 8 of its 23 scored papers used in tuning ([2606.21005](https://arxiv.org/abs/2606.21005)).

**What carries over to research and writing (our reading):** cost overhead, quote checks, handoff notes, and fixing broken tools. **What does not:** gains from checks that rest on running tests. An essay has no pass mark.

### What each part earns

| Part | Evidence | Take away |
|---|---|---|
| System prompt | Claude Code cut over 80% for its newest models with no measurable loss on coding ([Anthropic](https://claude.dev/blog/unhobbling-agent-harnesses/), own tests) | Shorter for strong models |
| Tools | On one coding test, bash alone took a 550B model from 65.8 to 69.4 at half the cost, but a 30B model from 25.2 to 10.2 and a 128B one from 68.6 to 45.4; on a second test the 128B one gained ([2609.20804](https://arxiv.org/abs/2609.20804)) | Fit to model and task |
| Planning step | Removing it cut that 30B model from 25.2 to 13.6 ([same](https://arxiv.org/abs/2609.20804)). For the two strongest it changed little in success (2.0 and 0.4 points lower with it) but cut the cost by about 30% | May help weak models, and may save money on strong ones; one study |
| Subagents | Same-price helpers: 3 times the cost, no visible gain ([HarnessTax](https://arxiv.org/abs/2612.05657)). Cheap ones told what to take on: a coding task fell from $2.11 to $0.81 in all, 29 of 50 solved both ways ([2611.33098](https://arxiv.org/abs/2611.33098)) | Off by default; test cheap ones |
| Instruction files | Written by a model: no gain, 20 to 23% dearer. Written by people: +2.4 points, not significant ([2602.11988](https://arxiv.org/abs/2602.11988)) | Short, by hand |
| Finish check | A stronger checker on a weaker worker: +3.4 to +6.5 ([2609.33987](https://arxiv.org/abs/2609.33987)); no cost given | Worth it when the checker is better |
| Reviewer on every step | 89% dearer, no accuracy gain on a support-desk benchmark ([Anthropic](https://claude.dev/blog/unhobbling-agent-harnesses/)) | Skip |

### What weaker models need

- **Fit, more than "more harness".** Qwen's 39-point spread came from two harnesses; in one, it called tools that did not exist. Across the other five it was 6.8 ([2605.27922](https://arxiv.org/abs/2605.27922)).
- **For DeepSeek Flash the evidence conflicts.** On one accounting task, Claude Code and Codex ran two hours and delivered nothing, while OpenCode scored 0.54 for $0.26 ([2610.36405](https://arxiv.org/abs/2610.36405), one run each). On ShellBench, Claude Code scored 43.8 and Pi 41.2, but at $0.15 against $0.019 an attempt ([2611.32946](https://arxiv.org/abs/2611.32946)).
- **What gets dropped as models improve:** long prompts, forced checklists, context resets, special tools.

### Long-running work

- **Supported:** save the work itself, not only the chat. Recovery was correct 8% of the time from chat alone and 100% with saved working states ([Crab](https://arxiv.org/abs/2604.28138), authors' own system). Write fixes back into the saved version: without that, success fell from 90.7 to 25.9 in one setup test ([HerAgent](https://arxiv.org/abs/2611.18443)).
- **Habit so far:** diaries over many days, JSON instead of plain notes, and plans for several scenarios. We found no controlled test showing a benefit.

## The harness map

Checked 23 December 2026. "DeepSeek" means the documents say it works; we ran none of these.

| Kind | Name | Licence and state | DeepSeek? | What stands out |
|---|---|---|---|---|
| Vendor | Claude Code | Commercial, 2.1.357 | Whole session only, unsupported by Anthropic | Richest hooks, skills and subagents; long start-up text |
| Vendor | Codex CLI | Apache-2.0, 0.180.0 | Yes | Fixed-format answers from a command |
| Vendor | DeepSeek Harness | MIT, preview | Yes | Fits Flash; still changing |
| Open | **Pi** | MIT, 1.11.0 | Yes | Four tools; best cost for its success in HarnessTax |
| Open | **OpenCode** | [MIT](https://raw.githubusercontent.com/anomalyco/opencode/HEAD/LICENSE), 1.19.6 | Yes | A different provider for each helper |
| Open | mini-swe-agent | MIT, 3.1.0 | Through a model library | About 100 lines; a good baseline |
| Open | Aider | Last release February 2026 | Yes | Architect and editor split; slowing down |
| Packs | Superpowers, BMAD, Spec Kit, OpenSpec, GSD Core | MIT, active | Depends on the harness | One vendor test of four such packs, not Superpowers or GSD: 40 to 42 of 50 tickets against 36 without, noise about 5 ([Uvik](https://uvik.net/blog/spec-driven-development-benchmark/)) |
| Fleets | [Gas Town](https://simonwillison.net/2026/Aug/4/steve-yegge/), [Vibe Kanban](https://raw.githubusercontent.com/BloopAI/vibe-kanban/HEAD/README.md) | Burned down; sunsetting | n/a | Avoid |
| Personal | [Hermes Agent](https://raw.githubusercontent.com/NousResearch/hermes-agent/HEAD/README.md) | MIT, 0.19.0 | Yes | Model per helper, timed jobs |
| Research | PANINI-DR, MiroFlow | Research code | Not confirmed | Structured plan over prose notes: +16.7 points on one search test ([2610.15208](https://arxiv.org/abs/2610.15208)) |

## Don't rebuild

| Instead of building | Use |
|---|---|
| An agent loop | Claude Code or Pi |
| Model choice for each helper | Claude Code's `model` setting (Claude only) or OpenCode's agent settings |
| A skill loader and index | Claude Code skills, plus rules that load for certain folders |
| "Not done yet" enforcement | A stop hook, or `/goal` |
| Permission gates | Claude Code's allow, ask and deny rules, and a hook before each tool call |
| Resume and undo | `claude --resume` and checkpoints; Git for files changed by commands |
| An advisor built on Claude Code's own advisor | Nothing: it [goes off by default on 5 January 2027](https://code.claude.com/docs/en/advisor.md), later for some accounts |

## Real gaps

1. **Missed evidence.** We found no tested check for AI agents that asks "was something relevant left unread?" Document review has an idea worth borrowing: a random sample, drawn before the review starts, shows what share was found. Re-sampling the leftovers until the test passes is biased ([2108.12746](https://arxiv.org/abs/2108.12746)).
2. **Brain and cheap workers on writing**, and on research against one cheap model alone.
3. **Quote checks that survive messy text.** Matching caught every planted change of meaning and found about 97% of real quotes in one set. Against re-read text in another, it found only 37 to 81% ([gTrex](https://www.cmu.edu/tepper/accounting-lab/publications/working-papers/pdfs/aarl-wp2026-06_gl_gtrex-2026-12.pdf)).
4. **A working Claude and DeepSeek pair** with a spending cap and a receipt for each worker job.

## The recommended base

**Claude Code as the brain, Pi as the worker, joined by one command.** Claude Code runs `pi --print` with DeepSeek Flash, a short job and a short list of allowed tools. The worker writes quotes to a file. Plain code checks them, and the brain reads only what passed. The search study worked much like this. On coding, about three fifths of its saving came from a short instruction on what to delegate, so write one ([2611.33098](https://arxiv.org/abs/2611.33098)).

- **Why this split:** Claude Code does not natively give its helpers a different provider. A relay or OpenCode can, but a Claude plan login may not be [used through other tools](https://code.claude.com/docs/en/legal-and-compliance), so the brain would need paid API access. Calling Pi as a command should keep Claude on its normal login (our reading).
- **Cost:** the brain comes from the existing plan's allowance. Pi with Flash averaged about $0.019 an attempt on ShellBench, an estimate at list prices.
- **Missing:** the quote check, a spending cap, a job log, and a real run. DeepSeek returns an error if its thinking text is not sent back; Pi's [change log](https://raw.githubusercontent.com/badlogic/pi-mono/HEAD/packages/ai/CHANGELOG.md) says this is fixed.
- **If it fails:** try OpenCode for the worker, where users have reported [that error](https://github.com/anomalyco/opencode/issues/24122). If Haiku alone does as well, skip DeepSeek.

## Our analysis

**1. A harness removes ways to fail; after that it is a cost.** This fits most of both sides: broken tools, short limits and bare loops leave failures to remove, and finished products leave fewer. The [21 gaps](analysis/swings.py) were picked by hand, and published gaps lean large. Six of the 13 gaps over 10 points are between finished or tuned harnesses, so the rule is loose. *It would be wrong if* such gaps held up in repeated tests with ample time and untouched tasks.

**2. The brain's start-up text can cost more than the workers.** On Sonnet, Claude Code sent about 33,000 tokens before any work, against 7,000 for OpenCode ([Systima](https://systima.ai/blog/claude-code-vs-opencode-token-overhead), a July test). On Fable it sent less, about 23,000 by our estimate. At $8 per million, one uncached call then costs about $0.18 for that text alone. The plan estimates $0.06 to $0.26 for a whole task. So use one continuing session, or a stripped-down call. For Flash workers the same extra text costs $0.54 per 100 jobs with caching and $7.80 without ([script](analysis/overhead.py)). *It would be wrong if* the current version starts smaller, which one logged call would show.

**3. The saving comes from the brain doing less, not from the worker's price.** In the search study the brain's calls per question fell from 8.2 to 4.2 ([2611.33098](https://arxiv.org/abs/2611.33098)). In the coding study that lost money, directing alone cost 1.6 times a solo run ([2611.33893](https://arxiv.org/abs/2611.33893)). The worker's price still sets a limit: the search study saved $0.054 a question over about 194 worker calls, so the gain is gone if a paid worker call averages more than about $0.0003 (our sum). *It would be wrong if* a run with as many brain calls as before still cost much less.

**4. Small trials can't settle harness questions.** If chance alone flips 13% of results, a true 10-point gap is found 4% of the time with 20 tasks, 49% with 100 and 83% with 200 ([script](analysis/tasks_needed.py)). So look for large effects, or compare cost.

## Tests worth running later

1. **Does the pair run at all?** One Claude Code session sends 5 reading jobs to Pi with Flash. If a tool call fails, try OpenCode.
2. **Does the brain earn its place?** 30 reading questions with known answers and quotes, three ways: Haiku alone, Sonnet alone, Opus with Haiku workers. If Haiku alone is within one or two answers, drop the brain for this kind of work. Add DeepSeek only if the brain wins.
3. **Does a missed-evidence check work?** 20 document sets, each with one planted fact that reverses the answer. Compare no check, the standing rule, and a keyword scan in code. Keep the scan if it finds at least 5 more than the rule.
4. **Rule placement.** One rule, 40 runs each: in CLAUDE.md, or repeated just before the task. A gap as large as the published one would show clearly.

## Corrections to the plan

- **"The rule added 5 to 47 points".** For Claude it was 5 to 8, with ranges touching zero. The large gains were on Codex.
- **The advisor pattern as nearest prior art.** Claude Code's advisor is off by default from 5 January 2027, and it recommends one strong model.
- **The process library trial, 6 of 7 against 5 of 7.** Within chance.
- **Up to 16 parallel workers.** Splitting work does not always save time: subagents made runs 24% longer in one test ([HarnessTax](https://arxiv.org/abs/2612.05657)).

## Open and unverified

- Nothing here was run. Commands, versions and DeepSeek support come from documents. The OpenCode error page would not open for the second reader.
- The search saving ([2611.33098](https://arxiv.org/abs/2611.33098)) is one preprint, from the harness's own authors, with scores near the ceiling. With Opus 5.5 as the brain, tested on coding only, cost fell to 69%, not 34%.
- Whether a Claude cloud session can reach DeepSeek at all. Test 1 depends on it.
- No study we found compares harnesses on long-form writing with the model held fixed.
