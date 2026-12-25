# G5: does knowledge prepared beforehand change results?

## 1. Answer

**Yes, when it holds something the model lacks and can't cheaply find: a local convention, a trap, an exact specification, the person's own wishes. General advice on how to work well mostly changes nothing you can measure, and sometimes harms.** Stronger models usually gain less.

So, for the way of working:

1. **Start without a library.** Keep the short `CLAUDE.md` and `wishes.md`. Don't write cards such as "how to research" or "how to decide".
2. **Keep `cards/`, empty, with a gate.** A card needs a real, repeated failure that comes from missing knowledge. Run the saved case five times without the card and five times with it. Keep the card if at most one run without and at least four with succeed, and a neighbouring case stays right. For costly cases, three and three, all or nothing. At worst, one run each lets in 25% of useless cards; these rules 4% and 2% (*[sum](test/admit.py)*).
3. **Form:** under a page. When to use it, when not; the fact, convention or trap; where it came from and when; how to check the result. State facts, not a template, and say that the person's words win.
4. **Use code for steps that repeat exactly.**
5. **Moment:** show the few first lines at the start. The outside look may add a missed card later; in my test that repaired as much. If something can't be undone, give the card before it. Not at every step.
6. **Look up fresh** whatever changes: prices, versions, rules, people. The card says where to look, not the value.
7. **Keep `lessons.md` with the outside look,** as questions. Untested.
8. **Retire:** run the saved cases again when the model changes. Drop a card if the model now succeeds without it, or its source changed.
9. **Grow only when needed.** Up to some dozens, one list. From about a hundred, choose in a separate step. In the thousands, code searches the full text plus example requests. Link only what an entry *needs*, and let code fetch that. Similarity links add nothing.

## 2. Evidence

**Little or no gain**
- 98 public coding skills: 92 without a detectable effect; 76.6% to 76.9% overall. Two harmed, by putting their template above the task (up to -17 points). GPT-5.4-mini, Kimi K2.6, Haiku 4.5. [2603.15401](https://arxiv.org/abs/2603.15401)
- Skill libraries helped clearly in 9 of 54 settings. [2612.26833](https://arxiv.org/abs/2612.26833), abstract.
- Anthropic removed over 80% of Claude Code's standing instructions for Opus 5 and Fable 5 "with no measurable loss", July 2026. It advises skills for what is particular to you. [Post](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/); no figures.

**Gain when something was missing**
- Real GitHub issues: Sonnet 5 went from 80.6% to 100%, Haiku 4.5 from 30.6% to 88.9%. Ten of the twelve skills stated the fix. Where the issue already named the place, no gain. [2612.12725](https://arxiv.org/abs/2612.12725)
- Clinical data: a bare specification gave +0.162 reward; the skill around it only 0.024 more. Unrelated skills did nothing. GPT-5.4 Mini and 5.5. [2610.37459](https://arxiv.org/abs/2610.37459), abstract.

**Who writes it:** On Opus 4.7, hand-made skills gave +18.2 points, self-written ones -8.1. [2602.12670](https://arxiv.org/abs/2602.12670)

**Finding and following**
- Agents often leave a fitting skill unused: 44 points lost on average against being told to use it. [2611.34250](https://arxiv.org/abs/2611.34250), abstract.
- Search looks up to 44 points better when the author of the index also writes the test questions. Similarity links reached almost nothing new and did worse than more search results (690 skills). [2608.06196](https://arxiv.org/abs/2608.06196)
- Links to prerequisites, followed backwards, did help. [2604.05333](https://arxiv.org/abs/2604.05333), abstract.
- Two skills for the same job: rules followed fell from 93–99% to about 61%. Older or open models. [2610.25064](https://arxiv.org/abs/2610.25064), abstract.

**Moment:** a second model that reminds only when needed gave Opus 4.6 +2.4 and +2.5 points, Sonnet 4.5 +8.3 and +6.8. [2607.08716](https://arxiv.org/abs/2607.08716)

**Ageing:** outdated documents turned 30–37% of answers wrong in two open models. Stating when the evidence stopped applying nearly cured the larger ones; a date alone did little. [2609.31342](https://arxiv.org/abs/2609.31342), abstract.

## 3. What I tested

55 medical calculations from a public, checked set ([MedCalc-Bench Verified](https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified)), Sonnet 5.6, medium effort, one run each, plan fixed before. About $6 in all, a dollar over the limit.

| Added | Right |
|---|---|
| nothing | 46 (84%) |
| careful-work checklist | 49 |
| fitting worked example | 49 |
| neighbouring example | 51 |
| fitting example after the first answer | 49 |
| only "go over it again" | 46 |

**By my own rule nothing is shown:** no difference is significant. Afterwards I ran the nine failures three more times with nothing added:

- **Four came right at least once:** chance, not missing knowledge.
- **Two never did** (a due date, a "delta gap"), and the fitting example repaired both, early and late alike. Each hinges on a convention. The checklist and going over it again repaired neither.
- **Three failed in every arm.** The example didn't help; it may be judgment, or a disputable key.

The neighbouring example did no visible harm. The test can't show anything about open judgment, long work, finding a card, or Opus.

Files: `test/`.

## 4. Against it

- Curated skills raised all 18 setups by 16.6 points on average ([2602.12670](https://arxiv.org/abs/2602.12670)). But they were matched to tasks chosen to need expertise. Opus 4.8 gained 8.4.
- One study credits steadier procedure for 65.7% of skill cases, missing facts for 4.5% ([2608.14036](https://arxiv.org/abs/2608.14036), mostly the abstract). If so, tested procedures deserve more room than I give them.

## 5. Doubts

- Nobody we found tested cards on open, everyday judgment with current Claude models.
- That late equals early rests on two cases.
- The sizes in point 9, "under a page" and the gate for costly cases are my judgment.

## 6. Elsewhere

- One failure is weak evidence: four of nine vanished on repeating. Repeat before learning from it.
- "Go over it again" fixed 0 of 9.
- Test search with questions written by someone who hasn't seen the entries.

