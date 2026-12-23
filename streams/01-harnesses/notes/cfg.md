# cfg: what plain Claude Code configuration already gives (ideas F1, F6, F8, F9, P1, P2, P7)

Claims saved under helper `cfg`: 40 (IDs 01-cfg-01 to 01-cfg-40; file streams/01-harnesses/claims/cfg.jsonl). All quotes re-checked against the opened pages.

## What exists as settings (do not build)
- **F1, model per role.** Subagents run on the parent's model by default; a `model` field (sonnet, opus, haiku, fable, full ID, or inherit) sets one per subagent. `CLAUDE_CODE_SUBAGENT_MODEL` forces one model on all subagents. `opusplan` runs opus in plan mode and sonnet to execute. Agent-team teammates pick a model in a fixed order. Workflows are a script the runtime runs, resumable in the session.
- **F1, cheaper providers.** DeepSeek's guide sets `ANTHROPIC_BASE_URL` plus `CLAUDE_CODE_SUBAGENT_MODEL=deepseek-flash`. But Anthropic's gateway page says it "doesn't support routing Claude Code to non-Claude models through any gateway" (01-cfg-30). That is a support gap, not a proof of failure.
- **F8, check before finishing.** A Stop hook can prevent stopping. A Stop agent hook can Read/Grep for up to 50 turns over `transcript_path`. The `/goal` command is a built-in prompt-based Stop hook.
- **F9, code checks.** PreToolUse can block a call; PostToolUse runs after success; SubagentStop can block a subagent from stopping. Rules evaluate deny, then ask, then allow.
- **F6, state.** Auto memory loads the first 200 lines or 25KB of MEMORY.md. Checkpoints keep 100 snapshots. `claude --resume` and `--continue` reopen sessions. Task tools exist.
- **P1, index plus loaded skills.** Skill descriptions are cut at 1,536 characters. The listing budget is 1% of the context window. `disable-model-invocation: true` hides a skill from automatic use. `paths` scopes rules.
- **P2/P7.** Plugins bundle skills, hooks and agents. Rules in `.claude/rules/` load every session or when matching files open.

## Limits and gaps
- Advisor tool (a cheap-main, strong-advisor pairing): deprecated, off 5 January 2027 UTC (20 January for some cloud setups). The docs now recommend one strong model.
- Agent hooks are marked experimental. Default timeouts: 600 s command, 30 s prompt, 60 s agent. Up to 12 prompt or agent hooks run at once.
- The transcript file may lag the current turn when a hook fires.
- Checkpoints do not track Bash edits, and subagent edits are usually not captured.
- Compaction can lose early instructions; the docs say put persistent rules in CLAUDE.md.
- Task tools are off by default on models newer than Haiku 4.5, Sonnet 4.6, Opus 4.7 (01-cfg-31).
- Agent teams are experimental and off by default, with known resumption limits.
- Subagent concurrency: 64 (over 4 GB RAM) or 32.
- Sandbox: Claude can ask to run a command outside it after a failure (01-cfg-26).

## Surprises
- The advisor is already scheduled to turn off, so building an advisor pattern now is a poor bet.
- Stop hooks plus transcript search cover most of F8 with no code beyond a hook config.
- The DeepSeek page's model names differ between a search snippet and the page; the page itself says deepseek-flash.

## Open
- Whether a hook's 50-turn search is reliable is untested. Checking it needs an experiment, not docs.
- I did not open the goal, env-vars, or settings-reference pages in full, nor the permission classifier or the mods pages.
- Not opened: https://code.claude.com/docs/en/agent-sdk/hooks.md, https://code.claude.com/docs/en/plugins/components.md (only the search snippet was read), https://code.claude.com/docs/en/plugins/loading.md.

Our reading: the docs cover most of F1, F6, F8, F9 and P1 with settings. The biggest gaps are the non-Claude-model route and the lack of any built-in retrieval over rules or skills beyond the listing budget.
