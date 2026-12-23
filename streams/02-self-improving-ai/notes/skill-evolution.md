# Stream 02, skill-evolution: do self-written or self-evolved skills help on held-out tasks?

## What exists
Nine papers were opened and quoted (claims 02-skill-evolution-01 to -29 in claims). Only two compare self-written skills with no skills and human-written skills on the same tasks: SkillsBench (2602.12670) and ICSL (2612.23799, no human arm). The rest compare an evolver against no-skill, against other evolvers, or against an ungated version of itself.

## What works
- Human-curated skills: SkillsBench, 87 tasks, 18 configs, 33.9% to 50.5% pass (claim 02-skill-evolution-03).
- Self-evolving optimizers with a held-out check: EvoSkillQA (2612.13341) on a 135-skill industrial web-QA library, 82.00% to 94.00% on a 400-query frozen human-reviewed test (claim -07). Qwen-Plus throughout.
- EvoSkill v2 (2610.25931): 81 to 126 of 312 held-out episodes on SpreadsheetBench v2 with Claude Sonnet 5.5; cost $12.84 for optimizer alone (claim -12).
- Skills-Coach (2604.27488): 33.59% to 88.02% on its own 48-skill benchmark, LLM-generated tests (claim -05). Gains are concentrated on weak skills; the 5 skills already at 1.0 did not change (claim -06).
- ICSL (2612.23799): skills distilled from the agent's own rollouts, held-out seeds: ALFWorld +0.260, TextCraft +0.104 (claim -28).

## What does not work, and when
- Self-generated skills without evolution: SkillsBench condition in which the agent writes its own skill packs then solves with only them. Below no-skill on all three configs: -8.1, -11.3, -11.5 pp (claim -01). Trajectory audit: packs never discovered, displace solver work, or confidently wrong (claim -02).
- Accept-every-edit: EvoGuard (2611.06444) finds 42.2% of 1,137 single-trajectory rewrites score below their parent (claim -17); on ScienceWorld and LiveCodeBench Accept-All falls below no-skill (claim -18).
- Reward-gated admission in R2Flow (2609.33867): 25 of 44 edits raise training reward but lower verified score; accuracy peaks at phase 3 then declines (claim -23). Cost 5.00 OOD points against 3.34 IID (claim -24).
- Ungated lifecycle library in EvoSkillQA: 159 skills and 88.08% final pass, HRR 0.92, against 151 skills, 93.08%, HRR 0.08 (claim -08). The gate also rejected 25 of 60 candidates in the admission study, which is a real cost (claim -09).
- Benchmark-level: 13 of 87 SkillsBench tasks show negative deltas, from heavy pipelines and no applicability boundaries (claim -03).

## Surprises
- EvoSkill v2 with pass/fail-only feedback ties SkillOpt (105 vs 107) at $0.53 against $6.65 (claim -13). Cheap, but not better.
- SkillACE's Trace2Skill baseline is flat at 61.7 vs 61.8 no-skill (claim -26).
- Skill count bloat is only visible in EvoSkillQA (135 to 159 ungated).

## Still open
- No paper here runs repeated self-evolution over many rounds against a fixed held-out set with a no-skill arm and a human-written arm together. SkillsBench has the arms but no rounds; EvoSkillQA has rounds but no human arm.
- Cost per round is reported in dollars only by EvoSkill v2 (optimizer only). EvoSkillQA reports calls and seconds per query. Others report none.
- SkillACE's GPT-5.5 AutoRefine row was read from a parsed table; claim -27 is a correction and the Qwen-block AutoRefine average (56.7 in claim -26's sibling text) is not confirmed.
- Claim -09 says "rejects 25 of 60 safe-or-unsafe candidates". The 25 is 60 minus 35 accepted; the paper's own text says three of them were false rejections.
- Claim -05 says the judge and optimizer are Sonnet 4.6; the paper only states the default LLM for optimization and fixing. Treat the judge model as unknown.

## Promising sources not opened
- SkillOpt (Yang et al., 2026) and SkillBoost (cited as [11] in EvoSkill v2), the main baselines in EvoSkill v2 and EvoGuard.
- Trace2Skill, AutoRefine (SkillACE baselines); SkillEvoReg (Nie et al., 2026) and SkillEvo (Yan et al., 2026), which EvoGuard cites as regression-testing and repair governance. No IDs looked up.
- SkillGate (Li et al., 2026), used as a baseline in SPIRE.
- Training-Free GRPO (Cai et al., 2025), the basis of Skills-Coach.
- CoEvoSkills (cited in EvoSkill v2 related work).

Our reading: the honest summary is that self-written skills with no check tend to be neutral or harmful on held-out tasks; checked edits help, but the checks are often on the same distribution the edits were built from. The strongest held-out evidence (EvoSkillQA) is from one industrial corpus.
