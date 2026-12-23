# Stream 08: negative results for "expensive model directs cheap workers"

Helper: negatives. Claims saved as 08-negatives-01 to 08-negatives-16 (see tools/claim.py output).

## What exists
- Cost-matched or cost-measured tests are few. The strongest is a single-author preprint (Imoto, zenodo 20998558): Opus 4.7 orchestrating a local Qwen 3.5-9B or cloud Haiku, versus Opus solo and Haiku solo, on three Python code-repair tasks with 40 trials. Opus plus free executor cost more than Opus solo on every task (cost per success $3.03 vs $1.74 on T1). The author names the mechanism: the orchestrator's cached re-reads of executor summaries inflate its input 1.4 to 5.3x.
- Blog measurements: a DEV post (Opus lead, Haiku workers) found 2x cost and 9x time for about +8% blind-scored quality. Akita on Rails (Apr 2026) found no planner-plus-cheap-executor mix cheaper than solo Opus at equal quality, and manual orchestration about 3x solo cost.
- Vendor statements: Anthropic's research-system post says multi-agent uses about 15x the tokens of chat and says most coding tasks are a poor fit. Cognition's "Don't Build Multi-Agents" gives a qualitative conflict example with no numbers.

## What works, and when
- Some mixed teams do win on cost. Cursor's July 2026 SQLite rebuild: Opus planner plus Composer workers at $1,339 vs GPT-5.5 solo at $10,565. Cursor also says the planner used "roughly two-thirds of the cost", so the cheap fleet was not the main cost.
- AgentCARD (arXiv 2606.20629) finds heterogeneous teams on the cost-accuracy frontier, matching the strongest homogeneous team at 1.4x to 12x lower cost, but the best role to upgrade depends on the domain.
- The strong-manager, weak-worker pair in arXiv 2603.26458 scored 62% vs 60% for a strong single agent on SWE-bench Lite (n=200). The same paper finds a weak manager over a weak worker loses to the weak agent alone (42% vs 44%).

## What does not
- Same-budget comparisons often favour one agent: arXiv 2604.02460 (SAS matches or beats MAS on multi-hop reasoning under equal thinking tokens; Qwen3, DeepSeek-R1-Distill, Gemini 2.5).
- Debate and blackboard protocols at equal compute lost to pass@n on GPQA-Diamond (arXiv 2611.32606).
- The CAD study (arXiv 2611.10063) finds a planner-coder-checker pipeline matches precision only at lower coverage, with no success gain.

## Surprises
- Cost came from the orchestrator's re-reads and context, not from the cheap workers.
- ClawArena-Team (arXiv 2606.31174) finds the cheapest open models on the Pareto frontier for managing subagents; lead price did not buy management quality.
- The "false success" problem appeared only as practitioner anecdotes. I found no measured study of a lead accepting a worker's false report.

## Still open
- No HN thread with measured costs turned up. Searches for "opusplan", "Opus orchestrator" and "DeepSeek with Opus planning" returned nothing usable.
- No source measured rework from cheap workers in dollars.
- Most negative sources are single-author. Our reading: the negative evidence is strongest for same-family or coding-loop setups and weakest for narrow, parallel, read-only tasks.

## Unopened leads
- Martin Fowler, "The Orchestrator's Tax" (https://martinfowler.com/articles/orchestrator-tax.html): fetched, but no numbers.
- Cognition, "Don't Build Multi-Agents" (https://cognition.com/blog/dont-build-multi-agents): fetched, qualitative only.
- DEV, "Your AI subagents are lying to you" (https://dev.to/__declspec/your-ai-subagents-are-lying-to-you-4-silent-failure-modes-oc4): anecdotes, no rates.
- OpenAI forum posts on 158M-token runs and routing (community.openai.com topics 1398068 and 1398071): HTTP 403 here.
- Cursor agent-swarm post (https://cursor.com/blog/agent-swarm-model-economics): fetched; positive for the design.
