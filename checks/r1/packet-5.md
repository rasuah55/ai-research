# Packet 5

## 1
**Finding:** With the model fixed, success varies about one ninth as much across harnesses as it does across models; cost varies about a third as much.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** Table 15, B.1.7
**Setting given:** 8 models, Claude Code, Codex, Pi; SWE-bench Lite, TB2, TB4 pooled; 24 pairs per benchmark
**Limits given:** three mature general coding harnesses only; public benchmarks; models from Haiku 4.5 to Fable 5

## 2
**Finding:** Across seven single-component changes in Codex (tools, descriptions, output handling, subagents), average success moved by -1.9 points, and a change above 5 points on average is ruled out.
**Source:** 1Introduction https://arxiv.org/abs/2612.05657
**Place:** B.3.2
**Setting given:** GPT-5.6 Sol and Luna; SWE-bench Lite, TB2, TB4
**Limits given:** bounds the average only; a single part may still move up to 15.5 points; 15 to 30 tasks each

## 3
**Finding:** SEAL forgets earlier edits: when the model is updated on a stream of passages, performance on earlier passages declines as edits accumulate. The authors did not optimise for retention.
**Source:** Self-Adapting Language Models https://arxiv.org/abs/2506.10943
**Place:** Section 5 Limitations, 'Catastrophic forgetting'
**Setting given:** sequential knowledge-incorporation edits on a stream of test passages; re-evaluation on all previously seen tasks after each update
**Limits given:** authors state they 'do not explicitly optimize for retention'; the decline is shown in a figure, not a table in this excerpt

## 4
**Finding:** GPT-4o-mini kept a 28-point loss under the heavy JSON schema with no truncation, and a larger cap did not help, so cut-off output is not the whole explanation.
**Source:** Capacity, Not Format: Rethinking Structured Reasoning Failures https://arxiv.org/abs/2606.09410
**Place:** Section 5.3
**Setting given:** GPT-4o-mini, MATH Level 5, 100 problems, heavy instruction JSON against chain-of-thought (62.3%)
**Limits given:** one weak older model; maths; 100 items

## 5
**Finding:** With Haiku 4.5 as executor the Opus adviser raised cost as well as score (BrowseComp $0.20 to $1.07, Terminal-Bench $0.35 to $0.55), and the pair stayed well below Sonnet 4.6 alone on score (41.2 against 58.1, 49.0 against 59.6) at much lower cost than Sonnet.
**Source:** The advisor strategy: Give Sonnet an intelligence boost with Opus | Claude by Anthropic https://claude.com/blog/the-advisor-strategy
**Place:** chart images "Advisor tool performance"
**Setting given:** BrowseComp 1,266 problems one attempt; Terminal-Bench 2.0 89 tasks x 5
**Limits given:** derived; costs are in images only; vendor's own test; chart title says Haiku 4.6 but columns say 4.5

## 6
**Finding:** Huntley says Ralph "has defects" and that it is "deterministically bad in an undeterministic world", and he advises against it in existing codebases.
**Source:** Ralph Wiggum as a "software engineer" https://ghuntley.com/ralph/
**Place:** intro section
**Setting given:** author's own assessment
**Limits given:** opinion from the technique's author

## 7
**Finding:** On GAIA the planner-actor-rater scaffold that gave Opus its Level 2 gain cost about 1.5 times as much in total and 1.9 times as much per correct answer as the ReAct default.
**Source:** Scaffold Effects on GAIA: A Controlled Comparison https://arxiv.org/abs/2606.08529
**Place:** Appendix N, Table 20
**Setting given:** Claude Opus 4.7, GAIA Level 2, 258 attempts per scaffold, log-derived cost; ReAct row is opus s1 144 correct at $81.57
**Limits given:** ratios derived; total cost includes spend on errored units; on Gemini the planner-executor scaffold was cheaper than ReAct

## 8
**Finding:** In RigorBench (a 100-task pilot run on one model, Gemini 3.5 Flash), Superpowers scored the same as a bare ReAct baseline on process discipline (0.41 vs 0.40) and higher on outcome correctness (0.70 vs 0.64), while the authors' own planning-enforced harness Agent-Rigor scored 0.53 and 0.83.
**Source:** RigorBench: Benchmarking Engineering Process Discipline in Autonomous AI Coding Agents https://arxiv.org/abs/2606.22678
**Place:** Table III and Section VI-A
**Setting given:** 100 tasks (20 per category) in five categories; four harnesses on the same model gemini-3.5-flash; Docker per run, 60-minute timeout, 200K-token budget; about 410 runs
**Limits given:** authors co-developed Agent-Rigor and the paper has an explicit conflict-of-interest statement; benchmark's pillars (e.g. planning fidelity) favour a planning harness; outcome gaps not tested for significance in the excerpt read; within a single harness, process and outcome not significantly correlated; pilot-scale

## 9
**Finding:** Anthropic's pricing page lists Opus 5.6 at $4 per MTok input and $20 per MTok output, with cache hits at $0.20.
**Source:** Pricing - Claude Platform Docs https://platform.claude.com/docs/en/about-claude/pricing
**Place:** Model pricing table, Claude Opus 5.6 row
**Setting given:** list prices, USD per million tokens, Claude API first-party
**Limits given:** vendor page

## 10
**Finding:** In a single-author coding-agent experiment, an agent given a store pre-seeded with four task-relevant notes, plus connected tools and explicit guidance, made zero memory calls in 114 turns; unseeded runs wrote 0-1 memories across five runs.
**Source:** Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding Agents https://arxiv.org/abs/2607.20972
**Place:** Section 5.2, Adoption
**Setting given:** One real feature task in a coding harness; twelve graded runs in total; four seeded notes; author's own harness
**Limits given:** Single author, affiliation "Independent"; one task; the seeded-voluntary arm is one run; authors say voluntary-write counts measure initiative, not capture quality

## 11
**Finding:** In Tam et al. the Claude 3 Haiku JSON condition on GSM8K had a 60% parsing error rate, against under 2% for XML, so the 23.44 is not a clean measure of reasoning loss.
**Source:** Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models https://arxiv.org/abs/2408.02442
**Place:** Table 3
**Setting given:** claude-3-haiku, columns Last Letter then GSM8K then classification tasks
**Limits given:** the paper uses an LLM answer extractor and argues parsing is not the main factor overall; it does not say how many errors were still scored correctly
