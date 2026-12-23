# Lead notes, stream 01

## Wave 1 (started 23 Dec 2026)
20 questions, two of them run twice (Haiku `-h`, Sonnet `-s`): `small-models` and `big-swings`.
Others: vendor-map, open-map, packs, fleets, sdks-personal, research-harnesses, noncoding-transfer, prompt-tools, verify-retry, subagents-planning, memory-files, long-running, cc-config, missed-evidence, code-gates, thrown-away, negatives, base-deepseek, noise-stats, survey-anatomy.

Leads found by the lead, given to scouts: 2609.40303, 2610.04178, 2609.05736, 2612.33451, 2612.27703, 2612.31933, 2612.04222, 2607.06764, 2611.41619, 2610.00651, 2602.07150, 2612.29384, 2612.09954, 2612.09551.

## Decisions
- HarnessTax goes to a reader, together with the strongest "big swing" papers, once scouts have found those.

## Tools, hooks and rules: what did not work as described
- The private kit file tool saves files into a deep folder, not a fixed path: find it with `find`.
- Protocol says a wave is 12 to 20 scouts; this trial has 24: 20 questions plus two asked twice, which needs four helpers.

## HarnessTax, read by the lead (claims lead-01 to lead-10)
- Model choice moves success about nine times more than harness choice. Component changes in Codex: average effect on success within 5 points, cost from -63% to 24 times.
- The gap only opens on long tasks, and the reasons found are system faults, not cleverness: missing timeout, request-size crash, background server killed, refusals retried or not, wait limits. Our reading: a harness raises success by removing ways to fail, and once those are gone it is only a cost.
- It cannot see gaps under 8 to 14 points for one model. "No difference" means "no large difference".
- Warning for F1: same-model subagents cost 3 to 24 times more and gained nothing. Cheap-model subagents are untested there.
- Working explanation of the 0 vs 20 point conflict, to be tested against the scouts' findings: (a) mature general harness vs crippled or missing one, (b) tuned on the test tasks, (c) weak models, (d) task kind not trained for, (e) noise and best-of-many.

