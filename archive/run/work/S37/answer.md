**A better question:** not "does prepared knowledge help?" but "what does this task need that the model can neither know nor check?" Prepare that, and little else.

## 1. Answer

**Yes, it changes results when it is specific, correct and fits the task.** Generic advice, repository overviews and unreviewed self-written lessons average about nothing, or harm. In the two direct comparisons I have, stronger models gained less from good entries; in one, they lost more from stale ones.

What to do:

1. **Default to nothing.** A plain question gets no added knowledge. The always-loaded file holds only what the model cannot infer: odd commands, local conventions, preferences.
2. **Write an entry only after a failure** it would have prevented: when it applies and doesn't, steps, the trap, how to check, source, date. One job each.
3. **Keep the library small.** Names plus one-line descriptions in the user's words are enough. Link only true prerequisites; skip graphs.
4. **Deliver before the first draft.** If an entry must apply, load it by hook or explicit instruction. Show failure lessons only when that failure appears.
5. **Test cheaply.** Run the failed case three times without and three with, plus one task it doesn't fit. Keep it only if the difference is obvious.
6. **Repair or retire.** Recheck when a tool version or the model changes, or when an entry contradicts what is seen. If the bare model now passes, delete it. Rarely used and broken: delete.
7. **For weeks-long work,** keep dated raw notes. Don't let the model keep rewriting them into lessons.
8. **Look up fresh** whatever others can change: versions, prices, APIs, current state. Store how to look it up, not the value.
9. **Try knowledge before a bigger model** when the gap is a known procedure or reference.

## 2. Evidence

- **Curated skills help.** 87 tasks, 18 configurations: 33.9% → 50.5%; Claude Code with Opus 4.7: 43.0 → 61.2. Science gained 28.8 points, software 11.6. Skills the model wrote itself: −8.1 with Opus 4.7. (Jun 2026) [1]
- **Realistic conditions shrink the gain.** Opus 4.6: 55.4% with skills forced, 51.2% when it chose, 43.5% with distractors, 38.4% searching 34,000 skills with no tailored one, 35.4% with none. (Apr 2026) [2]
- **Repository files:** no significant change in success, cost up 20–23%. Sonnet 4.5, GPT-5.2, others. (Sep 2026) [3]
- **Staleness.** After the environment changed, old skill state moved Opus 4.7 by −11.4, −12.5, +5.9 and −13.0 points against no skill; Haiku 4.5 still gained on all four. In one setting, repair repaid its tokens after 21–42 uses. (Nov 2026) [4]
- **Constant rewriting corrupts lessons.** GPT-5.4 fell from 100% to 54% on problems it had solved, despite being given true solutions. (Aug 2026) [5]
- **Failure lessons** always in view scored lower than when shown on failure (0.296 against 0.364; 0.599 against 0.651). Qwen 9B only. (Oct 2026) [6]
- **Offered is not used.** At Vercel a skill went unused in 56% of cases: 53% pass, same as no documentation. Told to use it: 79%. Index always in context: 100%. (Jan 2026, vendor test) [7]
- **Model-extracted skills** harmed in 25% of pairings. (May 2026) [8]
- **Links:** over 27,210 skills, a graph added 0.057 recall; reranking by name and description raised it from 0.612 to 0.767. (Oct 2026, abstract only) [9]
- **Medicine:** on-screen reminders improved clinicians' adherence by a median 4.2%. [10]

## 3. What I tested

The permission system refused my planned agent runs, so these are **tool-less** `claude -p` calls. They cost $6.61, over the $5 target. Thresholds were fixed beforehand.

**Test 1.** Lab-unit conversion with SkillsBench's task, skill and scoring rule. Three composite records, one run each. Percent of needed conversions correct, and cost per run:

| | Haiku 5.5 | Sonnet 5.6 | Opus 5.6 |
|---|---|---|---|
| None | 68, $0.010 | 87, $0.059 | 90, $0.118 |
| Skill at start | 98, $0.010 | 100, $0.094 | 100, $0.184 |
| Skill after draft | 97, $0.020 | 97, $0.145 | 100, $0.295 |
| Generic "verify" text after draft | 71, $0.014 | 83, $0.092 | 86, $0.210 |
| Unrelated skill | 68, $0.013 | 91, $0.073 | 90, $0.157 |
| Skill, 10 factors falsified | 90, $0.012 | 94, $0.102 | 100, $0.194 |

- Haiku with the skill beat Opus without it, at about a twelfth of the cost.
- Late delivery repaired the draft but cost 1.5–2 times as much.
- The generic text changed no draft's score (0 of 9).
- Unrelated text added 24–33% cost.
- All nine runs flagged the false factors, which contradicted facts the models knew; Haiku still used a few.

**Test 2.** 195 skills listed, 30 tasks in their own words. Right skills named, with descriptions / names only: Haiku 83/77%, Sonnet 88/85%, Opus 94/89%. When asked to choose, models find most of them.

**Can't show:** long sessions, tool use, hooks, stale facts the model can't recognise, or small differences. The scoring ranges come from the skill itself, which favours it.

## 4. Against it

- Always-on can win: Vercel's short index beat on-demand skills.
- Large libraries can pay: retrieval plus task-specific rewriting lifted Opus 4.6 from 57.7% to 65.5% [2].
- Graph authors report gains [11], against [9].
- Raw traces often beat distilled skills in one benchmark [12]; skills beat workflow memory by 6 points in another [13].

## 5. Doubts

- I found no comparison of start, midway and on-failure delivery on current Claude models in long work.
- By my simulation, detecting a 50 → 66% gain needs about 150 runs per side. Personal tests reveal only large effects.
- The entry format, three-run test and retirement triggers are my judgment, untested as a package.
- Most sources are preprints on older models.

## 6. Elsewhere

- Ask for a second look only with new information: a test, source or tool result.
- Treat third-party skills as an attack route: poisoned ones succeeded up to 86.3% of the time [14].
- Compare every addition with "nothing", on cost too.

## Sources

All opened. [1]–[8] read in part (relevant sections and tables); [9], [11]–[14] abstract only, or little more.

1. SkillsBench: https://arxiv.org/abs/2602.12670
2. Skills in the wild: https://arxiv.org/abs/2604.04323
3. Evaluating AGENTS.md: https://arxiv.org/abs/2602.11988
4. When Agent Skills Go Stale: https://arxiv.org/abs/2611.22525
5. Useful Memories Become Faulty: https://arxiv.org/abs/2605.12978
6. Sentry: https://arxiv.org/abs/2610.02994
7. Vercel evals: https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals
8. From Raw Experience to Skill Consumption: https://arxiv.org/abs/2605.23899
9. IBM, skill dependency graphs: https://research.ibm.com/publications/what-skill-dependency-graphs-are-really-good-for-an-empirical-study
10. Cochrane, computer reminders (summary page): https://www.cochrane.org/evidence/CD001096_screen-point-care-computer-reminders-improve-care-and-health
11. Graph-of-Skills: https://arxiv.org/abs/2604.05333 ; SkillDAG: https://arxiv.org/abs/2606.03056
12. SkillEvolBench: https://arxiv.org/abs/2605.24117
13. Demystifying Agent Skills: https://arxiv.org/abs/2608.14036
14. SkillHarm: https://arxiv.org/abs/2606.02540

Test material: https://github.com/benchflow-ai/skillsbench and the "verification-before-completion" skill from https://github.com/obra/superpowers
