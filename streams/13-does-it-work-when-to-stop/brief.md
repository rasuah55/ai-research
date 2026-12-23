# 13. Knowing whether it works, and when to stop

Plan sections to read (private kit, `plan.md`): Part 2 sections 8, 9 and 10 and the "Working rules" part of Part 3.

## Purpose
The person will test the surviving ideas later. Their trials so far had 7 to 8 cases (6 of 7 with the process library, 5 of 7 without). They cannot run hundreds of cases, they pay for some of the models, and their own attention is the scarcest thing. They need a way of testing that gives an honest answer at that size, or tells them plainly that it cannot.

## Your questions (idea codes E1, E2, E3, P6, F10)
1. **What can few cases show?** Paired designs, exact tests, sequential tests, Bayesian updating, repeated runs of the same case, sorting cases by difficulty. Work out the real numbers: at 7, 15 and 30 paired cases, how big must an improvement be to be seen reliably? What does 6 of 7 against 5 of 7 tell you? What raises power most for free (pairing, graded scores in place of pass or fail, harder cases, several runs per case)?
2. **Variance in AI runs.** How much do the same prompt and model vary between runs? How much of a benchmark gap is noise? Late-2026 numbers.
3. **Fooling yourself.** Winner's curse (the best of several variants looks better than it is), reusing the same test cases while tuning, contamination, picking the metric afterwards. The reusable holdout and the Ladder. How big is the shrinkage in practice?
4. **AI as judge.** Reliability in 2026, known biases (own output, length, position, confident tone), judges against human experts, checklists against overall scores, pairwise against absolute, how to calibrate a judge with 20 human labels, when a judge is fine and when it is not.
5. **Tracing a failure to the earliest step that broke (E3).** Automatic failure attribution for agents (how accurate in late 2026?), delta debugging, replay with one step changed, root cause analysis in other fields and its critics.
6. **When to stop (E2).** Optimal stopping, value of information, the secretary problem's limits, stopping rules in clinical trials and systematic reviews, satisficing, "enough to decide". How do deep-research agents decide to stop, and do they stop too early or too late?
7. **Ready tools.** Which evaluation tools suit one person with few cases (promptfoo, Inspect, Braintrust, DeepEval, skill-creator evals, `claude plugin eval` and others)? Free or paid, alive or not, what each does badly.

## Start from (open these first, then go wider)
2306.05685 and 2411.15594 on judges; 2404.13076 (models favour their own text); 2505.00212 and 2503.13657 on failure attribution; 2609.24972 (RRSI: harness improvement overfits its own test set); 2612.05657 (HarnessTax: paired statistics on 7,092 runs, a good example of method); Dwork et al. on the reusable holdout; Miller's "Adding error bars to evals"; Zeller on delta debugging; sequential testing with e-values; recent work on small-sample evaluation of language models.

## Special outputs
In the report: (a) a small evaluation recipe one person can run in an afternoon: which cases, how many, how scored, how compared, what result means "adopt", "drop" or "can't tell", with a worked example; (b) a table and code: number of paired cases against the smallest improvement seen 80% of the time, for pass or fail and for graded scores, with and without repeated runs, plus the chance that a change that does nothing gets adopted. Save the code; (c) a rule for promoting or retiring a written procedure with this little data (P6); (d) a rule for when research should stop; (e) your reading of every trial result quoted in the plan, section 9: what it does and does not show.

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop (this one). 14 Choosing the proof before the work.

