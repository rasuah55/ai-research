# Headless workers: can Claude Code call a cheap DeepSeek harness as a shell command?

Stream 01, helper headless-workers. Claims are in streams/01-harnesses/claims/headless-workers.jsonl (27 verified). Nothing was run locally; all facts come from docs, READMEs and one measured blog test.

## What exists
- Pi: `pi --print "prompt"` (final text to stdout), `pi --mode json` (JSONL events). Tools via `--tools` allowlist, `--no-tools`, `--exclude-tools`. Model via `--model provider/id` and `--provider`. Sessions via `-c`, `--session`, `--fork`, `--no-session`. MIT. DeepSeek is a built-in provider with `DEEPSEEK_API_KEY` (claims 04-07, 15).
- OpenCode: current `opencode run` takes `--model`, `--format json`, `--continue`, `--session`, `--file`, `--agent`, `--auto`. No `--dir` on the commands page. The GitHub repo opencode-ai/opencode is archived; do not confuse it with the live project (claim 02).
- Codex: `codex exec "task"`; `--json` gives JSONL; `--output-schema` for a schema-shaped answer; read-only sandbox by default; `codex exec resume --last` or by ID. Apache-2.0. DeepSeek's own guide sets `model_provider = "deepseek"` with `wire_api = "responses"` (claim 08).
- Goose: `goose run -t/-i`, `--output-format json|stream-json`, `--resume`, `--no-session`, `--max-turns`, `--provider/--model`. Apache-2.0. No flag restricting built-in tools was found.
- dsh: headless profile `dsh --profile headless "run the tests"`, exits 0 or 1 (claim 10). Source is a secondary blog; the repo README only documents the web profile. MIT, developer preview with breaking changes (claim 23).
- Claude side: `claude -p --output-format json --json-schema ... --allowedTools "Bash(...)"` (claim 21).

## What works, and when
- Pi and OpenCode are the cleanest per-call provider switches on paper.
- Measured: OpenRouter (author's own test, 10 questions, 3 runs each) showed Sonnet orchestrator with DeepSeek V4.1 Flash workers at $0.017 per task vs $0.087 for Sonnet alone, both 10/10 (claim 16). But Haiku 5.5 alone cost $0.0044 and was faster (claim 17). Our reading: the saving came from keeping file reads out of the planner, not from DeepSeek specifically.

## What doesn't, or breaks
- Delegation roughly doubled wall time because the orchestrator waits (claim 16).
- Community MCP delegate warns that tiny edits are dominated by orchestration overhead (claim 18).
- dsh headless with no key fails at once (claim 11). One HN user reports 8.4M tokens and a wrong answer on a DeepSeek Flash run (claim 26). Another reports dsh using 2.2x the tokens of a rival, from a rival's author (claim 27).
- Codex dropped the chat wire API, so DeepSeek must go through Responses (claim 08).
- Pi JSON mode: stdout is reserved for JSONL, and a reader that stops consuming can stall Pi (claim 07). Not a DeepSeek issue, but a wrapper trap.
- Claude Code's own DeepSeek setup switches the whole session (claim 09), so it does not keep an Anthropic planner.

## Licence and terms
- Anthropic's legal page: developers may not route requests through Free, Pro, Max or Ultra plan credentials on behalf of their users (claim 14). Our reading: a `claude -p` planner that calls a DeepSeek worker by shell command stays inside the normal login; using a Claude login inside Pi or OpenCode does not.
- Dsh's session logs may go to DeepSeek with the default contributor on (claim 12, secondary source). Sandbox reads are not confined (same claim).

## Surprises
- Several Claude Code skills already shell out to codex exec. OpenAI's own Codex plugin does this via a `codex:codex-rescue` subagent (claim 19, 20).
- Licence of the live OpenCode (sst) was not checked.

## Open
- dsh headless and `--json` flags need the repo's CLI docs; the repo raw paths I tried returned 404.
- Goose tool restriction: the managing-tools page returned 404.
- Per-call provider switch in Codex (`-m` and config overrides) is not documented on the page I read.
- No command was run; every "works" is from docs.

## Sources not opened
- https://deepseek-harness.github.io/deepseek-harness/ (empty title page)
- https://lukstei.com/dsh-plugins/ (dsh plugins, HN 85 points)
- https://composio.dev/content/deepseek-harness-vs-claude-code
- https://github.com/workweave/router (HN 216 points, routing inside Claude/Codex)
- https://skills.sh/ddnetters/homelab-agent-skills/invoking-codex-exec
- https://www.skills.sh/aradotso/codex-skills/codex-plugin-claude-code (agent trust hub entry)
- https://news.ycombinator.com/item?id=49285244 (dsh launch thread, read partly)
