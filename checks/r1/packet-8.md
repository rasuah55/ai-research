# Packet 8

## 1
**Finding:** The authors read the harness gap as a sign that retrieval plus orchestration, not retrieval alone, sets the score, and they say the harness shapes the system prompt, tool descriptions and how hits are rendered.
**Source:** Is Grep All You Need? How Agent Harnesses Reshape Agentic Search https://arxiv.org/abs/2605.15184
**Place:** Section 4.1.4 Discussion, second-to-last paragraph
**Setting given:** LongMemEval-S, 116 questions, grep and vector, Chronos vs provider CLIs
**Limits given:** authors' interpretation; no harness ablation isolating prompt vs tools vs rendering

## 2
**Finding:** The Champion-Challenger held-out result (67% to 51% at B=100) is the final champion against the hand-written baseline, not against accept-everything; the accept-everything comparison is reported on training success only.
**Source:** Scale and Selection: What Makes Automatic Harness Evolution Work for Visual-Interface Robot Agents https://arxiv.org/abs/2609.39304
**Place:** Section 4.3 and Figure 3
**Setting given:** robot-agent harness, one campaign per batch size and rule, 30 rounds (accept-all stopped at 10 or 20), one run per case
**Limits given:** no repeated campaigns; accept-all curves are training scores; batch size also changes how much evidence the optimizer reads, so it is not a pure gate effect

## 3
**Finding:** On ShellBench, DeepSeek V4.1 Flash does best under Claude Code and worst under Codex, the reverse of kw-bench where Claude Code scored zero.
**Source:** ShellBench: What Matters More for AI Agents, Models, or Harness for Everyday Tasks https://arxiv.org/abs/2611.32946
**Place:** Table 5
**Setting given:** 100 everyday tasks, three attempts at each of three efforts, four harnesses for this model, OpenRouter pinned to DeepSeek
**Limits given:** LLM judge on 90 tasks; 9.7-point gap; team includes an OpenClaw maintainer and NVIDIA; OpenCode not tested

## 4
**Finding:** The harness-transferability survey (v2) reports that the AHE harness, developed on GPT-5.4-high, when moved unchanged to three other model families on Terminal-Bench 2 raised success from 51.7% to 61.8% on DeepSeek-V4-Flash, 56.2% to 62.5% on Qwen3.6-Plus, and 36.5% to 41.6% on Gemini-3.1-Flash-Lite-Preview. The survey notes that the middleware contribution was not isolated in these comparisons.
**Source:** Harness Transferability in LLM Agents: https://arxiv.org/abs/2612.33451
**Place:** Section 4.2.1 (Complete harnesses across model families), finding F1; v2
**Setting given:** Terminal-Bench 2, 89 tasks, same tasks as development; harness moved unchanged; three alternate executor models; the survey reports these as drawn from AHE (2604.25850)
**Limits given:** Survey's own reading; transferred harness is the authors' own; gains are per-model single-run point estimates; "Neither comparison isolates the contribution of its middleware"; the 10.1 point gain is the largest of the three

## 5
**Finding:** On EvoCowork office tasks the harness ranking depends on the model, and with Sonnet 5 Claude Code scores below the minimal mini-SWE-agent and OpenHands and only about a point above OpenCode.
**Source:** EvoCowork: A Benchmark for Real-World Office Tasks https://arxiv.org/abs/2610.14828
**Place:** section 4.2 / Table 3
**Setting given:** 240 office tasks, mean reward x100, one run per task, four general-purpose harnesses, none built for office work
**Limits given:** single run, no intervals; difficulty labels calibrated on Sonnet 5

## 6
**Finding:** BLADE, which audits what each agent received at each handoff, raised step accuracy over all-at-once on five Who&When subsets, and adding handoff-level audit findings added 2.4-3.4 points.
**Source:** BLADE: Auditing Information Use for Failure Attribution in LLM Multi-Agent Systems https://arxiv.org/abs/2610.18780
**Place:** Abstract; Section 4 (Overall attribution accuracy) and Section 1 contributions
**Setting given:** 1,228 failed runs across five Who&When and Who&When Pro subsets; eight strategies under one decision interface
**Limits given:** attribution method, not a brief-writing intervention; audit requires access to what each agent received

## 7
**Finding:** On HotpotQA in 2610.26020 neither GEPA nor a manually engineered prompt beat a one-line baseline, and GEPA on Qwen kept the seed unchanged.
**Source:** Understanding When Reflective Prompt and Skill Optimization Helps on Locally Served Reasoning Models: A Two-Model Study of GEPA and SkillOpt https://arxiv.org/abs/2610.26020
**Place:** Table 1, Section 6.4
**Setting given:** 500 held-out questions; 1220 GEPA metric calls taking 9h45m (DeepSeek) and 13h25m (Qwen)
**Limits given:** one run per cell; strong baseline so little room to improve

## 8
**Finding:** More communication rounds raise accuracy but cost; for naive Minion, going from 1 to 5 max rounds gives +8.5 points, and each extra round costs about $0.006 per query for +4.2 points.
**Source:** Minions: Cost-efficient Collaboration Between On-device and Cloud Language Models https://arxiv.org/abs/2502.15964
**Place:** Section 6.4 "Does performance improve as we increase the maximum number of rounds?"
**Setting given:** Minion (naive chat) with Llama-3.2 local; three tasks averaged
**Limits given:** the paper's scratchpad sentence reads '8.6 dollars' per round, which is probably a unit error for cents or $0.0086; not checked

## 9
**Finding:** Aggressive tool-output compression also lowered task completion in one SWE-bench-derived Go subset, and the paper says it can add retrieval and turns that offset token savings.
**Source:** Token Reduction Is Not Cost Reduction: An Empirical Study of End-to-End Efficiency in API-Based Coding Agents https://arxiv.org/abs/2607.12161
**Place:** Abstract; Section 7.4 (single-shot probe)
**Setting given:** Claude Sonnet 4.6, single-shot, ContextBench-Go, 40 tasks x 2 arms for the probe
**Limits given:** Very small counts (1 vs 2 resolved); single model; single-shot not agentic loop; authors say the study was not designed as a non-inferiority trial
