# Stream 05, helper code-action: letting models act by writing code

## What exists
- Founding paper: CodeAct (arXiv 2402.01030). Its metrics are success rate and turns, not tokens. Tested on its own 82-task M3ToolEval, zero-shot, 17 models.
- Vendor posts: Anthropic "Code execution with MCP" (150,000 to 2,000 tokens, one workflow, 98.7%); Anthropic "Advanced tool use" (Programmatic Tool Calling, 43,588 to 27,297 tokens, 37%, complex research tasks); Cloudflare "Code Mode" (1.17M to about 1,000 tokens of tool definitions, 99.9%, tiktoken).
- 2026 independent or semi-independent tests: "The Bitter Lesson of Tool Calling" (2608.06370, 14 models, BFCL v4); "Six Pitfalls in Measuring the Cost of Coding Agents" (2612.15434, pre-registered, 6 models); "When Does Restricting a Coding Agent to execute_code Help?" (2607.10569); techne-bench (GitHub README, one model); code-mode-bench (GitHub README, two local models); Pydantic's 5,276-run benchmark (vendor).

## What works
- Long, chained, data-heavy tasks with large intermediate results. Pydantic: long tasks cost -58%, wall time -51%, success +16.0 points overall; at 200 items success without code mode fell to 62-79%, with code mode 92-100%.
- Context-limited small models: code-mode-bench found all 35 context-overflow failures in classic mode and none in code mode.
- Large results: techne-bench native 5% vs code mode 85-100%.
- Frontier models with batched calls: Bitter Lesson found GPT-5.6 family +4.2 to +10.6 points over JSON.

## What does not, and when
- Small, single-step or few-tool jobs: Pydantic at 5 items code mode cost +21% to +38% on three of five tasks. techne-bench: same accuracy on small tasks, one extra turn.
- Dependent chains: techne-bench native 100% vs code mode TypeScript 85-88%.
- Weaker or older models: CodeAct's open 7B-70B models mostly scored below 15% on M3ToolEval; Bitter Lesson found GPT-4o, GPT-4.1 and GPT-5.4-mini fell 19.7 to 26.9 points, from literal backslash-n in generated code. Anthropic docs say Claude Haiku 4.5 does not support Programmatic Tool Calling.
- Cost, not success: in the six-pitfalls study, code mode was cheaper on suite 2 for two models (-21.8%, -16.6%), not on suite 1, and the pre-registered replication failed for all four providers. On one model code mode was +54% per task and +101% per solved task (46 vs 60 of 62 solved).

## Surprises
- CodeAct never measures tokens. The 2024 "savings" are turns.
- Token savings are input-side. The Bitter Lesson paper says code mode uses 1.5x input tokens on chaining tasks.
- On the first reading, Haiku 4.5 was the costliest case for code mode (+53.8% raw, suite 1), larger than Sonnet 5.5 (+9.5%). Cache accounting changes the sign for some providers, so the raw figure should not be read alone.

## Who gains
- Anthropic and Cloudflare sell the API or the Workers sandbox that runs code; their headline numbers are their own.
- Pydantic sells Pydantic AI and the Monty sandbox; the benchmark code is not public.
- techne-bench is a single-author project at version 0.1.0 with one model.
- The independent papers (2608.06370, 2612.15434, 2607.10569) are the most useful for limits, but each has small n or a single benchmark.

## Still open
- No 2026 test isolates weak open models (under 10B) with a fair JSON baseline and token counts together.
- Security cost of sandboxed execution (prompt injection through code, sandbox escapes) was not studied here.
- The TowardsDataScience "16-tool crossover" article returned HTTP 403 twice; its numbers are unverified.

## Sources not opened, or only partly
- CodeDelegator, arXiv 2601.14914 (context pollution via role split; no numbers read): https://arxiv.org/abs/2601.14914
- Scaffolding Matters More Than the Interface, arXiv 2608.08654 (MCP vs CLI cost): https://arxiv.org/abs/2608.08654
- Cloudflare "Code Mode: the better way to use MCP" (2025 original): https://blog.cloudflare.com/code-mode/
- Pydantic code-mode benchmark (opened, vendor): https://pydantic.dev/articles/why-code-mode-is-the-future
