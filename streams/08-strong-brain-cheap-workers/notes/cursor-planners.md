# Stream 08 notes: Cursor planners, workers and judges (helper cursor-planners)

## What exists
Cursor has five relevant posts (dates from page headers): "Scaling long-running autonomous coding" (14 Jan 2026, cursor.com/blog/scaling-agents); "Towards self-driving codebases" (5 Feb 2026, cursor.com/blog/self-driving-codebases); "Speeding up GPU kernels by 38% with a multi-agent system" (14 Apr 2026, cursor.com/blog/multi-agent-kernels, with NVIDIA); "Expanding our long-running agents research preview" (cursor.com/blog/long-running-agents, product-facing); and "Agent swarms and the new model economics" (20 Jul 2026, cursor.com/blog/agent-swarm-model-economics). The only post with cost and per-model numbers is the July one. The first two describe the browser run (FastRender).

## What worked, and when
- Flat self-coordination through a shared lock file failed. "20 agents would slow to the throughput of 1-3 with most time spent waiting on locks" (self-driving post). Optimistic concurrency reduced overhead but did not remove confusion.
- Separating planners from workers, with a judge at the end of each cycle, "solved most of our coordination problems" (scaling-agents post). Later, a single continuous executor doing every role broke down: sleeping, refusing to plan, claiming premature completion.
- The final design (self-driving post) is a root planner, recursive subplanners, and workers that return one handoff. The integrator was removed because "There were hundreds of workers and one gate". The judge was removed too, which contradicts the January post. Our reading: the design moved over time, and the later one is the one to cite.
- In the July SQL swarm, the new harness beat the old in every model mix: old runs reached 11% to 77% of the suite by four hours, new runs 73% to 85%. Old run: over 70,000 merge conflicts; new run: under 1,000.

## Models and cost
- January: GPT-5.2 "is a better planner than GPT-5.1-Codex", and Opus 4.5 "tends to stop earlier". No worker model is named.
- July, one task (rebuild SQLite from its manual, graded by sqllogictest): four mixes. Cost ranged "from $1,339 for the Opus 4.8 hybrid to $10,565 for GPT-5.5 alone". Workers were at least 69% of tokens. In the Opus-planner run, the planner was about two-thirds of the cost. The GPT-5.5 worker fleet cost $9,373; the Opus-planner/Composer-worker fleet cost $411.
- Cursor does not report the number of workers per run for the SQL swarm. The browser run reports "hundreds" of workers, with "~1,000 commits per hour" at peak.

## Surprises
- The Cursor CEO said three million lines; Cursor's blog says over one million.
- Anthropic's C-compiler run (16 agents, about 2,000 sessions, $20,000) used no planner. The post says "Having 16 agents running didn't help because each was stuck solving the same task." Gas City cost is anecdotal: "A six-step job can cost six times the cost of one Claude session."

## Other side
- Critics said the browser "barely compiles" and that GitHub Actions on main failed. A Codemanship critic cited an 88% job failure rate. A Servo maintainer called the code "a tangle of spaghetti". Cursor's engineer disputes the dependency claim. No independent build was run here.
- In the kernel trial, the median SOL score was 0.56 with 27 GPUs; the authors call this a compute limit.

## Open
- Model names for planner and worker in the browser run, and any per-run cost there.
- The Gas Town numbers ($100 per hour, "thousands a month") are secondhand. Not verified.
- OpenAI Agents API multi-agent doc (search snippet only, subagents capped at 3).

## Sources not opened
- cursor.com/blog/long-running-agents (opened only in part); the Register articles (opened via tollbit.theregister.com redirect); the-decoder.com summary of the SQL swarm; github.com/cursor/minisqlite (not opened).
- Gas Town README is on raw.githubusercontent.com/gastownhall/gastown.
