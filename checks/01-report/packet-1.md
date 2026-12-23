# Packet 1

## 1
**Finding:** H1 Harnesses | Yes, dozens | Finished ones usually score close; costs differ | `reuse` | Model choice usually matters more ([HarnessTax]). Spend effort on checks and fit, not on a new loop.
**Sources:** https://arxiv.org/abs/2612.05657
**Stands under:** What this means for the plan

## 2
**Finding:** For DeepSeek Flash the evidence conflicts.** On one accounting task, Claude Code and Codex ran two hours and delivered nothing, while OpenCode scored 0.54 for $0.26 ([2610.36405], one run each). On ShellBench, Claude Code scored 43.8 and Pi 41.2, but at $0.15 against $0.019 an attempt ([2611.32946]).
**Sources:** https://arxiv.org/abs/2610.36405 https://arxiv.org/abs/2611.32946
**Stands under:** What weaker models need

## 3
**Finding:** Not everything is explained.** In one machine-learning contest, a minimal agent beat four others by 15 to 38 medal points at equal time on GLM 5.2, but was level on DeepSeek V4 Flash ([2609.40303], its authors' own agent).
**Sources:** https://arxiv.org/abs/2609.40303
**Stands under:** The conflict: no difference, or 13 to 21 points?

## 4
**Finding:** Fleets | [Gas Town], [Vibe Kanban] | Burned down; sunsetting | n/a | Avoid
**Sources:** https://simonwillison.net/2026/Aug/4/steve-yegge/ https://raw.githubusercontent.com/BloopAI/vibe-kanban/HEAD/README.md
**Stands under:** The harness map

## 5
**Finding:** A rule may hold better when said just before the task.** On one open model, rules were broken in 1.7% of runs when said in chat just before the task, and 38.1% from an instruction file. Counting aborted runs as breaks narrows it to 17.8% against 43.2%, and a second model still broke one rule 23 times in 29 ([2612.09551]).
**Sources:** https://arxiv.org/abs/2612.09551
**Stands under:** In short

## 6
**Finding:** Giving the subagent to an untuned 4B base model did not reduce frontier tokens (+12.7%) and cut terminal calls only by half, while the fine-tuned 4B model reduced frontier tokens 0.5% to 13.0%; the authors attribute the gain to training the small model.
**Sources:** https://arxiv.org/abs/2605.03195
**Stands under:** Section 6.2 Table 3

## 7
**Finding:** Subagents | Same-price helpers: 3 times the cost, no visible gain ([HarnessTax]). Cheap ones told what to take on: a coding task fell from $2.11 to $0.81 in all, 29 of 50 solved both ways ([2611.33098]) | Off by default; test cheap ones
**Sources:** https://arxiv.org/abs/2612.05657 https://arxiv.org/abs/2611.33098
**Stands under:** What each part earns

## 8
**Finding:** Research | PANINI-DR, MiroFlow | Research code | Not confirmed | Written plan plus saved state: +16.7 points ([2610.15208])
**Sources:** https://arxiv.org/abs/2610.15208
**Stands under:** The harness map

## 9
**Finding:** Instruction files | Written by a model: no gain, 20 to 23% dearer. Written by people: +2.4 points, not significant ([2602.11988]) | Short, by hand
**Sources:** https://arxiv.org/abs/2602.11988
**Stands under:** What each part earns

## 10
**Finding:** Missing:** the quote check, a spending cap, a job log, and a real run. DeepSeek returns an error if its thinking text is not sent back; Pi's [change log] says this is fixed.
**Sources:** https://raw.githubusercontent.com/badlogic/pi-mono/HEAD/packages/ai/CHANGELOG.md
**Stands under:** The recommended base

## 11
**Finding:** F8 Search the record, check for missed evidence | The rule is one line; a Claude Code [stop hook] can enforce it | Rule: small gain on Claude. Check: untested for AI agents | `keep` the rule, `test` the check | +5 to +8 points on Claude, with ranges that touch zero ([2611.39334]).
**Sources:** https://code.claude.com/docs/en/hooks https://arxiv.org/abs/2611.39334
**Stands under:** What this means for the plan
