# Lead notes, stream 02
- Set up done. Plan sections 4, 5, 8, 9 read (private, not here).
- Wave 1: 18 scouts started. Names: harness-gains-a, harness-gains-b, improve-improver, curves, ai-rnd-speedup, self-correction, prompt-optimizers, few-cases, skill-evolution, memory-playbooks, reward-hacking, bloat-drift, weights-loops, evolution-search, claude-tools, ready-tools, human-curated, negatives.
- Decisive sources likely to need a reader: 2609.24972, 2612.35155 (winner's curse), 2612.15967 (accept rules), 2612.14010 (improver), 2612.33075, 2611.40326 (token-fair evolution), 2608.18066 (fragility), 2602.12670 self-generated skills.
- Own analysis planned: simulation of accepting edits with 7 to 30 cases (false accept rate, winner's curse, power), and shrinkage table.

## Own analysis so far: analysis/gate_sim.py (invented population, output in gate_sim.out)
- 7 cases, one run each, accept anything that scores better: seen gain 23.0 points, true gain 1.7. One in five kept edits is really harmful.
- Best of 10 rewrites on 7 cases: seen +22.0, true +3.9, and truly negative in 30%. On 30 cases: +14.7 against +7.8, negative in 16%.
- Three runs per case helps more than a stricter rule: 20 edits in a row at n=7 gives +13.7 (10% end worse) against +8.2 (23%) with one run.
- Accepting everything loses about 10 points. "p<0.05" almost never fires under 30 cases. "No new breaks" (P6 read literally) blocks nearly all good edits at n=30 because noise alone breaks a case.
- Todo: check it holds with a pessimistic mix of edits (few helpful) and cost in runs. Label it a model, not evidence.
- Reran with a harsh mix (5% of edits help, 25% hurt). At 7 cases NO rule improves the library over 20 edits (best +0.7 points, 42% end worse); at 30 cases with 3 runs, +4.7. So where edits come from (a real observed failure or not) matters more than the gate, and the best rule depends on how good the edits are. Outputs: analysis/sim_{even,harsh}_{1,2,3}.out. The numbers above came from the first run; re-quote from sim_even_*.out.
