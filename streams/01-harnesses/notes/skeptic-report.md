# Skeptic on report.md (stream 01), 2026-12-23

Claims saved: 01-skeptic-report-01 to -11. Scripts rerun: overhead.py, swings.py, tasks_needed.py; printed figures match the report.

## 1. Harness swaps mostly change cost; big swings come from weak or tuned comparisons: weaker than stated
- Of 13 gaps of 10 points or more, 7 are weak-start, 3 mature, 3 tuned. So 6 of 13 are not "a poor starting point".
- Medians 7.5 (n=9) v 14.1 (n=8): exact permutation p about 0.08. Hand-sorted after the fact by one person.
- Mature HarnessTax rows are only the detectable gaps (biases them up); two weak/mature rows come from the hard-45 subset of 2610.04433, whose 447-task pool is within 2 points.
- "1.8 points ... 15.9" are standard deviations, not average differences.
- Omitted: on ShellBench the five best models had harness spread 9.6 v model spread 7.9 (-08; authors warn it is selection-based). 2609.40303's 15 to 38 medal points is on GLM 5.2 only; level on DeepSeek V4 Flash.
- Accept: "Finished harnesses usually differ less than models do, but gaps of 10 points or more between finished ones do occur. In our hand sort, weak starts had larger gaps (14 v 7.5), too few to be sure."

## 2. Cheap workers under a strong brain unproven: wrong as stated
- "We found no controlled test on research or writing" is false for research. Delegent (arXiv 2611.33098, -01 to -04): paired, lead alone v lead plus small local worker, 694 search questions; 663 right both ways, lead cost $0.091 to $0.037 (41%). Coding (DeepSWE) same solved at $2.11 to $0.70 (38% of cost with the worker priced at API rates).
- Limits: preprint, authors' own harness, near-ceiling scores, Sol judge, about 2x latency, search worker cost not priced, no writing. A delegation instruction explains about 3/5 of the saving. Opus lead saved less (69% v 34% for Sol).
- Coding now conflicts: 2611.33893 negative (mid-size Luna helper), Delegent positive (tiny workers).
- Still open: comparison with one cheap model alone on search; anything on writing.
- Analysis point 3 is circular: "even free workers save 5 to 15%" holds the brain's 85 to 95% share fixed, and delegation is meant to shrink it.
- headless-workers-16/-17 figures match.
- Accept: "Cheap workers under a strong brain are promising but not shown for our case. One preprint cut the brain's cost by more than half on search questions at equal accuracy; one coding study with a mid-size helper cost more. Nothing on writing."

## 3. Base (Claude Code calls pi with DeepSeek Flash): stands, with wording fixes
- Allowed: the legal page bans third-party tools using plan credentials; a shell call to Pi with its own key does not. Our reading.
- "Missing ... proof that DeepSeek's tool calls work through Pi": Pi's code (openai-completions.ts, requiresReasoningContentOnAssistantMessages for DeepSeek) and changelog (#3636, -05) handle it. Not run by us.
- The cited issue #24122 is OpenCode's (closed "not planned"), and the fallback is "use OpenCode". Say so.
- OpenCode licence is MIT (-10); remove "licence not checked".
- "cannot give its helpers a different provider": accept "does not support this natively". Delegent does it with unmodified Claude Code through a relay that routes by model name (API billing).

## 4a. Rule placement 38.1% v 1.7% (2612.09551): weaker than stated
- Numbers correct (n=118, n=180).
- "Matters more than how it is written" is wrong: wording was never varied.
- "Just before the task" is a live chat turn with the model acknowledging it, not a file or hook; AGENTS.md arm is an exploratory separate block; gpt-oss-120b on OpenClaw.
- Aborted turns (30/60 CI in that arm; worst case 17.8% v 43.2%, -06). Second model Qwen3-Coder: cleanup rule broken 23/29 even next to the task (-07).
- Accept: "On one open model, a rule said in chat just before the task was broken far less than one in an instruction file; on a second model this failed for one rule."

## 4b. Tools and planning by model size (2609.20804): weaker than stated
- Numbers correct. Planning effect appears only on the 30B model (other models +2 to +3 or less). "Weak models need it more" rests on one model. Mistral 128B bash-only fell 68.6 to 45.4, so the tool effect is not just size.

## 5. "No controlled test": one wrong
- Missed-evidence check, "No tested check asks whether something relevant was left unread": wrong. Technology-assisted review has certified sample-based stopping rules for recall (arXiv 2108.12746, -09). Accept: "none tested for agents answering questions; document review has sampling rules".
- JSON/patched diaries, contingency plans, mixing frameworks: no counterexample found: stand as absence of evidence.

## 6a. Handoff notes 42 to 63% (2606.02875): stands
- Add: baseline is handing over the repository alone; success rose 1 to 11 points; the raw trace did as well or better.

## 6b. Skill libraries 9 of 54 (2612.26833): stands for single libraries; does not test mixing
- All nine gains were on SWE-bench Verified; no significant loss. It cannot support dropping "mixing frameworks"; that rests on absence of evidence.

## 7. Own sums: $0.26 stands; 5 to 15% does not follow (see 2)
- 33,000 x $8/M = $0.264; $8 is Fable 5.2 base input (pricing page). Token count is from Claude Code 2.1.207 in July; cached reads cost far less, so "can cost more" not "cost".
- Scripts reproduce $0.54, $7.80 and 4/49/83%.

## Other wording
- Packs row: "40 to 42 of 50 against 36" covers Spec Kit, Kiro, BMAD, OpenSpec only (not Superpowers or GSD), with a stated noise band of 5 tickets (-11).
- "toy task": the source calls it a support-desk benchmark.
- Time limits: add that GPT-5.4 mini kept a gap (30 to 5).

## Not checked
Pi with DeepSeek not run; version numbers; cloud-session network access to DeepSeek; Aider last release; some 2611.39334 and 2609.33987 ranges only partly seen; the $0.06 to $0.26 plan estimate.
