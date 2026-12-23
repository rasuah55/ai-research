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

## Taking stock, mid wave 1 (scout reports; not yet second-checked unless a reader is named)
- Readers started: read-gain-sources (2610.22466, 2607.12227), read-accept-rules (2612.35155, 2612.15967, 2609.39304), read-skill-loops (2602.12670, 2612.13341, 2609.33867). Still wanted: improver papers (2612.14010, 2612.33075), once scout improve-improver reports.
- Emerging picture: most tuned gain is overfitting or extra tries; plain parallel sampling matches or beats evolution at equal budget; unchecked self-written skills hurt, gated ones can help; edits must be tied to a real recorded failure (phantom rules 15/60 to 0/60).
- Shrinkage cases: DarwinX 50.5 to 100 tuned, 61.0 to 68.3 held-out; HDA 13 of 15 held-out below search; GEPA with 24+24 cases: validation to test gap 3 to 16 points.
- Calibrate the simulation with the real rate: 42.2% of 1,137 rewrites below their parent.
- Check wording myself: DGM "faked logs" against "removed logging".
- Tools: claude plugin eval (paired, 3 runs per arm); skill-creator (2-3 prompts; hold-out only for descriptions). GEPA needs an API key.

## Second stock-taking (improve-improver, curves, ai-rnd-speedup in; first two asked once to finish their notes)
- Reader read-improver started: 2612.14010, 2612.33075, parts of 2505.22954 (also settles the DGM logging wording).
- Compounding: a better improver can help once and can transfer (DGM 50 against 39 frozen; HyperAgents transfer 0.630, but equal to the hand-made baseline 0.630; RSI-Kernel +0.60). Stacking is not shown: 2612.14010 no build-up over 8 generations; HyperAgents second run 0.640 against 0.610, not significant; R^3 (2612.35479) editor gain 56.8% on the selection panel, 8.3% on fresh seeds.
- Curves: most gain in rounds 1 to 3 (Self-Refine, APE, OPRO). Self-judged training: length-controlled score peaks at round 1 and falls (2502.08922).
- AI speeding up AI research: METR trial 19% slower (early 2025 tools), later update unreliable by METR's own account; METR review of Anthropic about 2x (1.3 to 3); self-reports 3x. No randomised measure of ML research output found.
- Sign of METR Feb 2026 figure: being checked by me at the source.

## Third stock-taking (after the usage reset)
- read-gain-sources: 54% overfitting is a mean over 21 settings, driven by ALFWorld and LiveMath. Median held-out/search gain (derived) 62% overall, 49% without ALFWorld, 22% on SWE-bench; 5 of 21 negative. Say "roughly half survives, very unevenly", NOT "most does not carry over".
- read-accept-rules: 51 to 67% is champion against hand-written baseline, not against accept-all. At 16 cases the published cross-fitting rules end at or below baseline. One-run comparison accepts 45.8% of identical candidates.
- read-skill-loops: the 25 of 44 harmful edits are reward-label edits, not the verified gate. SkillsBench self-written = authored without outcomes, not a loop. EvoSkillQA ungated still beat static (88.08 against 82.0), gated 93.08.
- METR Feb 2026: "-18% speedup" means tasks took less time (faster); METR calls it unreliable. Settled at source.
- Simulation, third mix "measured" (50% help, 42% hurt, directions from 2611.06444; effect sizes invented and too large): 20 edits, n=7, 3 runs, keep-if-better +23.2; accept all -1.8. Even +13.4, harsh -2.0. So quality of proposals moves the result more than the rule; three repeats beat a stricter rule in the two mixes with good edits.
- Out now: read-improver, read-small-optimizers, read-human-upkeep, dig-self-correction; scouts negatives, human-curated, few-cases finishing notes.

## Update 4 (23 Dec, 22:55 UTC): all helpers in, draft written
- read-improver: no reliable evidence that improving the improver raises later gains. "Faked logs" is wrong wording.
- read-human-upkeep: automatic and engineer upkeep tie within noise; structured failure/outcome record stops bloat, free-text reasons do not. Nobody compares human approval with none.
- read-small-optimizers: nothing tested at 7 to 30 cases; GEPA needs per-criterion feedback; validation overstates.
- dig-self-correction: works where checking is easy; one review, no repeats; writing and plans unsettled.
- Verdicts: R1 change, F10 keep (tightened), P6 change, P8 reuse, E1 change. Next: skeptic, fix, closing message.