## Working ideas
- Base option nobody listed: Claude Code stays the planner on its own login, and calls a headless cheap harness (`pi -p`, `opencode run`, DeepSeek's `dsh`) as a shell command or MCP tool. No gateway, each side keeps its own cache. Needs a check: exact headless flags, JSON output, and that the terms allow it.
- vendor-map-20: the 2.1x is Fable 5 on TB4 only; the mean over models is 1.31x.
- Claude Code's advisor is deprecated, off on 5 Jan 2027 (cfg-02). Check the exact words before use in the report.
- Tool note: scout `survey-anatomy` hit its 60-turn limit before writing notes; its claims were safe. The scout rule "stop after about 40 tool calls" is not followed by all.
- Correction: `survey-anatomy` had saved 28 claims, under the name `anatomy`. Several scouts shorten or change their helper name (`cfg`, `anatomy`, `scout01`, `harnesses-h1`), so claims are hard to match to a helper. Fix: say "NAME is exactly ..." in the agent file.
- A scout saved raw downloads (READMEs, npm records) in `notes/`. They held strangers' email addresses, so **every save was refused for the whole session until they were moved out**. One helper can block all saving. Fix: tell scouts to keep downloads out of the repository, and let `save.sh` leave out a bad file instead of refusing everything.

## Haiku against Sonnet, final (two questions, each asked twice)
1. **Swings:** only Sonnet found what settles the conflict: METR's null result, reruns against swaps (2610.04433), 35 releases with no gain (2607.03691), the harness that gained 7.3 where tuned and 0.4 elsewhere, and the leaderboard entry with answer files.
2. **Swings:** Haiku found things Sonnet missed: HAL, the Terminal-Bench 2 paper's own table, and scaffold at 0.3% of the variance. It also read GAIA rightly as 14 points, where Sonnet reported 28.
3. **Small models:** Sonnet found the three papers that bear on DeepSeek Flash (2612.02442, 2609.24974, 2609.32459). Haiku went to models under 5B, which matter less here, but found the best part-by-part study (2609.20804) and Terminus-4B.
4. **Mistakes:** both accepted 2605.15184, whose tables disagree. Haiku put search-snippet figures in a claim (and said so). Sonnet mixed up model order once (small-models-s-23) and overstated -10 and -22.
5. **Working habits:** Haiku hit its turn limit before writing notes on small models and drifted from its brief; Sonnet finished both. Use Haiku for width, Sonnet for what decides a verdict, and a second reader for either.

## Corrections to my own HarnessTax claims (second reader, 01-read-harness-null)
Use these wordings in the report:
- lead-04 (subagents 3x to 24x): only the 3x test on Terminal-Bench 2 changed delegation alone. The 10x to 24x tests also changed how many ran at once, depth, fresh context, and the parent's model and effort. No cheaper subagent model was tested in a controlled way.
- lead-07 (tool text is 94% of extra cost): Fable 5 on SWE-bench Lite only. With Luna, subagents are 72% of the extra cost.
- lead-03 (smallest visible gap 8 to 14 points): an approximation. The exact test needs about 12.5 to 16 per pair, about 7 averaged over models.
- lead-05: two of the seven changes alter tools and calling mode together; the upper bound on a loss is a little over 5 points.
- lead-02: 0.16 is Terminal-Bench 4 only; the harness spread intervals include zero.
- lead-08: the 1.47x cost figure is not detectable on its own.

## Second readings in so far (lead)
- read-harness-swing: drop the 28-point grep figure (2605.15184; its own tables disagree). GAIA "28" is 14 on the primary slice (2606.08529). 2609.05736 is a real held-out gain, but over a generic default with a small model. None of the three shows gains over a mature default.
- read-weak-models: DeepSeek Harness vs a shell-only loop on V4.1 Flash (28.9 vs 23.8) is untested for significance and left out of the pooled figure. "Weaker models gain more" is not agreed across papers; fit to the model and task type explain more. small-models-s-23 numbers belong to Qwen3.7-Max first, V4-Pro second.
- headless-workers: one measured cheap-worker-under-planner test exists (author's own blog, n=3, 10 reading questions): Sonnet 5.5 plus Flash workers $0.017 vs $0.087 alone, both 10/10, but Haiku alone cost $0.0044 and was faster.
- read-delegation: fleets-20 is wrong on "single run" (ProgramBench ran twice; reruns differ by about 7 points, more than the average gap). fleets-22 overstated (median recovery 1.3 of 4.9). research-harnesses-06 does have an interval (+1.3 to +16.0) and is not equal in raw tokens (about 2.4x more input). **Changes an earlier line of mine:** cheaper helpers under a strong lead HAVE been tested, in coding: Sol with Luna helpers on NL2Repo -2.4 [-5.5, +0.4] at 1.7x cost, because the lead alone still cost 1.6x; Opus 5.5 with Haiku 4.5 worse on NL2Repo, higher on ProgramBench (one run). Untested: a strong planner with cheap workers on research or writing.

## Turn in the story: outside coding
- The non-coding scout (its claims are filed under `scout01`) found same-model gaps against finished products: legal +7 to +14 (2606.04602), science curation +23.6 (2606.21005), office work 42 vs 25 (2610.14828), and Claude Code and Codex at 0.00 on DeepSeek V4.1 Flash where OpenCode got 0.54 (2610.36405). So "mature swaps move only cost" may hold for coding only. Two readers sent: read-noncoding-gains, read-everyday-spread. Do not write the headline before they report. `analysis/swings.py` needs these rows.

## Second readings in, continued (lead)
- **Time limits** (read-time-variance): on Terminal-Bench 2.1 the Codex vs Terminus-2 gap goes 20.3 to -0.4 (GPT-5.4) and 29.9 to 5.3 (mini) with up to 32x time. Read off a figure; runs per task not given; OpenAI models only. Explains those gaps, not all big ones: Malena beat four harnesses by 15 to 38 medal points at equal 24 h.
- **Checks** (read-checks): a check pays when the checker knows something the worker does not (test, script, quote match, clearly stronger model). GPT checker on a weaker agent +3.4 to +6.5; same-model critic +0.7 to +6.2. "84 to 86%" is a share of logged incidents, NOT a rule-break rate. Search-first rule: +5 to +8 on Claude, intervals touch zero; "5 to 47" must not be used for Claude. Nobody tested a check that catches missed evidence.
- **Do not cite:** verify-retry-02, -04, -05; missed-evidence-02, -05. Reworded only: verify-retry-11, -12, -13; missed-evidence-01, -09, -10; negatives-01, -02; subagents-planning-02.
- **Memory files:** rule just before the task broken 1.7%, in AGENTS.md 38.1%, about 90% with no rule (memory-files-08). Model-written files: no gain, cost +20 to 23%.
- **Tuning on the test:** 54% of the gains harness search found on its own tasks were overfitting (negatives-15).

## Tool notes, more
- Several scouts hit the 60-turn cap before writing notes; "open nothing new, write up" by SendMessage worked. One saved under the name `scout01` instead of its given name. Claims are safe either way because they are saved as found.

## Drafting
- Everyday spread reader stopped at the usage limit after saving 10 claims, which answer its question. Not restarted. small-models-h and subagents-planning have claims but no notes file.
- The coordinator asked for a raw git command to move onto the cleaned history. CLAUDE.md allows only save.sh, and save.sh had already done the move (new protocol and digger present), so it was not run.
- Verdict claims with one opener only: memory-files-08 (2612.09551), small-models-h-35/-36 (2609.20804), long-running-26. Sent to the skeptic.

## Skeptic outcome (lead)
- Held: finished harnesses usually differ less than models; handoff numbers; 9 of 54; script figures; Pi as a command looks allowed.
- Changed in the report: F1 evidence, rule placement, planning by model size, missed-evidence gap, packs row, OpenCode licence, Pi and DeepSeek wording, P7 reasoning. Point 3 of the analysis was circular and was rewritten.
- **Delegent (2611.33098), opened by the skeptic and by the lead:** 663 of 694 search questions right alone and with a Qwen worker, brain cost $0.091 to $0.037. Coding: 29 of 50 both ways, $2.11 to $0.81 in all. The last column of its search table (194.2) is worker CALLS per question, not seconds. Worker cost for search is not counted, so our break-even is $0.054 / 194 = about $0.0003 a worker call.
- Not checked: Pi with DeepSeek never run; cloud access to DeepSeek; version numbers opened once; Aider's last release.
- Left out for length: the state of Qwen Code, Kimi Code, Gemini CLI (closed to consumers), Copilot CLI, Cursor and Amp; orchestrator code against plain prompt (2604.27891). Claims are saved.
