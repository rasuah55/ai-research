# Vendor coding harnesses, checked 2026-12-23 (stream 01, vendor-map)

## What exists (latest release, checked today)
- **Claude Code**: npm 2.1.357, 2026-12-23. Licence: not open source; README points to Anthropic Commercial Terms (claim 05).
- **Codex CLI**: npm 0.180.0, 2026-12-23; Apache-2.0 (claim 06, 24). Search trackers still showed 0.174.0, so they were stale.
- **Gemini CLI**: npm 0.74.1, 2026-12-17; Apache-2.0. Google says consumer access to Gemini CLI stops June 18, 2026, and points users to Antigravity CLI (claims 04, 11).
- **Antigravity CLI**: repo google-antigravity/antigravity-cli, curl installer. No licence line found, no release date found, no non-Gemini model statement (claim 19).
- **Copilot CLI**: npm 1.0.129, 2026-12-18; licence file not opened. Default model is Claude Sonnet 4.5; BYOK documented for OpenAI-compatible, Azure and Anthropic endpoints, plus local models (claims 09, 21, 22).
- **Cursor CLI** (`agent`): newest changelog entry found is July 6, 2026. Install is a curl script. No December release found. Not resolved.
- **Amp**: closed source (secondary source only). Free agent on your own keys, Sept 13, 2026; model selector Nov 12, 2026 (claim 18). Latest chronicle entry Dec 10, 2026.
- **Factory Droid**: npm 1.40.0, 2026-12-23; "All rights reserved" licence. BYOK with four provider types. Docs say only Anthropic and OpenAI official APIs are "fully tested and benchmarked" (claim 15).
- **Devin CLI**: changelog newest v3000.18.2, 2026-12-22; SWE-2 default model (claims 16, 23). Proprietary; not checked.
- **Kiro CLI**: changelog newest 3.13.0, 2026-12-18 (claim 03). Licence not stated.
- **Qwen Code**: npm 0.31.0, 2026-12-22; Apache-2.0 LICENSE file; forked from Gemini CLI; claims multi-protocol support (claims 07, 08).
- **Kimi**: the old kimi-cli is archived. Kimi Code CLI (MIT) npm 2.11.0, 2026-12-23 (claims 12, 13).
- **DeepSeek Harness (dsh)**: MIT, developer preview with breaking changes warned; npm latest tag 0.3.0-rc.4 (Dec 17), 0.4.0-alpha.1 on Dec 23 (claim 10). Launched Aug 13, 2026. Lists DeepSeek, Anthropic, OpenAI and custom endpoints (claim 14, press-reported).

## Other companies' models
- **Claude Code** through DeepSeek: DeepSeek's docs give `ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic` (claim 01). Anthropic's docs say it does not support non-Claude models through any gateway (claim 17). This is a real conflict. Our reading: the DeepSeek route is a provider endpoint, not a gateway, but nothing here tests it.
- **Codex** through DeepSeek: a `[model_providers.deepseek]` block with `wire_api = "responses"` (DeepSeek's Codex page, summary read). Needs Codex 0.164 or later.
- DeepSeek's sidebar lists Codex, OpenCode, OpenClaw, Hermes, Reasonix, WorkBuddy/CodeBuddy and Qoder. Cline and Gemini CLI are not listed (claim 02).

## Measured by others
- **HarnessTax** (2612.05657): Claude Code costs 2.1x Pi on Terminal-Bench 4.0 with no detectable success gap (claim 20, verified).
- **Composio** (vendor blog, Aug 2026): Kimi K3 in eight harnesses, 25 tasks, one run each. Kimi Code 84%, Claude Code 76%, Codex 68%. One task is 4 points (claim 26).
- **FrontierHarness** (blog, Nov 2026): Kimi K3 in nine harnesses, 30 tasks. Pass rate 50 to 67%, cost per pass 17.5x spread. Old Codex and Claude Code versions (claim 27).
- **ServiceNow**: 7 combinations within 2.7 points. Page returned 403, so this rests on a search snippet (claim 25).

## Surprises
- Google, Kimi, and Gemini CLI have been replaced or archived in 2026, so a map from early-2026 sources is out of date.
- Vendors' own numbers come with their own harness; nothing independent covers DeepSeek Harness, Qwen Code, or Kimi Code head-to-head beyond Composio.

## Open
- Cursor and Amp licence and current release.
- Copilot CLI licence text.
- Whether Claude Code with DeepSeek works in practice (tool use, web search).
- Claim 20 quote is verified, but its number field cites "1.3x turns", which is not in the quote. Use the abstract quote only.

## Sources not opened
- https://docs.devin.ai/release-notes/overview.md (read in part)
- https://www.servicenow.com/community/developer-blog/benchmarking-coding-agents-on-the-now-platform-codebase/ba-p/3617861 (403)
- https://arena.ai/blog/coding-agents-harness-tax/
- https://www.havoptic.com/tools/cursor/index.md
- https://developers.openai.com/codex/changelog
