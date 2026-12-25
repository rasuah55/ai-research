# Two answers per gap

Made apart. The order was drawn at random.

# G1

**Question:** When a request concerns files in another repository or folder, which setups make the instructions, lessons, helper and script available, on a computer and in the cloud, and what does each cost to set up and keep?

## G1, answer A

#### Answer

**On a computer, install at user level, once.** It covers every folder with no flags:
- `~/.claude/CLAUDE.md` containing `@/path/to/private/CLAUDE.md`
- the helper linked into `~/.claude/agents/`
- a hook entry in `~/.claude/settings.json` pointing at the script

To keep it, run `git pull`.

**In the cloud, add the private repo to the session.** It costs one selection each time, but the hook won't run. If the hook matters, or you want one install for both places, package a plugin, add its private marketplace at claude.ai, and have a SessionStart hook print the instructions and lessons. Cloud behaviour here is **read, not tried**.

**Tried** (version 2.1.358, headless, one run each, in a cloud container):

| Setup | CLAUDE.md | Lessons | Helper | Hook |
|---|---|---|---|---|
| User level | ✓ | ✓ | ✓ | ✓ |
| Start inside private repo | ✓ | ✓ | ✓ | ✓ |
| `--add-dir` | ✗ | ✗ | ✓ | ✗ |
| + `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` | ✓ | **✗** | ✓ | ✗ |
| Same, import approved | ✓ | ✓ | ✓ | ✗ |
| `additionalDirectories` + variable, in `settings.local.json` | ✗ | ✗ | ✓ | ✗ |
| `@import` from work repo's CLAUDE.md, unapproved | ✗ | ✗ | ✗ | ✗ |
| Plugin | ✗ | ✗ | ✓ | ✓ |
| Plugin + printing hook | ✓ | ✓ | ✓ | ✓ |
| Folder above both repos | ✗* | ✗* | ✗ | ✗ |

\*Both loaded after Claude read a file inside the private repo.

For Claude's instructions: if the private repo sits below the working folder but its rules are missing, read a file in it. That doesn't bring the helper or hook.

#### Evidence

1. **Tried:** user level loaded 4 of 4 with Haiku 5.5, Sonnet 5.6 and Opus 5.6. All other rows used Haiku only. 2026-12-24.
2. **Read:** added folders load CLAUDE.md only with the variable. [Permissions][p]
3. **Read:** an Anthropic-hosted cloud session with several repositories runs no repo hooks. [Settings][s]
4. **Read:** project threads load each repo's CLAUDE.md and helpers, but no hooks. [Projects][j]
5. **Read:** plugins enabled on your claude.ai account load in cloud sessions. [Plugin loading][l] Private GitHub marketplaces are supported. [Plugins][c]
6. **Read:** hook output over 10,000 characters is replaced by a file path and a preview of up to 2,000. [Hooks][h]

#### Against it

A plugin is one package for both places and updates from its repository. It's the better choice if you use the cloud often. It costs restructuring the repo, and growing lessons can hit the 10,000 cap.

#### Doubts

- I did not try a real cloud session with two repos, a synced plugin or a setup script. That an ordinary two-repo session loads CLAUDE.md is my inference. This container sets the variable above, and the docs don't say this plainly for non-project sessions. Check with `/memory` the first time.
- A [setup script][e] can write `~/.claude/CLAUDE.md`. Whether a helper or hook written that way works is untested.
- Interactive mode may prompt where headless mode silently skipped.
- The text loaded costs the same context however it arrives, and `@import` saves none. Keep the lessons short.
- Ranking user level first is my judgment.

#### Elsewhere

- CLAUDE.md files in a session's scratchpad folder are silently not loaded (tried), so trials there falsely show nothing.
- Explore and Plan helpers [skip CLAUDE.md][a], so repeat essential rules when delegating.

#### Sources

I read the relevant sections, not every page in full.

[p]: https://code.claude.com/docs/en/permissions
[s]: https://code.claude.com/docs/en/settings
[j]: https://code.claude.com/docs/en/claude-projects
[l]: https://code.claude.com/docs/en/plugins/loading
[c]: https://claude.com/docs/plugins/overview
[h]: https://code.claude.com/docs/en/hooks
[e]: https://code.claude.com/docs/en/cloud-environments
[a]: https://code.claude.com/docs/en/sub-agents

