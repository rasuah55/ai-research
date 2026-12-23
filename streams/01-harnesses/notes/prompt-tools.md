# prompt-tools (stream 01): system prompt and tool set ablations

Saved 35 claims in `streams/01-harnesses/claims/prompt-tools.jsonl`. Most are ablations of tools or descriptions; very few are clean ablations of the system prompt.

## What exists
- **HarnessTax (2612.05657)** is the only source that ablates tool sets, tool descriptions and subagents at the same model. All of its controlled studies are in Codex or Claude Code compaction. Its system prompt is never ablated: it is only attributed (tool definitions plus instructions = 94% of Claude Code's extra cost over Pi, Fable 5, SWE-bench Lite).
- **SWE-agent (2405.15793)** has the most concrete interface ablation (GPT-4 Turbo, 2024, SWE-bench Lite, Table 3), but its runs are single runs.
- **SHarP (2610.04178)** prunes whole harness modules (tools plus their instructions).
- **Beyond Prompts (2609.05736)** compares prompt-only and prompt-plus-middleware optimisation.
- **Code mode (2611.19123)**, **tool-exposure scaling (2607.15593)**, **tool-description rewriting (2602.20426, 2606.30775, 2602.14878)**, **bash-only interfaces (2609.11999, 2607.10569)** and **system-prompt wording (2605.07769)** cover the rest.

## What works
- Fewer, direct tools cut cost without a detectable success loss in most cases: HarnessTax Native4/Pi4 cost less in 10 of 12 comparisons (Native4 on TB2 with Sol: -21% cost, success -7.6 points, CI -15.2 to -1.0). Bash-only interfaces beat typed catalogues on enterprise tasks (21.8–24.5 points on TheAgentCompany, 19–72% fewer tokens).
- Code mode cut tokens 70–90% on three open-weight agents (2611.19123).
- Deferred tool loading cut the first request (Anthropic: about 77K to 8.7K tokens, vendor test).
- Pruning unused skill and tool descriptions cut the first call from 19,706 to 12,953 tokens (SHarP, one task).

## What doesn't, or when
- Concise tool descriptions (only 492 tokens) did not change cost (HarnessTax).
- Subagents raised cost 3–24x with no detectable success gain (HarnessTax).
- Bash-only is not always cheapest: on SWE-bench with Codex it was the costliest arm (2607.10569).
- Pruning everything collapses performance (GAIA 35% to 14.44%), and pruning a completion tool made PaperQA2 loop (SHarP).
- Iterative search tools made SWE-agent worse than no search (12.0% vs 15.7%).
- Rewriting descriptions for all components raised steps by 67% and regressed 1 in 6 cases (2602.14878).

## Surprises
- Tool count mattered less than how the tool was called. HarnessTax credits savings to the tool set and direct calls together, not to tool count alone.
- A system prompt edit moved abstention from 60.5% to 36.5% or 88.5% (2605.07769), but that is behaviour, not cost.
- A search snippet attributed a 92.4%-to-78.2% decline to the MCP gateway paper; the paper itself gives 100% to 94.4% on ToolBench. Use the paper's figures.
- The Vercel post says "single tool" in text but its code lists two tools, and it tested 5 queries.

## Still open
- No source ablates the system prompt's length against cost and success at a fixed model.
- No independent measurement of Claude Code's tool search on cost and success together.
- The mini-swe-agent bash-only leaderboard numbers could not be read (the page returned 404; the GPT-5 blog's resolve rates are only in a chart).

## Not opened (promising)
- ToolTalk, documentation ablation: https://arxiv.org/pdf/2311.10775
- Prompt caching evaluation: https://arxiv.org/html/2601.06007
- Anthropic "Seeing like an agent": https://www.claude.com/blog/seeing-like-an-agent
- Liu & Han 2026 (cost decomposition, cited in HarnessTax)
- Sengupta & Wang 2026 (harness bloat, cited in SHarP)
- "How Many Tools Should an LLM Agent See?" full text: https://arxiv.org/html/2605.24660 (partly read)
