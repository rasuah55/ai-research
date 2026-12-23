# Survey anatomy: harness parts and measured ablations (helper: anatomy, 29 claims)

## What exists
- 2609.00006 (eleven coding-agent harnesses, source-code study) gives seven subsystems: agent loop, LLM integration, tools and actions, memory and context, safety and permissions, orchestration, extensibility. It adds an interface layer and a session substrate. Every system in its corpus takes a position on all seven (claims 01, 02).
- 2606.20683 (survey) gives six runtime responsibilities: observation, context, control, action, state, verification (claim 29).
- 2612.33451 v2 (harness transferability) reviews 35 studies; 15 of 22 comparisons left the transferred harness unchanged (claims 10 to 13).

## What works, what doesn't
- Model held fixed, harness changed, success moves: AHE on Terminal-Bench 2 (2604.25850, Table 3) goes from 69.7% seed to 77.0% full. Memory-only 75.3, tool-only 73.0, middleware-only 71.9, system-prompt-only 67.4 (claim 04). Summing the favourable parts gives 11.1 pp, but the full package gains 7.3 pp (claim 11).
- The survey 2609.00006 cites AHE's ablation as SWE-bench Verified with 71.9%. That is wrong: the numbers are Terminal-Bench 2, and 71.9% is the Codex harness there (claims 03, 05).
- Model fixed, cost moves: HarnessTax (2612.05657) finds little success change across harnesses but a large cost change; Claude Code costs 2.1x Pi on Terminal-Bench 4.0 (claim 19). Enabling subagents in Codex costs 3.0x on TB2 with no significant success gain (claim 21).
- Same model, different harness, success differs: Terminal-Bench 2.0 leaderboard, median within-model range 13.6% over 20 models (claim 08). WebArena GPT-4o span 41.5 pts (claim 09).
- Mini-SWE-agent versus vendor harnesses: SWE-Serve (2609.26777) has 75.5% for both models under mini-SWE-agent, against 73.6% (Codex) and 69.8% (Claude Code) (claim 17).

## Surprises
- Cheap models gain most from persistent harnesses. AutoLab (2606.05080) finds deepseek-v4-flash gains +0.13 under mini-swe-agent and reaches 0.54 at about $0.07 per trial (claims 14 to 16).
- The HarnessTax success gap that does appear (Pi on TB-Science, 10.0 pts) is only partly explained by harness limits: at most 4.3 pts (claim 22).

## Still open
- All SWE-bench and WebArena rows pool different papers, so none is a controlled same-model comparison (claims 06, 07, 09).
- AHE's human-harness baselines do not state their base model (claim 05).
- Vendor claims are self-reported with no control arm: OpenAI reports about 1M lines and 3.5 PRs per engineer per day (claim 24); Anthropic reports a solo run at $9 versus $200 for the full harness (claim 26).

## Not opened
- Grootendorst's visual guide (newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses), read only through summaries.
- DeepSWE (Huang et al., 2026), cited by SWE-Serve for the same no-harness-advantage finding.
- NLAH and Meta-Harness, both cited by 2606.20683 as harness-optimisation papers.
- 2610.29812 (biomedical harness ablation) and 2611.15268, found in search but not opened.
