# Open harnesses that run any model (stream 01, helper harnesses-h1)

Scope: which open-source coding harnesses are alive in late December 2026, and what is known about DeepSeek support and per-agent model choice. Claims are saved in `streams/01-harnesses/claims` under helper harnesses-h1 (IDs 01-harnesses-h1-01 to -18).

## What exists and is alive (release dates from registries, Dec 2026)
- **Pi** (earendil-works/pi, npm @earendil-works/pi-coding-agent): MIT, 1.11.0 released 2026-12-21 (claim 03). Four tools per HarnessTax (claim 05). DeepSeek is an API-key provider (claim 01). No built-in sub-agents or plan mode (claim 02).
- **OpenCode** (sst/opencode, now also anomalyco/opencode): npm opencode-ai latest 1.19.6, registry time 2026-11-17 (not saved as a claim). Ten tools per the Systima blog (claim 15). Per-agent model config: a subagent uses its configured model or inherits the parent session's model (opencode.ai/docs/agents, quote verified, but saved under helper base-deepseek as 01-base-deepseek-33).
- **mini-swe-agent**: PyPI 3.1.0 released 2026-12-18, MIT. About 100 lines for the agent class (claims 06, 07, 17). Bash-only scaffold.
- **Cline**: Apache-2.0; CLI npm 3.0.77 released 2026-12-16. Plan and Act modes are toggled (claim 12). Not checked whether the two modes can use different models.
- **Kilo Code**: MIT; npm @kilocode/cli latest 7.11.2 (see caveat below). Its README advertises DeepSeek V4.1 Flash through a gateway (not saved).
- **OpenHands**: PyPI openhands-ai 1.11.0 on 2026-07-09; CLI package 1.16.0 on 2026-05-08.
- **Aider**: last PyPI release 0.86.2 on 2026-02-12, about ten months old. README names DeepSeek R1 and Chat V3 (claim 04), but the wording is from the 2025 era.
- **Goose** (aaif-goose/goose): Apache-2.0 badge; README says it connects to over 85 providers, DeepSeek not named (claim 13). No registry record checked.
- **Crush** (charmbracelet/crush): FSL-1.1-MIT, a source-available licence, not OSI (claim 14). npm @charmland/crush 1.1.0 on 2026-12-17.
- **Harbor** (harbor-framework): an evaluation framework from the Terminal-Bench team, PyPI 0.31.0 on 2026-12-21. It runs Claude Code, OpenHands and Codex CLI as agents (claim 18). Terminus 2 not confirmed in its README.

## Measured
- HarnessTax (2612.05657): Pi is on the cost-success frontier on every benchmark tested (claim 05). Our reading: this is the strongest outside evidence, but Pi was run in a set of authors' choice.
- Systima blog (July 2026): about 7,000 tokens before the prompt for OpenCode against about 33,000 for Claude Code, on a one-line task, small sample (claim 15).
- Leaderboard audit (2612.00693): public records cannot show whether a harness advantage is model-specific for any top-20 single-model entry (claim 16).

## Caveats
- The PyPI package named "pi-coding-agent" is a different project (Ashutosh0428). Do not confuse it with Pi above.
- Claim 11 saved the version 7.11.2 from npm, but the README does not show it. The limits field says so. Treat the version as npm-only.
- Nothing above was tested with DeepSeek inside any harness. DeepSeek support is documentation-level only.

## Still open
- Roo Code: npm roo-cline last published 2025-12-11, so the status is unclear. Not confirmed.
- Per-agent models in Cline (Plan vs Act), Roo/Kilo (per-mode profiles), and Goose (lead/worker, if any) were not checked against docs.
- Terminus 2 has not been found in a source; Harbor's README does not name it.
- Hermes (Nous Research) and OpenClaw are named in 2609.00006 but were not opened.
- Source-code study 2609.00006 (Section 2 and tables) was only read at the abstract and introduction level.

## Promising sources not opened
- https://opencode.ai/docs/agents/ (opened via WebFetch and grep; quoted)
- https://docs.earendil.com/pi/latest/providers (grep-checked)
- https://arxiv.org/html/2609.00006 (only intro and abstract read)
- https://arxiv.org/html/2612.00693 (abstract read)
