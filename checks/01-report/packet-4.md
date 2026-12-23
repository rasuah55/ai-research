# Packet 4

## 1
**Finding:** On 100 everyday assistant tasks, the middle spread was 47.9 points between models and 8.3 between harnesses ([ShellBench]). Some of that 8.3 is noise.
**Sources:** https://arxiv.org/abs/2611.32946
**Stands under:** Outside coding

## 2
**Finding:** Orchestrator code | Failed 24% of travel chats, against 11.5% with the whole procedure in the prompt ([2604.27891]) | Try the plain prompt first
**Sources:** https://arxiv.org/abs/2604.27891
**Stands under:** What each part earns

## 3
**Finding:** F9 Checks in plain code | Yes: [Claude Code hooks] run them | Yes, if they report rather than block on doubt | `keep` | In one small study every repair came from a plain-code check and none from the second model ([2612.31933]).
**Sources:** https://code.claude.com/docs/en/hooks https://arxiv.org/abs/2612.31933
**Stands under:** What this means for the plan

## 4
**Finding:** Tools | Bash alone took a 550B model from 65.8 to 69.4 at half the cost, but a 30B model from 25.2 to 10.2 ([2609.20804]) | Fit to the model
**Sources:** https://arxiv.org/abs/2609.20804
**Stands under:** What each part earns

## 5
**Finding:** Why this split:** Claude Code cannot give its helpers a different provider. OpenCode can, but a Claude plan login may not be [used through other tools], so its brain would need paid API access. Calling Pi as a command should keep Claude on its normal login (our reading of the terms).
**Sources:** https://code.claude.com/docs/en/legal-and-compliance
**Stands under:** The recommended base

## 6
**Finding:** Toolkit | LangGraph with [Deep Agents] | Active | Yes | Saves state; you write code
**Sources:** https://raw.githubusercontent.com/langchain-ai/deepagents/HEAD/README.md
**Stands under:** The harness map

## 7
**Finding:** For DeepSeek Flash the evidence conflicts.** On one accounting task, Claude Code and Codex ran two hours and delivered nothing, while OpenCode scored 0.54 for $0.26 ([2610.36405], one run each). On ShellBench, Claude Code scored 43.8 and Pi 41.2, but at $0.15 against $0.019 an attempt ([2611.32946]).
**Sources:** https://arxiv.org/abs/2610.36405 https://arxiv.org/abs/2611.32946
**Stands under:** What weaker models need

## 8
**Finding:** A controlled two-agent ablation (Claude Code and Codex, 17 real tasks, 288 evaluated runs) found that whether the repo's AGENTS.md was included did not measurably change correctness; the authors say the design could only bound effects to roughly 10-30 points and could not detect effects under 15 points.
**Sources:** https://aclanthology.org/2026.realm-1.5.pdf
**Stands under:** Abstract; Introduction contributions

## 9
**Finding:** Cheap workers under a strong brain are not a proven saving.** In coding, a cheaper helper model gave -2.4 points [-5.5, +0.4] at 1.7 times the cost, because the directing model alone cost 1.6 times a solo run ([2611.33893]). We found no controlled test on research or writing.
**Sources:** https://arxiv.org/abs/2611.33893
**Stands under:** In short

## 10
**Finding:** Null side.** [METR] found no significant difference between Claude Code or Codex and its own simple setups. Swapping harness flips about as many results as running the same one again ([2610.04433]).
**Sources:** https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/ https://arxiv.org/abs/2610.04433
**Stands under:** The conflict: no difference, or 13 to 21 points?

## 11
**Finding:** Finish check | A stronger checker on a weaker worker: +3.4 to +6.5 ([2609.33987]); no cost given | Worth it when the checker is better
**Sources:** https://arxiv.org/abs/2609.33987
**Stands under:** What each part earns
