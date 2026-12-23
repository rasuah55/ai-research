# Stream 01 - base for a Claude planner over DeepSeek Flash workers (helper: base-deepseek)

## What exists
- **Claude Code** can point at DeepSeek's Anthropic-compatible endpoint, but one base URL serves every slot. DeepSeek's setup page sets the main model, Opus, Sonnet, Haiku and `CLAUDE_CODE_SUBAGENT_MODEL` all to `deepseek-flash` (claim 01-base-deepseek-13). So no planner on Claude by this route.
- **OpenCode** names a provider per agent (`model` as `provider/model`), and a subagent falls back to the parent's model when none is set. Two providers in one run is supported by config; the docs do not say so in terms.
- **deepagents** (LangChain) lets each subagent set `model` to a `'provider:model'` string. This is the clearest documented per-worker provider mix, but it is a library, so it needs code.
- **Goose** has `GOOSE_SUBAGENT_PROVIDER` and `GOOSE_SUBAGENT_MODEL`. Its old `GOOSE_LEAD_*` lead/worker variables are absent from the current env-var page; the lead/worker tutorial would not open.
- **Pi** has no built-in subagents ("skips features like sub-agents"). An example extension runs each subagent as a separate `pi` process with a per-agent `model:` line, using Claude examples only.
- **Aider** architect mode is two calls per change (architect, then editor). Its docs say this "can take longer and increase costs".
- **OpenHands** has named LLM profiles; I could not confirm per-subagent pinning.

## What works, what does not
- Advisor tool: Anthropic's pattern (cheap executor consults expensive advisor) is the right shape, but its listed pairs are all Claude models. It does not reach DeepSeek workers.
- Aider's own result: o1-preview architect with DeepSeek editor scored 85%, but the author calls the top configs "quite slow, so probably not practical for interactive use" (2024 models).
- Caching: DeepSeek caching is automatic (`cache_control` is ignored on its Anthropic route), so cache breakpoints do nothing there. Hit rules need an exact prefix match, so a harness that rewrites history loses hits.

## Breakages
- DeepSeek thinking mode: the full assistant content array, including thinking blocks, must go back on tool turns, or the request returns 400. OpenCode issue 24122 (closed "not planned") and issue 36354 (closed) show this. DeepSeek's Oh My Pi page (search copy, not opened) says to set `requiresReasoningContentForToolCalls: true`.
- Named forced tool choice (`tool`) returns 400 in thinking mode.

## Subscriptions
Anthropic's legal page says OAuth sign-in is for Claude Free/Pro/Max/Ultra/Team/Enterprise and "native Anthropic applications", and developers must use API keys for products. The Register (20 Feb 2026) quotes the consumer terms: using subscription OAuth tokens "in any other product, tool, or service" is not permitted, including the Agent SDK. So the Opus planner must run on an API key in every base here.

## Prices
DeepSeek Flash on the pricing page: $0.15 input (cache miss) and $0.6 output off-peak; peak is double (peak 01:00-04:00 and 06:00-10:00 UTC, Mon-Fri). Cache hit $0.003 off-peak. Matches the known figures; the page shows no effective date.

## Still open
- Whether OpenCode actually runs an Opus primary with a DeepSeek subagent in one session (needs a test run).
- Goose lead/worker status, OpenHands per-subagent models, Pi's `models.md`.
- Licences for OpenCode, deepagents, OpenHands, Aider were not opened.

## Our reading
OpenCode is the least building on paper: a config file, with the planner on an API-key Anthropic provider and the worker subagent on DeepSeek. deepagents is the most explicit per-subagent API but needs code. Recommend OpenCode only after one end-to-end test that confirms the subagent really uses the other provider and that DeepSeek tool turns do not return 400.

## Promising sources not opened
- https://api-docs.deepseek.com/quick_start/agent_integrations/oh_my_pi (404 on fetch; search copy used)
- https://github.com/musistudio/claude-code-router (MIT; routes by request type)
- https://github.com/deepseek-ai/awesome-deepseek-agent
- https://docs.langchain.com/oss/python/deepagents/subagents (opened, partial)