- [Permissions](https://code.claude.com/docs/en/permissions)
- [Settings](https://code.claude.com/docs/en/settings)
- [Projects](https://code.claude.com/docs/en/claude-projects)
- [Plugin loading](https://code.claude.com/docs/en/plugins/loading)
- [Plugins](https://claude.com/docs/plugins/overview)
- [Hooks](https://code.claude.com/docs/en/hooks)
- [Cloud environments](https://code.claude.com/docs/en/cloud-environments)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Memory](https://code.claude.com/docs/en/memory)

## G1, answer B

### G1: where `way` reaches

#### 1. Answer
**Computer:** start in `way` and add the other folder (`claude --add-dir ../other`). Nothing to set up; all four work. To start anywhere, install once per machine: `~/.claude/CLAUDE.md` holding `@/path/way/CLAUDE.md`, a link to `fresh.md` in `~/.claude/agents/`, and the hooks in `~/.claude/settings.json`.

**Cloud:** pick `way` and the other repository when starting. Expect no script; put its two jobs in one `CLAUDE.md` line, and write "Read lessons.md" beside `@lessons.md`.

**Fix `look.py`:** outside `way`, `$CLAUDE_PROJECT_DIR` is the wrong repository. It must find `way` from its own path.

Computer, tried (Rules, Lessons, Helper, Script):

| Setup | R L H S | Cost to set up and keep |
|---|---|---|
| Start in `way`, add other | y y y y | none; other's `CLAUDE.md` needs one `env` line |
| Start in other, `--add-dir way` | n n y n | flag every time |
| …plus `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` | y **n** y n | lessons load only after approving the import |
| …plus `--settings file` with hooks | y n y y | one more file and flag |
| User level | y y y y | three entries per machine; pull |
| Plugin whose start hook prints the rules | y y y y | build and update a plugin; 10,000-character cap |

Cloud, read only:

| Setup | What arrives | Cost |
|---|---|---|
| `way` + other at start | no script; rules and helper probably | none |
| Copy into each repository | all four (one-repository session) | sync every copy; public if the repository is |
| Setup script fetches `way` | needs `way` attached anyway; cached, so goes stale | a script |
| Plugin on the claude.ai account | helper, script, rules via script | build, upload or connect a marketplace |

#### 2. Evidence
Opened or run 2026-12-24; docs undated. Trials: Claude Code 2.1.358, `-p`, fake API, so **no model ran**.

1. `--add-dir` loads agents, but `CLAUDE.md` only with the variable, and no hooks [D1]; tried.
2. `@lessons.md` was silently dropped when `way` lay outside the working folder, and loaded once approval was recorded (tried; approval is documented [D2]).
3. Anthropic-hosted sessions with several repositories run no repository hooks [D3, D4].
4. `~/.claude` and user-scope plugins don't reach the cloud [D4].
5. Synced account plugins download into cloud sessions [D5].
6. Project threads load every repository's `CLAUDE.md` and agents, not hooks [D6].

#### 3. Against
A plugin is one package for both places, and the only route I found that may carry the script into a two-repository cloud session. Docs say synced hooks load in terminals, but for cloud only that plugins download. If a trial shows the hooks run, it beats the `CLAUDE.md` line.

#### 4. Doubts
- No multi-repository cloud session was tried. Whether ordinary (non-project) ones load each `CLAUDE.md` or follow imports is unread.
- This one-repository cloud session did load `CLAUDE.md` and agents (one observation).
- Interactive dialogs were not tried.
- Recommendations are my judgment. User level puts `way` into every session.

#### 5. Elsewhere
- Claude Code 2.1.358 refuses to load a `CLAUDE.md` in a scratchpad-like folder, and says so only in the debug log: old-against-new instruction reruns there test nothing (tried).
- A fake API endpoint shows what a setup loads, free.

#### Sources
- D1 https://code.claude.com/docs/en/permissions
- D2 https://code.claude.com/docs/en/memory
- D3 https://code.claude.com/docs/en/settings
- D4 https://code.claude.com/docs/en/cloud-environments
- D5 https://code.claude.com/docs/en/plugins/loading
- D6 https://code.claude.com/docs/en/claude-projects
- Hook cap: https://code.claude.com/docs/en/hooks
- Account plugins: https://claude.com/docs/plugins/overview
- Trial scripts: `trial/run.py`, `trial/fake.py` (run outside any scratchpad)

# G2

**Question:** For a judgment that nothing outside can test, how do one pass, more effort, a second look in the same session, a review by a fresh reader and a separate second answer compare, in the quality of the final answer and in cost?

## G2, answer A

### gap 2, second looks on judgments nothing can test

#### 1. Answer

**Nobody knows the full ranking.** I found no study comparing all five on open judgment at known cost. What the pieces support:

- **Default:** one pass, capable model, normal effort.
- **Skip the same-session re-check:** no shown gain.
- **More effort** helps on average, with shrinking returns.
- **If a mistake would be costly:** get one separate answer from a fresh session, without yours. Where they differ, check the evidence.
- **For long work**, use a fresh review instead. Show it no earlier verdict; treat findings as claims.
- **For numbers**, average separate answers.

Preferring a separate answer to a review is **my judgment**; I found no direct comparison.

#### 2. Evidence

1. **Fresh session** (Claude Opus 4.6, planted errors, Oct 2026). F1: one same-session review 27.1%, a second 21.7%, a fresh one 28.6%. Fresh beat the second, not clearly the first (p = 0.26). [1]
2. **Effort** (Anthropic's own tests, read Dec 2026; AI-graded). Fable 5.2 reports: low 54.5% at $1.49, high 57.7% at $4.82. Opus 5.5 defect search: medium 0.827 at $200, high 0.850 at $236. [2]
3. **Forecasts, scored by outcomes.** Brier (lower is better): mean of 10 runs 0.114, one run 0.118 (Nov 2025; base model not identified in what I read) [3]. Mean of four different agents 0.125, its Opus 4.6 member 0.130 (Apr 2026), about twice the cost by my sum. [4]
4. **Grading against human scores** (GPT, Gemini, 2026): more effort helped; voting over up to 7 runs did not. [5]
5. **Anchoring** (8 models incl. Claude 4.5 Sonnet, Aug 2026): a shown prior score blocked 48% of error corrections. A warning did not remove the overall effect. [6]

#### 3. Against it

- **Higher effort may beat a second answer:** in [5] extra runs added nothing.
- **A different model may matter more than a fresh session.** A fresh Claude review plus another maker's matched 56.7% of planted errors, two Claude reviews 42.7% (Oct 2026). Two reviews by the other model were not significantly worse, so it may be skill. [7]
- **Copies may add nothing.** Picking among three Opus answers beat a single one 51% of the time (chance); among three different models, 81%, or 61% with independent judges (AI judges). [8]

#### 4. Doubts

- [1] and [7] share an author, and [1] withdrew part of its first claim.
- A written recommendation can't be averaged; merging can do worse than picking one [8].
- When answers differ, nothing shows the asking model settles it well.
- No cost-matched test of effort against two answers found, nor any on Haiku 5.5 or the 5.6 models.

#### 5. Elsewhere

- Models picking their own effort from the task text had no consistent edge over random choice [9].
- With a real check, start low and redo only failures high [2][9].
- A higher effort level can fail tasks a lower one solved [9].

#### Sources

1. https://arxiv.org/pdf/2603.12123
2. https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
3. https://arxiv.org/pdf/2511.07678
4. https://arxiv.org/pdf/2604.26106
5. https://arxiv.org/pdf/2604.26954
6. https://arxiv.org/pdf/2608.25869
7. https://arxiv.org/pdf/2610.01471
8. https://arxiv.org/pdf/2603.20324
9. https://arxiv.org/pdf/2610.34491

All opened; I read the relevant parts, not the whole.

## G2, answer B

**The question:** no study I found compares all five on judgment, and "which kind of second look" matters less than which model answers and whether the second look brings new information.

#### Answer

The full ranking is unknown. My best-supported rule:

1. **One pass, on the best model the stakes justify, at default effort.** Don't add a routine "check your answer".
2. **If it matters, spend on model or effort first.** Neither takes any of your attention. Don't have a cheap model draft and a stronger one review; ask the stronger one directly.
3. **Correct on new evidence**, such as a source, test, search or fact from the person, not on rereading.
4. **For a number or probability**, average independent answers. Don't have a model pick the "best" one.
5. **For finding flaws in a piece of work**, a fresh reader is reasonable and a different model may catch more. That it improves a verdict is unshown.

Rough cost: a same-session look mostly costs its new output, since cached input on Opus and Sonnet 5.6 is [0.05× the base price](https://platform.claude.com/docs/en/about-claude/pricing). A fresh reader pays to read everything again. A second answer plus merging is over 2×. In Claude Code, subagents [count against the same usage limits](https://code.claude.com/docs/en/sub-agents).

#### Evidence

1. **Model and combining, later-revealed answers.** [BTF-2](https://arxiv.org/pdf/2604.26106), April 2026, 1,367 forecasts, lower score is better. Opus 4.6 scored 0.130 at $0.55 a question, and the same on a rerun. Averaging four different models (Opus, Gemini 3.1 Pro, GPT-5.4, Grok 4.2) gave 0.125, at about $1.23 by my addition.
2. **Current models.** [BTF-3](https://evals.futuresearch.ai/#btf3), June–August 2026. Opus 5 at xhigh scored 0.120 (about $0.66), Sonnet 5 at xhigh 0.142 (about $0.25), costs read from its chart. A synthesis of several runs scored 0.116, cost not shown.
3. **Kinds of second look.** [AIA Forecaster](https://arxiv.org/pdf/2511.07678), November 2025, o3. One forecast 0.118, mean of ten 0.114. A judge that only read them scored 0.117, one that picked the best 0.119, one that searched to settle disagreements 0.1125.
4. **Effort, expert-graded.** [GDPval](https://arxiv.org/pdf/2510.04374), October 2025. GPT-5 at low, medium and high effort scored 32.7%, 35.6% and 38.8% against professionals (o3: 29.8, 30.8, 34.1). A self-check prompt took high to 43.1%, partly by fixing visible formatting. Error bars are wide.
5. **Same session or fresh.** [Cross-Context Review](https://arxiv.org/pdf/2603.12123), revised October 2026, Opus 4.6, planted errors (higher is better). One same-session review scored 27.1, a second one 21.7, a fresh reader 28.6. Fresh did not significantly beat one same-session review.
6. **Stronger reviewer.** [Zhang and Shrestha](https://arxiv.org/pdf/2610.15897), November 2026, open models, checkable answers. Review beat the stronger model alone in 9 of 96 pairings, at 2.6–2.8× its cost, because reviewers followed the draft.

#### Against it

- Anthropic's [Fable 5 guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) says fresh-context verifiers "tend to outperform self-critique" on long tasks. It gives no numbers.
- In a [cross-model study](https://arxiv.org/pdf/2610.01471) (October 2026), one fresh Claude review plus one from another model found 56.7% of planted errors, against 42.7% for two fresh Claude reviews.

#### Doubts

- None of the outcome or expert studies tests a same-session second look, and none of these six tests Haiku.
- Effort's effect on current Claude models' judgment is unmeasured in what I read.
- The forecasting work includes web research, so it isn't pure judgment. BTF's authors sell a forecasting agent.
- The review studies are small or use checkable answers. The first has one author and excludes a run it couldn't verify.
- Rules 1–3 are my judgment from indirect evidence, especially putting model and effort ahead of a second look.

#### Elsewhere

- Anthropic says to [remove self-check instructions for Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), which can cause over-verification.
- Changing effort mid-conversation [breaks the prompt cache](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5) unless done per message (beta).
- Haiku 5.5 costs a twentieth of Sonnet 5.6 per token for prompts under 100k, so test whether several Haiku answers beat one Sonnet answer.
- Single runs vary enough that evaluations should report run-to-run spread.

#### Sources

- [BTF-2 paper](https://arxiv.org/pdf/2604.26106)
- [BTF-3 leaderboard](https://evals.futuresearch.ai/#btf3)
- [AIA Forecaster](https://arxiv.org/pdf/2511.07678)
- [GDPval](https://arxiv.org/pdf/2510.04374)
- [Cross-Context Review](https://arxiv.org/pdf/2603.12123)
- [Review Rarely Beats the Stronger Model](https://arxiv.org/pdf/2610.15897)
- [Cross-model review](https://arxiv.org/pdf/2610.01471)
- [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)

# G3

**Question:** How accurately do current models judge, before or during work, how much a request needs, and what changes that accuracy?

## G3, answer A

**The question needs a small change.** "How well can the model size up this request?" matters less than "what cheap check shows that this attempt isn't enough?"

#### Answer

Models judge this weakly: often better than chance, usually overconfident, and poor at predicting cost. Judging mid-task doesn't reliably help. So the instructions should say:

1. Don't run a separate step to rate difficulty. Start at default effort, with the cheapest model that usually handles that kind of work.
2. Take a quick look at the material before judging. Wording misleads.
3. Trust tests, builds and reproductions over confidence. If there is no check and a mistake is costly, start stronger.
4. When reviewing, hunt for how it fails instead of asking whether it is right.
5. After a failed check, try once more. If the model tried properly with full context and still failed, move up, with a short fresh brief instead of the transcript. If it skipped work, raise effort.
6. Treat overrunning a budget as a reason to reassess, not to restart automatically.

#### Evidence

1. **Success (Feb 2026; 100 hard coding tasks):** Claude Opus 4.5 was 37 points overconfident beforehand. It ranked passes above failures 64% of the time (50% is chance; interval 49–78%), and 62%→52% as work progressed. A bug-hunting review beat a plain one (64% vs 55%, not statistically significant). GPT-5.2-Codex and Gemini 3 Pro were also overconfident. [1]
2. **Cost (v4, Dec 2026):** Sonnet 5 and Opus 5, after exploring the repository, predicted only 0.07× and 0.12× of actual input tokens. After correction, correlation was about 0.55. Separately, 4.6% of tasks humans rated under 15 minutes cost more than the average over-an-hour task. [2]
3. **Newer is better (Dec 2025; short Python tasks):** Overconfidence fell from about 36 points (Haiku 3.5) to 10 (Sonnet 4.5), and ranking rose from about 55% to 73% (read from a figure). On multi-step tasks, reasoning models did no better. [3]
4. **Retries (Nov 2026):** Run-to-run chance explained 42% of outcome variation. Sending every failure to a second model added 6.9 points; picking a model per task up front added 0.4. [4]
5. **Switching (Aug 2026):** Haiku 4.5 alone passed 60.7% at $0.40; Opus 4.7 alone 79.2% at $0.72. Handing Haiku's transcript to Opus mid-task gave 69.2% at $1.61. Restarting Opus fresh cost $0.90, including Haiku's spend. [5]

#### Against

- Self-prediction has value. In an offline replay, declining predicted over-budget tasks avoided about 31% of cost, and prediction cost Opus 5 only 2.8% of a task. [2]
- A stronger watcher helps: Opus 5 judging Sonnet 4.6 runs scored 70–75%, against 60% for Sonnet judging. Net cost ran from 35% worse to 27% better. [6]
- Cheap-first can pay. With open-weight models and perfect tests it cut compute 16%, near an ideal router's 18%, but took longer. [7]

#### Doubts

- I found no self-judgment study of Haiku 4.5 or later, or any 5.5 or 5.6 model, and none testing how effort level changes self-estimates.
- **Cheap-first may barely save with Claude.** From [5], Haiku first and then Opus on failures is about $0.68 against $0.72. This is my rough arithmetic and assumes a perfect check.
- The six instructions are my judgment. "Try once more" and "fresh brief" go beyond what was tested: [4] switched models, and [5] switched at fixed points, not on failure.
- "Raise effort for skipped work" is Anthropic's guidance, not a measured result. [8]
- Nearly all the data is coding benchmarks.

#### Elsewhere

- Judge any failure predictor against task difficulty alone: difficulty scored 92%, trajectory readers about 62%. [4]
- Showing models their past record roughly halved one calibration error (0.107→0.062). [9]

#### Sources

I opened each and read the relevant sections, not every paper in full.

1. [Agentic Uncertainty Reveals Agentic Overconfidence](https://arxiv.org/pdf/2602.06948)
2. [How Do AI Agents Spend Your Money?](https://arxiv.org/pdf/2604.22750)
3. [Do LLMs Know What They Are Capable Of?](https://arxiv.org/pdf/2512.24661)
4. [Hard Issue, Weak Model, or Bad Run?](https://arxiv.org/pdf/2611.08285)
5. [The Handoff Tax](https://arxiv.org/pdf/2608.24358)
6. [StopLoss](https://arxiv.org/pdf/2610.25525)
7. [Timeout Cascades](https://arxiv.org/pdf/2611.24324)
8. [Claude model and effort level in Claude Code](https://claude.com/blog/claude-model-and-effort-level-in-claude-code)
9. [MarketBench](https://arxiv.org/pdf/2604.23897)

## G3, answer B

### Gap 3: can a model judge how much a request needs?

#### 1. Answer

**Only roughly: it sorts tasks somewhat, not well enough to decide alone.** I found no test of current Claude models on ordinary Claude Code requests.

- Don't let "easy" or "I'm sure" skip a check that matters.
- Start at the default effort. Spend more on something observable: a failed test, a mismatched source.
- Look at the material before estimating.
- For the draft instructions, keep "Ask again whenever something surprises you" and maybe add *"Feeling sure is not a check."* (Untested.)

#### 2. Evidence

1. **Predicting success is weak.** On 100 hard coding tasks, Claude Opus 4.5 told passes from failures at AUROC 0.64 [0.49–0.78] (0.5 is chance), 37 points overconfident; GPT-5.2-Codex 0.62, Gemini 3 Pro 0.53. Feb 2026. [A]
2. **Working on the task doesn't reliably help.** Same study, a quarter to three quarters through: Claude fell 0.62→0.52, Gemini rose 0.49→0.64. Elsewhere, Claude Sonnet (to 4.5) grew more overconfident along the way; reasoning models (Claude, OpenAI) did no better than others. Dec 2025. [B]
3. **Token estimates rank moderately and run low.** Correlation with real use was 0.43–0.65 for Sonnet 5, Opus 5 and Kimi K3. Raw input estimates averaged 0.22 of actual (four models). Exploring the repository first gave 0.61, against 0.43 from the issue alone, for 13% extra tokens (both corrected on past tasks). Revised Dec 2026. [C]
4. **Looks mislead.** On riddles altered so the plain reading is right, Claude Opus 4.6 scored 30% (98.8% on originals), Haiku 4.5 62%. Thinking was off. No self-estimate was measured. June 2026. [D]
5. **A later check can do far better, on look-ups.** A fresh Haiku caught 97% of 32 wrong Haiku answers and rejected 1% of right ones. This repository's test. [E]
6. **Outside control beat self-knowledge.** External control cut confident failures from 0.60 to 0.14 (5 models); showing models their calibration scores did nothing significant. April 2026, abstract only. [F]

#### 3. Against it

- The best token predictor, GPT-6 Astra, reached 0.77, and the models solving most tasks predicted best [C]. Claude's success estimates also improved across generations [B]. Current models may be clearly better.
- Anthropic advises keeping Claude's own per-request choice of how much to think until your tests show too much or little [G]. Cheap, but vendor advice without published accuracy.

#### 4. Doubts

- Unknown: how current Claude models judge need in code, writing or planning, and whether any instruction helps.
- Runs vary: even a near-ideal predictor correlates only about 0.8 with a single run [C].
- My judgment: where nothing can test a result, I know of no good signal.

#### 5. Elsewhere

- Claude tends to think less as a conversation grows; steer a late, hard turn in the prompt. [G]
- Budgets taken from agents' uncorrected token estimates will be far too low. [C]
- A "cheap signal" for escalating may only track how hard a question looks; test it against that. [H, abstract only]

#### Sources

- [A] [Agentic Uncertainty Reveals Agentic Overconfidence](https://arxiv.org/pdf/2602.06948)
- [B] [Do LLMs Know What They Are Capable Of?](https://arxiv.org/pdf/2512.24661)
- [C] [How Do AI Agents Spend Your Money?](https://arxiv.org/pdf/2604.22750)
- [D] [The Riddle Riddle](https://arxiv.org/pdf/2606.27103)
- [E] [Tests 1 and 2](../../../../evidence/results/Tests-1-and-2.md)
- [F] [MIRROR](https://arxiv.org/abs/2604.19809)
- [G] [Adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive)
- [H] [Evaluating Escalation Signals](https://arxiv.org/abs/2610.07354)

