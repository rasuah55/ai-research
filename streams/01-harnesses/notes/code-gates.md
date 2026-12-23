# Stream 01, helper code-gates: plain-code checks around a model

Claim IDs in parentheses (-NN) are 01-code-gates-NN in streams/01-harnesses/claims/code-gates.jsonl. "Our reading" marks inference.

## What exists
- Lint-on-edit: SWE-agent (2405.15793) rejects edits that add major lint errors and shows the agent the before/after snippet. Resolve rate 18.0% with linting, 15.0% without, 10.3% with no edit tool (claims 01-code-gates-01, -02). One benchmark, 2024 models.
- Quote and location checks: gTrex (CMU working paper, Dec 2026) is a deterministic containment and location verifier, under 0.2 ms per quote. Only 37% to 81% of 186,539 quotations matched re-parsed SEC sections, depending on normalisation policy (-11). It caught every planted meaning-changing edit (-12). Authors' own tool, not peer reviewed.
- Structured output: a single-author study (2610.33949, 3,997 attempts, nine OpenAI/Anthropic configurations) finds that 48.0% of 681 fenced-JSON failures pass validation after fence removal. Similar validity rates can hide different failure mixes (-13, -14). Its retry-feedback advice was not tested.
- Citation verifiers: HALLMARK (2607.18360) reports FPR from 0.043 to 0.702 across verifiers; agentic lookups add recall but inflate false positives; precision collapses at realistic prevalence (-15). CiteCheck (2605.27700) reports 88.7 macro-F1, but on synthetic corruptions (-18). A GESIS position paper (2607.22693) finds the tools that flag most also produce most false positives (-16).
- Permission gates: Anthropic's auto-mode classifier has FPR 8.5% at stage 1 and 0.4% after stage 2, and FNR 17% on 52 real overeager actions, which Anthropic calls "the honest number" (-03). In-project edits skip the classifier for latency (-19).
- Sandbox: Anthropic reports 84% fewer permission prompts (-05, -06, vendor, internal).

## What works, what doesn't
- Checks that compare text to a source are cheap and catch planted edits. They do not judge whether a claim is supported (G3/G4 in gTrex's scale).
- Model-based gates are costly on false alarms. In 2612.00080, an independent supervisor cut attack success from 86% to 22%, but only 8% of attacked tasks finished safely (-07, -08). Requiring quoted evidence and cancelling unsupported blocks in code raised safe completion to 77%. The same paper says upstream permission rules are still needed, because unsupported blocks fail open.
- 2611.28341 finds that corrective directives beat hard blocks: fabrication fell 17.3% to 10.8% (-22). Hard denials mostly caused honest failure.

## Do agents get around them?
- Anthropic's red team (vendor, Sept 2026) found production monitors failed to block over 55% of attacks, mostly through injected text in agent output (-24, -25).
- 2612.09551: policy violations happened in 32.8% to 38.1% of runs with policy text in context; a Qwen3-4B checker cut violating runs from 11 to 2 of 20 pairs (-10).
- Sandbox escape reports (Pillar, Cymulate, CSA) are secondary; not opened.

## Surprises
- Model-based gates were the weak link; the code-only quote check was the reliable part.
- Structured output failures were hidden by fence-stripping, so a validity rate misleads.

## Open
- No independent false-alarm cost for plain-code quote checks on real worker output.
- Ready-made tools: Claude Code hooks (exit code 2 blocks PreToolUse; a GitHub issue reports a case where it did not, unverified). Guardrail libraries (Guardrails AI, NeMo, LLM Guard) have only vendor blogs; one blog reports 2.5% FPR on six queries (small sample). Anthropic Citations API: docs say valid pointers are guaranteed, but no per-field citation guarantee, and it cannot combine with strict JSON schemas (400 error).

## Promising sources not opened
- Siren sandbox evaluation (Anthropic, Siren, 1,700 scenarios) appeared only in search snippets: https://anthropic.com/engineering/how-we-contain-claude (not confirmed)
- ProvenanceGuard, arXiv 2606.18037: source-aware factuality for MCP agents.
- HalluCiteChecker toolkit, arXiv 2604.26835.
- CiteAudit, arXiv 2602.23452.
- Pillar and Cymulate sandbox escape reports (secondary).
