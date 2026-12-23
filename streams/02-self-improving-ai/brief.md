# 02. AI that improves itself

Plan sections to read (private kit, `plan.md`): Part 2 sections 4, 5, 8 and 9.

## Your questions (idea codes R1, F10, P6, P8, E1)
1. **Map the methods by what gets changed:** the single answer (self-refine, self-correction, verify and retry); the notes or memory; the prompt; the skills or playbook; the harness code; the search procedure; the model weights; and the improver itself. For each family give the leading examples, where the new information comes from (tests, a judge, a stronger model, the environment, nothing), what decides whether a change is kept, the gain on tasks the method did not tune on, the cost, and how it fails.
2. **How much of the gain survives?** Collect every case that reports both the tuned-on gain and the held-out gain. Work out typical shrinkage. Which safeguards help (held-out gate, regularising, size limits, diversity archives, human approval)?
3. **What goes wrong?** Overfitting to the test set, reward hacking, bloat (rules only ever get added), drift, collapse from training on own output, self-grading bias, forgetting. For each, the best documented case and the counter-measure that was shown to work.
4. **Does improvement compound?** Or does each loop flatten after a few rounds? Collect curves: gain per round. Include measured evidence on AI speeding up AI research (METR and others).
5. **When does self-correction with no outside signal work?** Collect both sides and settle it.
6. **The person's real situation:** a library of about 12 written procedures, 7 to 30 test cases, no model training, a small budget. Which methods work there? Check ready tools: DSPy and GEPA, ACE, skill-creator's evals, `claude plugin eval`, OpenEvolve, ShinkaEvolve, and others. What do they need, what do they cost per round, and have they been shown to work with that few cases?
7. **What do human-curated loops do better than automatic ones,** and what is the evidence?

## Start from (open these first, then go wider)
2609.24972 RRSI; 2607.15524; 2610.14224; 2612.15249; 2612.14010; 2609.27612; 2604.27488 (Skills-Coach); 2603.28052; 2310.02304 STOP; 2408.08435 ADAS; 2410.04444 Gödel Agent; 2505.22954 Darwin Gödel Machine; 2507.19457 GEPA; 2510.04618 ACE; 2506.13131 AlphaEvolve; 2303.11366 Reflexion; 2303.17651 Self-Refine; 2310.01798 (LLMs cannot self-correct yet); 2406.01297 (when can LLMs correct their mistakes); 2305.16291 Voyager; 2410.10762 AFlow; 2310.03714 DSPy; 2406.07496 TextGrad; 2203.14465 STaR; 2506.10943 SEAL; 2505.03335 Absolute Zero; 2309.16797 Promptbreeder; 2309.03409 OPRO. Also look for Self-Harness, HarnessX, ModularRSI, DarwinX, HarnessPro, autoresearch, ShinkaEvolve, OpenEvolve, and anything from October to December 2026.

## Already checked at source (23 Dec 2026)
- RRSI (2609.24972v3): prior harness-improvement methods "retain little of their evolve-set gain and several end below" where they started. With regularising, up to +6.0 on the tasks tuned on and up to +4.3 on all six held-out splits.
- HarnessTax (2612.05657): with the model fixed, changing the harness barely changes success and changes cost a lot. Ask what that leaves for harness self-improvement to gain.

## Special outputs
In the report: (a) a loop table: method, what changes, information source, gate, held-out gain, cost, failure; (b) a one-page design for how a small written process library should improve itself with 7 to 30 cases, no training and little money, built only from parts with evidence, saying which parts are your inference; (c) a short list of loops that look good and do not work.

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself (this one). 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Stream 03 has the mathematics of iteration and 04 has other fields. You have everything where an AI system improves an AI system.
