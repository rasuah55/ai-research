# Stream 02, helper claude-tools: Anthropic's own skill testing tools

Question: what do skill-creator (with evals), `claude plugin eval`, and `/skill-doctor` do, and what do they need?

## What exists

1. **skill-creator** (anthropics/skills, also the official marketplace plugin). A procedure in SKILL.md that tells Claude how to write test prompts, run with-skill and baseline subagents, grade assertions, aggregate a benchmark, view results, and tune the description. Scripts: `run_loop.py`, `run_eval.py`, `improve_description.py`, `aggregate_benchmark.py`. Agents: `grader.md`, `comparator.md`, `analyzer.md`. Cases live in `evals/evals.json` inside the skill directory.
2. **`claude plugin eval`** (CLI, early access per docs). Runs each case with the plugin and without it, three runs per arm by default, scores graders (regex, tool_used, tool_order, file_exists, llm judge with 2-of-3 votes, baseline judge), and reports Δ = with minus without. Needs Claude Code v2.1.269+ and git 2.31+.
3. **`/skill-doctor`** (built-in, GA Sep 4, 2026). Lists skills in the listing that were never invoked and their context cost. It runs no prompts and checks no output quality. Third-party tools with the same name are unrelated.

## What works, and when

- The baseline-versus-skill pattern is the official recommendation (code.claude.com/docs/en/skills, "Evaluate and iterate on a skill"). The docs say that leftover authoring context can hide gaps, so the runs should be fresh.
- `claude plugin eval` gives a with/without delta for plugins, which matches the question's "paired tests". Its graders can check tool calls and files, not only text.
- The description loop (run_loop.py) hides test scores from the rewriter, and picks the best description by held-out test score. Anthropic says it improved triggering on 5 of 6 document skills (vendor self-report, no numbers).

## What does not work, or is missing

- **Split applies only to descriptions.** run_loop.py holds out 40% by default, stratified, seed 42. No held-out split exists for skill bodies, assertions, or outputs. The docstring says 60/40.
- **No approval gate in code.** run_loop returns `best_description`; the SKILL.md tells the agent to show before and after scores. Nothing enforces human sign-off.
- **Trigger test is a proxy.** run_eval.py writes a temporary command file with the description and runs `claude -p` on the raw query. It counts a trigger when a Skill or Read call names that file. It does not install the real skill.
- **Baseline is no-plugin, not old version.** claude plugin eval's baseline removes the plugin; it cannot tell whether a rewritten skill beats the previous one. The blind comparator (comparator.md) is the only version-vs-version check, and SKILL.md calls it optional.
- **Statistics are thin.** aggregate_benchmark.py gives mean, sample stddev, min, max and a delta. No significance test. Plugin eval uses 3 runs per arm.
- **Judge risk.** Plugin eval docs warn that "a small judge model can mark a correct answer wrong". The llm grader uses a small judge by default.
- **Ceiling effect.** Tessl's write-up shows both with-skill and no-skill at 100% on a JS review example, so the test did not discriminate.
- **Claude.ai is weaker.** SKILL.md says to skip baselines, the benchmark, blind comparison and description tuning there.

## Cost

- skill-creator: the SKILL.md gives no dollar figure. It tells the agent to record `total_tokens` and `duration_ms` from task notifications, and says "This is the only opportunity to capture this data".
- plugin eval: "roughly cases × runs agent runs with the plugin and the same number again for the no-plugin baseline, plus three short judge calls per llm or baseline grader per run." Has `--max-cost-usd`. Dollar estimates are list-price only.

## Surprises

- Plugin eval has a publish path: the report can be uploaded to a claude.ai URL unless `--no-publish` is set.
- The docs say the command can be switched off server-side.
- The official skills docs say the skill-creator and plugin-eval formats "aren't interchangeable".

## Open

- GitHub API returned 403; file list comes from SKILL.md references and raw fetches.
- Not opened: `run_eval.py` in full, `references/schemas.md`, `agents/analyzer.md` in full, `assets/eval_review.html`, and the plugin-eval "Choose and weight graders" section.
- Not found: any independent replication of skill-creator or plugin eval results. Tessl's registry scores (85% quality, "1.90x average impact") are automated reviews, not outside benchmarks.

## Promising sources not opened in full

- https://tessl.io/blog/a-proposed-framework-for-evaluating-skills-research-eng-blog
- https://www.philschmid.de/testing-skills
- https://anthropic.com/engineering/demystifying-evals-for-ai-agents
