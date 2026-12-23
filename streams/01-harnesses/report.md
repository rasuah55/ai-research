# Harnesses people have built: what to reuse, and what is worth adding

A harness is everything around the model: code, tools, memory, checks and loops.

## In short

- **Don't build a harness.** Swapping one finished harness for another mostly changes the bill. Across 7,092 runs, average success varied by 1.8 points between harnesses and 15.9 between models ([HarnessTax](https://arxiv.org/abs/2612.05657)). That study could only see gaps of about 12 points or more for a single model, so "no large difference" is the honest reading.
- **The big swings are real, but they mostly measure a poor starting point.** In the 21 published gaps we sorted, finished against finished had a middle value of 7.5 points; against a bare or ill-fitting setup it was 14.1 ([our script](analysis/swings.py)).
- **Time limits can pass for skill.** A 20-point gap between two harnesses fell to about zero when both got up to 32 times longer ([2611.08417](https://arxiv.org/abs/2611.08417)).
- **Cheap workers under a strong brain are not a proven saving.** In coding, a cheaper helper model gave -2.4 points [-5.5, +0.4] at 1.7 times the cost, because the directing model alone cost 1.6 times a solo run ([2611.33893](https://arxiv.org/abs/2611.33893)). We found no controlled test on research or writing.
- **The rival to beat is one cheap model alone.** In a small reading test, Sonnet with DeepSeek workers cost $0.017 a task against $0.087 for Sonnet alone. Haiku alone cost $0.0044, with the same perfect score ([OpenRouter](https://openrouter.ai/blog/tutorials/subagents/); 10 questions, 3 runs).
- **Where a rule sits matters more than how it is written.** A ban was broken in 38.1% of runs from an instruction file, and 1.7% when placed just before the task ([2612.09551](https://arxiv.org/abs/2612.09551)).
- **A check pays when the checker knows something the worker doesn't:** a test, a script, a matching quote, a clearly stronger model. Same-strength second opinions gave +0.7 to +6.2 points ([2609.33987](https://arxiv.org/abs/2609.33987)).
- **Recommended base:** Claude Code as the brain, calling Pi (free, MIT licence) with DeepSeek Flash as a plain command. Nobody has shown this pair working, so run one small test first.

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| H1 Harnesses | Yes, dozens | Finished ones score alike; costs differ | `reuse` | Success differences are small next to model choice ([HarnessTax](https://arxiv.org/abs/2612.05657)). Spend effort on checks and fit, not on a new loop. |
| F1 Strong brain, cheap workers | Yes, by settings in [OpenCode](https://opencode.ai/docs/agents) and [Goose](https://raw.githubusercontent.com/aaif-goose/goose/main/documentation/docs/guides/environment-variables.md); in Claude Code for Claude models only | Not in coding; open for research | `test` | The brain's own cost decides it, not the worker's price. Must beat Haiku alone and one mid-priced model alone. |
| F6 The brain's diary | Partly: Claude Code keeps [memory files](https://code.claude.com/docs/en/memory.md) and resumes sessions | Handoff notes save effort; patches, data format and backup plans are unproven | `change` | Notes cut prompt tokens by 42 to 63%, with small effects on success ([2606.02875](https://arxiv.org/abs/2606.02875)). Keep one short handoff file. Drop scenario plans until a failure calls for them. |
| F8 Search the record, check for missed evidence | The rule is one line; a Claude Code [stop hook](https://code.claude.com/docs/en/hooks) can enforce it | Rule: small gain on Claude. Check: never tested | `keep` the rule, `test` the check | +5 to +8 points on Claude, with ranges that touch zero ([2611.39334](https://arxiv.org/abs/2611.39334)). |
| F9 Checks in plain code | Yes: [Claude Code hooks](https://code.claude.com/docs/en/hooks) run them | Yes, if they report rather than block on doubt | `keep` | In one small study every repair came from a plain-code check and none from the second model ([2612.31933](https://arxiv.org/abs/2612.31933)). |
| P1 Small index, skills on demand | Yes: Claude Code [skills](https://code.claude.com/docs/en/skills.md) and path-scoped rules | The mechanism works; success gains are uneven | `reuse` | Nothing to build. Put must-follow rules next to the task as well. |
| P2 Process library | Similar packs exist, all aimed at coding | No independent proof for any pack | `change` | Keep only cards that fix a failure already seen, stored as skills. The 6 of 7 against 5 of 7 trial is one task apart, so it shows nothing yet. |
| P7 Mixing frameworks through an index | Plugins and rule folders do the mechanics | No evidence that mixing helps | `drop` | Skill libraries gave a significant gain in 9 of 54 settings ([2612.26833](https://arxiv.org/abs/2612.26833)). Copy a single useful part by hand when needed. |

## What works, what doesn't, and when

### The conflict: no difference, or 13 to 21 points?

Both sides are mostly right about different comparisons.

| When the harness changes success | When it mostly changes cost |
|---|---|
| The comparison is a bare loop or generic default | Both are finished products |
| Something is broken: wrong tool names, an edit format the model can't use, a short output limit | The basics work |
| The time limit bites | There is time to finish |
| It was tuned on the tasks it is scored on | The tasks are new |

- **Null side.** [METR](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/) found no significant difference between Claude Code or Codex and its own simple setups. Swapping harness flips about as many results as running the same one again ([2610.04433](https://arxiv.org/abs/2610.04433)).
- **Swing side.** LangChain moved one model from 52.8 to 66.5, but tuned on the test it reported ([LangChain](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)). ForgeCode's 81.8% fell to about 71.7% without files that held answers ([DebugML](https://debugml.github.io/cheating-agents/)). In 21 settings, overfitting explained 54% of the gains from automatic harness tuning ([2610.22466](https://arxiv.org/abs/2610.22466)).
- **Not everything is explained.** In one machine-learning contest, a minimal agent beat four others by 15 to 38 medal points at equal time ([2609.40303](https://arxiv.org/abs/2609.40303), its authors' own agent). HarnessTax also has a 17.5-point gap for one model, which does not survive correction for the number of comparisons.

### Outside coding

- On 100 everyday assistant tasks, the middle spread was 47.9 points between models and 8.3 between harnesses ([ShellBench](https://arxiv.org/abs/2611.32946)). Some of that 8.3 is noise.
- A legal harness beat Codex and Claude Code by 7.4 to 13.8 points, but carried one skill file per scored case ([2606.04602](https://arxiv.org/abs/2606.04602)). A science one scored 81.0 against 57.4, with 8 of its 23 scored papers used in tuning ([2606.21005](https://arxiv.org/abs/2606.21005)). So their gain on new work is unknown.

**What carries over to research and writing (our reading):** cost overhead, rule placement, quote checks, handoff notes, and fixing broken tools. **What does not:** gains from checks that rest on running tests. An essay has no pass mark.

### What each part earns

| Part | Evidence | Take away |
|---|---|---|
| System prompt | Claude Code cut over 80% for its newest models with no measurable loss ([Anthropic](https://claude.dev/blog/unhobbling-agent-harnesses/), own tests) | Shorter for strong models |
| Tools | Bash alone took a 550B model from 65.8 to 69.4 at half the cost, but a 30B model from 25.2 to 10.2 ([2609.20804](https://arxiv.org/abs/2609.20804)) | Fit to the model |
| Planning step | Removing it cut that 30B model from 25.2 to 13.6 ([same](https://arxiv.org/abs/2609.20804)) | Weak models need it more |
| Subagents | 3 times the cost and no visible gain in the one clean test ([HarnessTax](https://arxiv.org/abs/2612.05657)); 1.2 to 1.6 times under equal call limits ([2612.28759](https://arxiv.org/abs/2612.28759)) | Off by default |
| Instruction files | Written by a model: no gain, 20 to 23% dearer. Written by people: +2.4 points, not significant ([2602.11988](https://arxiv.org/abs/2602.11988)) | Short, by hand |
| Finish check | A stronger checker on a weaker worker: +3.4 to +6.5 ([2609.33987](https://arxiv.org/abs/2609.33987)); no cost given | Worth it when the checker is better |
| Reviewer on every step | 89% dearer, no accuracy gain on a toy task ([Anthropic](https://claude.dev/blog/unhobbling-agent-harnesses/)) | Skip |
| Orchestrator code | Failed 24% of travel chats, against 11.5% with the whole procedure in the prompt ([2604.27891](https://arxiv.org/abs/2604.27891)) | Try the plain prompt first |

### What weaker models need

- **Fit, more than "more harness".** Qwen's 39-point spread came from two harnesses whose tools it could not use. Across the other five it was 6.8 ([2605.27922](https://arxiv.org/abs/2605.27922)).
- **Studies disagree on whether weaker models always depend more on the harness.** That one says yes. On ShellBench the spread in points is about the same for weak and strong models (our calculation).
- **For DeepSeek Flash the evidence conflicts.** On one accounting task, Claude Code and Codex ran two hours and delivered nothing, while OpenCode scored 0.54 for $0.26 ([2610.36405](https://arxiv.org/abs/2610.36405), one run each). On ShellBench, Claude Code scored 43.8 and Pi 41.2, but at $0.15 against $0.019 an attempt ([2611.32946](https://arxiv.org/abs/2611.32946)).
- **What gets thrown away as models improve:** long prompts, forced checklists, context resets, special tools. Anthropic kept the planner and says the useful combinations [move rather than shrink](https://www.anthropic.com/research/harness-design-long-running-apps).

### Long-running work

- **Supported:** save the work itself, not only the chat. Recovery was correct 8% of the time from chat alone and 100% with saved working states ([Crab](https://arxiv.org/abs/2604.28138), authors' own system). Write fixes back into the saved version: without that, success fell from 90.7 to 25.9 in one setup test ([HerAgent](https://arxiv.org/abs/2611.18443)).
- **Habit so far:** diaries over many days, JSON instead of plain notes, and plans for several scenarios. We found no controlled test showing a benefit.

## The harness map

Checked 23 December 2026. "DeepSeek" means the documents say it works; we ran none of these.

| Kind | Name | Licence and state | DeepSeek? | What stands out |
|---|---|---|---|---|
| Vendor | Claude Code | Commercial, 2.1.357 | Whole session only, unsupported by Anthropic | Richest hooks, skills and subagents; about 33,000 tokens of start-up text |
| Vendor | Codex CLI | Apache-2.0, 0.180.0 | Yes | Fixed-format answers from a command |
| Vendor | DeepSeek Harness | MIT, preview | Yes | Fits Flash; still changing |
| Vendor | Qwen Code, Kimi Code | Apache-2.0 and MIT, active | Not confirmed | Tuned to their own models |
| Vendor | Gemini CLI | [Closed to consumers](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) since June | No | Use Antigravity instead |
| Open | **Pi** | MIT, 1.11.0 | Yes | Four tools; best cost for its success in HarnessTax |
| Open | **OpenCode** | Active, 1.19.6; licence not checked | Yes | A different provider for each helper |
| Open | Goose | Apache-2.0 | Not named | Helper model set by one setting |
| Open | mini-swe-agent | MIT, 3.1.0 | Through a model library | About 100 lines; a good baseline |
| Open | Aider | Last release February 2026 | Yes | Architect and editor split; slowing down |
| Toolkit | LangGraph with [Deep Agents](https://raw.githubusercontent.com/langchain-ai/deepagents/HEAD/README.md) | Active | Yes | Saves state; you write code |
| Packs | Superpowers, BMAD, Spec Kit, OpenSpec, GSD Core | MIT, active | Depends on the harness | One vendor test: 40 to 42 of 50 tickets against 36 without ([Uvik](https://uvik.net/spec-driven-development-benchmark/)) |
| Fleets | [Gas Town](https://simonwillison.net/2026/Aug/4/steve-yegge/), [Vibe Kanban](https://raw.githubusercontent.com/BloopAI/vibe-kanban/HEAD/README.md) | Burned down; sunsetting | n/a | Avoid |
| Personal | [Hermes Agent](https://raw.githubusercontent.com/NousResearch/hermes-agent/HEAD/README.md) | MIT, 0.19.0 | Yes | Model per helper, timed jobs |
| Research | PANINI-DR, MiroFlow | Research code | Not confirmed | Written plan plus saved state: +16.7 points ([2610.15208](https://arxiv.org/abs/2610.15208)) |

## Don't rebuild

| Instead of building | Use |
|---|---|
| An agent loop | Claude Code or Pi |
| Model choice for each helper | Claude Code's `model` setting (Claude only) or OpenCode's agent settings |
| A skill loader and index | Claude Code skills, plus rules that load for certain folders |
| "Not done yet" enforcement | A stop hook, or `/goal` |
| Permission gates | Claude Code's allow, ask and deny rules, and a hook before each tool call |
| Resume and undo | `claude --resume` and checkpoints; Git for files changed by commands |
| A planning process for code | OpenSpec, only for new features; it did not help on bug fixes |
| An advisor built on Claude Code's own advisor | Nothing: it [switches off on 5 January 2027](https://code.claude.com/docs/en/advisor.md) |

## Real gaps

1. **Missed evidence.** No tested check asks "was something relevant left unread?"
2. **Brain and cheap workers on research or writing**, compared fairly with one cheap model alone.
3. **Quote checks that survive messy text.** Plain matching caught every planted change of meaning, but matched only 37 to 81% of real quotes, depending on how strict it was ([gTrex](https://www.cmu.edu/tepper/accounting-lab/publications/working-papers/pdfs/aarl-wp2026-06_gl_gtrex-2026-12.pdf)).
4. **A working Claude and DeepSeek pair** with a spending cap and a receipt for each worker job.

## The recommended base

**Claude Code as the brain, Pi as the worker, joined by one command.** Claude Code runs `pi --print` with DeepSeek Flash, a short job and a short list of allowed tools. The worker writes quotes to a file. Plain code checks them, and the brain reads only what passed.

- **Why this split:** Claude Code cannot give its helpers a different provider. OpenCode can, but a Claude plan login may not be [used through other tools](https://code.claude.com/docs/en/legal-and-compliance), so its brain would need paid API access. Calling Pi as a command should keep Claude on its normal login (our reading of the terms).
- **Licence:** Claude Code is commercial. Pi is MIT.
- **Cost:** the brain comes from the existing plan's allowance. Pi with Flash averaged about $0.019 an attempt on ShellBench, an estimate at list prices.
- **Missing:** the quote check, a spending cap, a job log, and proof that DeepSeek's tool calls work through Pi. DeepSeek returns [an error](https://github.com/anomalyco/opencode/issues/24122) if its thinking text is not sent back.
- **If it fails:** use OpenCode for the worker. If Haiku alone does as well, skip DeepSeek altogether.

## Our analysis

**1. A harness removes ways to fail; after that it is a cost.** This fits both sides of the conflict: broken tools, short limits and bare loops leave failures to remove, and finished products leave few. The [21 gaps](analysis/swings.py) were picked by hand, and published gaps lean large, so they show a pattern and not an average. *It would be wrong if* two finished harnesses, with ample time and untouched tasks, still differed by over 10 points in repeated tests.

**2. The brain's start-up text can cost more than the workers.** Claude Code sends about 33,000 tokens before any work, against 7,000 for OpenCode ([Systima](https://systima.ai/blog/claude-code-vs-opencode-token-overhead), a July test). At Fable's $8 per million, one fresh uncached call costs about $0.26 for that text alone. The plan's estimate is $0.06 to $0.26 for a whole task. So use one continuing session, or a stripped-down call. For Flash workers the same extra text costs $0.54 per 100 jobs with caching and $7.80 without ([script](analysis/overhead.py)). *It would be wrong if* the current version starts smaller, which one logged call would show.

**3. A cheaper worker can't rescue a dear brain.** The plan puts 85 to 95% of the cost in the brain. Even free workers would then save only 5 to 15%. The saving has to come from the brain reading less. That is what happened in the small reading test, and not in coding, where directing cost more than doing. *It would be wrong if* a logged run showed workers taking most of the bill.

**4. Small trials can't settle harness questions.** If chance alone flips 13% of results, a true 10-point gap is found 4% of the time with 20 tasks, 49% with 100 and 83% with 200 ([script](analysis/tasks_needed.py)). For small tests, look for large effects, count specific errors, or compare cost, which is much easier to see.

## Tests worth running later

1. **Does the pair run at all?** One Claude Code session sends 5 reading jobs to Pi with Flash. Costs a few cents of DeepSeek credit. Any failed tool call or unlogged cost: try OpenCode.
2. **Does the brain earn its place?** 30 reading questions with known answers and quotes, three ways: Haiku alone, Sonnet alone, Opus with Haiku workers. All inside Claude cloud sessions. If Haiku alone is within one or two answers, drop the brain for this kind of work. Add DeepSeek only if the brain wins.
3. **Does a missed-evidence check work?** 20 document sets, each with one planted fact that reverses the answer. Compare no check, the standing rule, and a keyword scan in code. Keep the scan if it finds at least 5 more than the rule.
4. **Rule placement.** One rule, 40 runs each: in CLAUDE.md, or repeated just before the task. If the published gap is real, this shows it clearly.

## Corrections to the plan

- **"The rule added 5 to 47 points" (step 4, finding 9).** For Claude it was 5 to 8, with ranges touching zero. The large gains were on Codex.
- **The advisor pattern as nearest prior art.** Claude Code is switching its advisor off on 5 January 2027 and recommends one strong model.
- **The process library trial, 6 of 7 against 5 of 7.** That is one task, well inside chance.
- **Up to 16 parallel workers.** Splitting work does not always save time: subagents made runs 24% longer in one test ([HarnessTax](https://arxiv.org/abs/2612.05657)).
- **A JSON diary updated by patches, and backup plans.** Treat both as preferences. We found no test showing that either helps.

## Open and unverified

- Nothing here was run. Commands and DeepSeek support come from documents.
- The rule-placement result (38.1% against 1.7%) and the 30B planning result were each opened by one helper only.
- Whether the 33,000-token figure still holds for the current Claude Code.
- Licences of OpenCode and Copilot CLI, and the state of Cursor's and Amp's command-line tools.
- No study we found compares harnesses on long-form writing with the model held fixed.
- One paper's 28-point swing ([2605.15184](https://arxiv.org/abs/2605.15184)) was left out because its own tables disagree.
