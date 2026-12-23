# Lead notes, stream 01

## Wave 1 (started 23 Dec 2026)
20 questions, two of them run twice (Haiku `-h`, Sonnet `-s`): `small-models` and `big-swings`.
Others: vendor-map, open-map, packs, fleets, sdks-personal, research-harnesses, noncoding-transfer, prompt-tools, verify-retry, subagents-planning, memory-files, long-running, cc-config, missed-evidence, code-gates, thrown-away, negatives, base-deepseek, noise-stats, survey-anatomy.

Leads found by the lead, given to scouts: 2609.40303, 2610.04178, 2609.05736, 2612.33451, 2612.27703, 2612.31933, 2612.04222, 2607.06764, 2611.41619, 2610.00651, 2602.07150, 2612.29384, 2612.09954, 2612.09551.

## Decisions
- HarnessTax goes to a reader, together with the strongest "big swing" papers, once scouts have found those.

## Tools, hooks and rules: what did not work as described
- The private kit file tool saves files into a deep folder, not a fixed path: find it with `find`.
- Protocol says a wave is 12 to 20 scouts; this trial has 24: 20 questions plus two asked twice, which needs four helpers.

## HarnessTax, read by the lead (claims lead-01 to lead-10)
- Model choice moves success about nine times more than harness choice. Component changes in Codex: average effect on success within 5 points, cost from -63% to 24 times.
- The gap only opens on long tasks, and the reasons found are system faults, not cleverness: missing timeout, request-size crash, background server killed, refusals retried or not, wait limits. Our reading: a harness raises success by removing ways to fail, and once those are gone it is only a cost.
- It cannot see gaps under 8 to 14 points for one model. "No difference" means "no large difference".
- Warning for F1: same-model subagents cost 3 to 24 times more and gained nothing. Cheap-model subagents are untested there.
- Working explanation of the 0 vs 20 point conflict, to be tested against the scouts' findings: (a) mature general harness vs crippled or missing one, (b) tuned on the test tasks, (c) weak models, (d) task kind not trained for, (e) noise and best-of-many.
