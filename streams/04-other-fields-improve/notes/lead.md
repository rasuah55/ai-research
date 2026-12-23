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
