# Fleets and loop orchestrators: what exists and what was measured (helper: fleets)

Claims are in streams/01-harnesses/claims/fleets.jsonl (30 rows, all quote-checked).

## What exists
- **Ralph (Geoffrey Huntley)**: a bash loop, `while :; do cat PROMPT.md | claude-code; done`. Fresh context each round, one task per loop, notes kept in the repo. Post dated Jul 2025; the author gives a $297 vs $50k MVP screenshot and no tokens (claim 05, 06).
- **Official Ralph Loop plugin (Anthropic)**: a Stop hook that feeds the same prompt back inside the current session. It is not fresh-context; it is a different design (claim 30). Cost is only third-party estimates ($50-100+ for 50 iterations), not measured.
- **Gas Town (Steve Yegge)**: MIT, Mayor/Polecat/Witness/Refinery roles, README claims 20-30 agents (claims 16, 23, 24). Cost is anecdotal: "thousands of dollars a month" (Appleton, claim 23). Yegge said Gas Town "effectively burned down" after model changes (claim 24).
- **Symphony (OpenAI, Apr 2026)**: Linear issue per agent workspace; "500% increase in landed PRs" on some teams, unnamed (claim 13). OpenAI says it will not maintain it as a product (claim 15). No cost figures; licence not seen in the post.
- **Vibe Kanban**: README now says "Vibe Kanban is sunsetting" (claim 25). Do not depend on it.
- **Claude Squad**: AGPL-3.0 per README, tmux + worktrees; no measured results (not claimed; checked README only).
- **Conductor**: free Mac app, Pro $50/mo per its pricing page (third-party summary); not a measured result.
- **Claude Code agent teams**: experimental, off by default; docs say "use significantly more tokens than a single session" (claims 17, 18).

## What was measured
- **Anthropic 16-agent C compiler**: nearly 2,000 sessions, just under $20,000, 100k lines, builds Linux 6.9 (claim 01). Vendor report. The same post says 16 agents "didn't help" on the single kernel-compile task (claim 02).
- **Cursor browser (hundreds of agents, ~1 week)**: 1M+ lines. Flat swarm failed: 20 agents ran at the throughput of 2-3 (claim 08). Planner/worker plus judge plus fresh start per cycle worked (claim 09). No dollar figure.
- **Parallel subagents paper (arXiv 2611.33893, Lyu, Yin, Zhang)**: the best controlled test here. Subagents add 1-5 points at 2.6-3.8x cost; at equal cost the single agent is higher or equal (claim 19). Table 3 gives ProgramBench 76.2% at $5.69 (single) vs 77.4% at $18.32 (multi). Fresh session chains start faster than resumed ones, but this was tested on three hard tasks (claim 21).

## Answer to the fresh-context question
Partly yes, partly no. Our reading:
- Fresh starts help early progress and fight "context rot" on long runs (claims 21, 09, 10). Cursor still calls periodic fresh starts necessary (claim 10), and Anthropic says it is unclear whether one agent or many does best (claim 28).
- At equal spend, no source shows a fresh-context loop beating one long session on a fixed budget. The best controlled study finds the single agent ties or wins at equal cost.
- Cheap-worker fleets were not tested with a strong planner in any source here. The closest is Cursor's planner/worker design, with no cost split.

## Not saved
A RepoMirror claim on 'almost fully functional port' failed the quote check and was dropped; claim 29 covers the same report.

## Still open
- Equal-spend test of plain Ralph (fresh) vs one long session, on the same task and model.
- Gas Town cost per task; the Yegge "Clown Show to v1.0" post and the dev.to "10 hours with Gas Town" review were not opened.
- Cursor's "Scaling long-running autonomous coding" follow-up post and the GitHub browser repo.

## Sources not opened, to read next
- https://steve-yegge.medium.com/gas-town-from-clown-show-to-v1-0-c239d9a407ec
- https://github.com/gastownhall/gastown/issues/3649 (possible credit-use issue)
- https://arxiv.org/abs/2603.24768 (RWL baseline; read only as HTML)
- https://www.conductor.build/pricing
