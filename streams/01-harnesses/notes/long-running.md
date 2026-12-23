# Stream 01, long-running agents: state, diaries, handoffs, resume, plans (helper: long-running)

## What exists
- Vendor harness guidance: Anthropic's "Effective harnesses" (progress file + git history + one-feature-per-session JSON feature list) and "Harness design" (planner/generator/evaluator, context resets with structured handoff). OpenAI's harness-engineering post describes checked-in execution plans with progress and decision logs. None of these reports an ablation of the progress file itself.
- Research: handoff views (Handoff Debt, 2606.02875), crash recovery (2612.00477, 2604.28138), checkpointed setup (HerAgent, 2611.18443), a record-based resumption test (2611.39334), a fail-closed FSM controller (Goal-Autopilot, 2606.11688), and a playbook-delta method (ACE, 2510.04618).

## What works, and when
- Resuming from a structured handoff saves effort. Handoff Debt reports that context-bearing handoffs cut median agent events by 20-59% and prompt tokens by 42-63%, but "solved-rate effects are smaller and model-dependent" (claim 26).
- Recovery needs the work state, not only the chat. In 2612.00477, conversation-only recovery passes 78% of TauBench and 95% of AppWorld runs and costs 22-25% more tokens (claim 16). Crab reports recovery correctness of 8% chat-only versus 100% with sandbox checkpoints (claim 18). Both are about recorded tool results or sandbox state.
- Per-item status beats free-text progress. A GUI study with structured per-object status cut empty updates by 13.8 and 14.6 points with comparable success (claim 25), but it was trained, so this is not a format-only test.
- Checkpoint granularity matters. HerAgent's ablation drops final success from 90.7% to 25.9% when live repairs are not written back (claim 12).

## What does not, or is unproven
- Static instruction files. Context files did not generally raise success and added over 20% cost (claim 20).
- Plans. A supplied plan changed success by -19.4 to +8.3 points, with intervals including zero (claim 23). Agents struggled with backup plans after a tool failure (claim 24).
- JSON over Markdown. Anthropic's JSON choice is anecdotal (claims 02, 03). I found no controlled JSON-versus-Markdown head-to-head.
- Diaries as such: no measured effect of a progress diary on multi-day success was found.

## Surprises
- The record-only arm (no summary) matched a summary arm on recall (0.94 vs 0.92 and 0.94) (claim 11). The summary helped resumption (38/38 vs 32/38, p=0.03) (claim 09).
- Anthropic's own DAW run cost $124.70 over about 4 hours, n=1 (claim 21).

## Open
- No paper measured a multi-day diary against no diary, or diff-style patches against full rewrites on the same task.
- Contingency plans prepared in advance have no clean measured benefit in these sources.
- Conflicts: 2611.39334 and HerAgent authors built their own tools. Goal-Autopilot is single-author with self-written gates.

## Sources not opened
- OpenAI "Run long horizon tasks with Codex" (developers.openai.com/blog/run-long-horizon-tasks-with-codex)
- Ageval, 2612.28044 (durable long-running evaluation)
- AgentRewind, 2608.14380 (recoverable execution)
- Session State Recovery full results, 2612.00477 tables
- ACE ablation tables, 2510.04618
- Dynamic Planning with a LLM, 2308.06391 (fallback result)
