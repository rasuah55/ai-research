# Lead notes, stream 04

## Decisions
- Wave 1: 21 scouts, one per field question plus targets/drift and negative results. Next: take stock, 3 to 5 readers on verdict-carrying sources, draft, skeptic.
- Own simulation in `analysis/library_sim.py` (output beside it).

## Half-made conclusions (Our reading, before evidence is in)
- The trial (6 of 7 against 5 of 7) has exactly one disagreeing pair: exact test p = 1. Six wins with no losses is the least that reaches p < 0.05.
- Simulation: keeping every edit drifts down or wildly; "keep only if it won a paired test" matches or beats "keep if not worse" in pass rate, with roughly a fifth to a half of the rules. So ties go to "leave it out". Model gives extra rules no cost, so in reality the case is stronger.
- Trying many versions on the same 10 cases and keeping the best flatters it: 12 equal versions, the best looks like 91% when all are 70%.

## Trouble
- Pushing failed from 22:47 to 22:52 UTC (shallow clone, no common ancestor). Fixed with the new tools/save.sh from the coordinating session.
- Scout negative-results is back (15 claims). Claim 14 is reported only, and the 34% prior-success figure behind claim 15 was never opened: carry neither as a verdict without a second look.
- Scout biology-change (error threshold, mutation effects) was stopped by a safety filter: "Haiku 5.5 can't help with this", details [bio]. Not retried and not done by the lead. Any claims it saved before that stay; the rest is a gap to list under "Open and unverified". Tell the person in the closing message.
- Coordinator's warning: 35% of Haiku findings and 12% of Sonnet findings in other streams were overstated on re-reading. So scout findings here are leads until a reader or checker has read the source again.
- Second wave sent: readers read-base-rates, read-rca-debrief, read-lessons, read-checklists; diggers dig-bad-fixes, dig-earliest-step.
- Half-made conclusions: (1) most proposed improvements do not help (thirds at Microsoft, 10 to 20% at Google and Bing) and experts cannot pick the winners, so test before keeping; (2) but Azevedo's fat-tail result says many small tests can beat few large ones: a real counter-argument to "test everything properly"; (3) lessons databases fail at retrieval and follow-up, not at collection; (4) looking back works when structured and tied to the task, and corrective actions are mostly weak kinds; (5) rule stocks grow by births, not by lack of amendment; pruning happens when rules expire by default; (6) adjusting to noise adds variance, yet a drifting process does need adjusting (viscosity plant, RMSE 8.62 to 3.48), so the test is "is this a repeat or drift, or one-off noise?"
