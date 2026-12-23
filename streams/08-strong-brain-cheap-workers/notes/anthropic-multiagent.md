# Stream 08 notes: Anthropic multi-agent evidence (helper anthropic-multiagent)

Claim IDs are 08-anthropic-multiagent-NN. Claims 10 and 11 are superseded placeholders (replaced by 15 and 16).

## What exists
- Anthropic, "How we built our multi-agent research system" (anthropic.com/research/multi-agent-research-system). Opus 4 lead, Sonnet 4 subagents. Vendor post; no task list.
- Anthropic, "Building multi-agent systems: When and how to use them" (claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them, Jan 23 2026).
- Anthropic, "Building a C compiler with parallel Claudes" (anthropic.com/research/building-c-compiler, Feb 2026).
- Anthropic, "Effective harnesses for long-running agents" (anthropic.com/research/effective-harnesses-for-long-running-agents).
- Cognition, "Don't Build Multi-Agents" (cognition.com/blog/dont-build-multi-agents, 2025-06-12) and "Multi-Agents: What's Actually Working" (cognition.com/blog/multi-agents-working, 2026).
- Controlled studies: arXiv 2604.02460 (equal thinking tokens); arXiv 2612.28759 (single vs multi-agent, Dec 2026, preprint); arXiv 2512.08296 (260 configurations).

## What works, and the numbers
- Gain: 90.2% over single-agent Opus 4 on Anthropic's internal breadth-first eval (claim 01). No equal-cost control; no run or task count given. This was NOT an equal-cost comparison.
- Tokens: "token usage by itself explains 80% of the variance" on BrowseComp (claim 02). A post-hoc fit across runs, not a fixed-budget experiment.
- Cost: about 4x chat for agents, about 15x chat for multi-agent (claim 03). The 2026 article gives 3-10x versus single-agent (claim 20). Different baselines; do not merge.
- Latency: parallel subagents "cut research time by up to 90% for complex queries" (claim 32). Wall-clock, not cost.

## What does not work, and when
- Anthropic: poor fit where agents must share context or depend on each other; most coding tasks have fewer parallel parts (claim 08).
- Anthropic 2026: outside three situations, "coordination costs typically exceed the benefits" (claim 21).
- C compiler: 16 agents "didn't help because each was stuck solving the same task" on the Linux kernel (claim 13). About $20,000 over about 2,000 sessions (claim 12).
- Equal budget: single-agent matches or beats MAS on multi-hop reasoning at equal thinking tokens (claim 26). In 2612.28759, single-agent matches or beats every MAS on newer models; MAS wins only on older or weaker ones (claim 25).
- Strong lead, cheap workers (this stream's core): in 2612.28759 a Sonnet 5 coordinator with Haiku 4.5 workers cost 0.39x to 0.56x of Sonnet 5 alone and "scores much lower" (claim 29). The authors call it "a small test in one setting". This is the closest evidence to the design, and it points against it.
- Scaling study 2512.08296: from +80.8% (decomposable financial reasoning) to -70.0% (sequential planning) (claim 30).

## Task brief and handover
- Brief needs an objective, output format, tool and source guidance, and task boundaries (claim 05). Anthropic's one-line brief led to duplicated work (claim 34).
- Cognition: "Share context, and share full agent traces" (claim 17); "Actions carry implicit decisions" (claim 18). Copying the original task is not enough (claim 16).
- Handover by files: subagents store output outside and pass lightweight references (claim 06). Progress file plus git history carries state across sessions (claim 15). Checkpoints, not restarts (claim 36).
- Effort rules: 1 agent for 3-10 calls; 2-4 subagents for comparisons; more than 10 for complex research (claim 33).

## Surprises
- The 90.2% is the only gain figure in the Anthropic posts. No post reports cost at equal budget.
- Cognition's follow-up says multi-agent works when writes stay single-threaded and extra agents add judgement (claim 23).

## Still open
- Harness post: no success numbers found in the text read.
- Cognition follow-up: read through its key sections only.
- Not opened: OpenRouter subagents test and the advisor post (both in the stream brief as summaries only).

## Promising sources not opened
- arXiv 2611.32606 (equal-budget ladder).
- arXiv 2602.03794 (agent scaling via diversity).
- claude.com/blog/multi-agent-coordination-patterns (Apr 2026).
