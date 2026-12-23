# 09. Skills: choosing, loading, indexing, ordering

Plan sections to read (private kit, `plan.md`): Part 2 sections 4, 6, 7C, 8 and 9.

## Your questions (idea codes P1, P3, P4, P5, P7, D2)
A skill is a written procedure an AI loads when it needs it. The person wants a small index that is always present, with the right procedure loaded by rule, so that parts of different methods can be combined at the moment each one helps. Computer science knows a lot about indexing, search, retrieval and sorting: use it.
1. **Do skills help at all?** By model strength, by who wrote them (people or models), by task type. When do they hurt?
2. **What should the chooser see (P3)?** Title and description, a structured card, or the full text. Collect every measured comparison.
3. **How large can the always-present index get** before the right skill stops being picked? Curves of accuracy against library size, for strong and weak models. What fails first: overlap between skills, length, or position in the list?
4. **How to choose:** the model reads the list; keyword or embedding search; two stages (cheap filter, careful pick); a decision model scoring each; several scorers that agree (P4); plain rules. Matched comparisons. The plan's z-score agreement rule was found unstable: what does rank fusion research say to use instead?
5. **Wrong skill, no skill, several skills.** What is the cost of loading the wrong one? How often is "none" the right answer and do choosers say so? Do several loaded skills interfere?
6. **Ordering the steps (P5).** Work backwards from the result, keep a partial order, run first the check that can rule out most per unit cost. The computer science: partial-order and least-commitment planning, database filter ordering (the exact rule for expensive predicates and when it is optimal, including dependent filters), decision trees, test ordering in diagnosis and fault finding.
7. **Older science of choosing methods.** Algorithm selection (Rice, SATzilla and successors), hyper-heuristics, case-based reasoning, production systems and conflict resolution (OPS5, Soar), the utility problem (adding learned rules can slow or worsen a system), recommender systems, faceted classification and library cataloguing, expert finding, learning to rank, sorting with noisy comparisons.
8. **What tools already do this?** Claude Code skills and their loading rules (read the current docs), skill marketplaces and registries, tool search, skill routers, process packs. What does Claude Code do as the number of skills grows (truncation, budgets)? Which parts need not be built?

## Start from (open these first, then go wider)
2602.12670; 2603.22455; 2610.08875; 2604.04323; 2606.18051; 2608.06196; 2608.14943; 2609.35692; 2608.04828; 2608.11888 (skills can be harmful); 2605.09163; 2602.11988 (AGENTS.md); 2604.27488 (this is "Skills-Coach: A Self-Evolving Skill Optimizer via Training-Free GRPO", not the "agent skills spec" the plan calls it). For the agent skills specification itself go to agentskills.io and Anthropic's docs. For filter ordering: Hellerstein and Stonebraker on expensive predicates, and later work on correlated filters.

## Special outputs
In the report: (a) one decided design for choosing and loading in a library of 12 to 60 procedures, with each part marked evidence or inference, and what changes at 200 or more; (b) a small model in code of index cost against retrieval (tokens carried every turn at cached prices against extra calls and misses): Claude Opus 5.6 cache read $0.20 and uncached input $4 per million tokens, DeepSeek flash $0.003 and $0.15. Save the code; (c) the exact ordering rule, when it is optimal, and a worked example with checks like those in the plan; (d) a "don't build" list.

## Lead to check
A first calculation suggests the plan words its ordering formula wrongly. For check A, then check B: expected cost is cost(A) + chance that A passes x cost(B), and not cost(A) + chance that A fails x cost(B). Confirm it against the plan's own example.

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering (this one). 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Stream 14 judges the twelve procedure cards themselves and the "decide what would prove it first" idea. Stream 02 has how skills improve. You have how a skill gets chosen, shown, loaded, indexed and ordered.
