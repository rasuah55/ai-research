# Stream 03 notes: CEGIS-style propose, check, counterexample loops (helper: cegis-loops)

Claims are in streams/03-repetition-maths-cs/claims/cegis-loops.jsonl (IDs 03-cegis-loops-01 to -29).

## What exists
- Theory: Jha and Seshia, arXiv 1505.03953, compare CEGIS variants by the type of counterexample the oracle returns and by bounded vs unbounded memory. Jha and Seshia, arXiv 1407.5397, show minimal-counterexample CEGIS (MinCEGIS) has the same power as CEGIS, while history-bounded counterexamples (HCEGIS) differ, and "none dominates the other". No LLM, no round counts.
- Origin: Solar-Lezama's 2008 sketching thesis (Berkeley EECS-2008-177) defines CEGIS as a SAT-based learner fed a small number of test cases plus a validator that generates new inputs.
- LLM proposers, 2023 to 2026: Olausson et al. (2306.09896, ICLR 2024); Chen et al., Self-Debugging (2304.05128); Orvalho et al. (2502.07786); Loopy (2311.07948); PGS (2506.18315); a planning CEGIS loop (2605.16142); AlphaEvolve (2506.13131); a Dafny annotation loop (2601.12845).

## What works
- Feedback that is small and property-based helps. In PGS (2506.18315, Table 1), the minimal-token counterexample beats the maximal one: +13.2 vs +9.1 pass@1 points on LCB-Easy (average of three models). This is the closest thing I found to a "which counterexample helps" ablation, and it is the authors' own.
- Counterexample loops with a cheap, precise checker work for planning heuristics: 7x fewer programs and about 40x less evaluation time than sample-and-select (2605.16142). Authors' own numbers.
- Self-Debugging with unit-test results plus an explanation gains up to 12% (2304.05128). The paper says successful runs mostly end within 3 turns (not tabulated in what I read).
- Loopy: with a budget of 15 LLM responses, 8 completions plus 7 repairs verify 15 more benchmarks than 15 plain completions (2311.07948).

## What does not work, or only sometimes
- Self-repair vs resampling at equal compute: Olausson et al. find several cases where i.i.d. sampling matches or beats repair, especially at small budgets (2306.09896).
- Robot code-as-policy (2611.06863): feedback arm 85.3% vs resampling 68.3% within five retries. But feedback from other episodes and a fixed guidance give similar results, so the gain may not be failure-specific.
- Lean (2610.22698): no tested one-step feedback beats instruction-only resampling; without the failed proof, correct diagnostics do not beat wrong ones.
- Intrinsic self-correction on reasoning degrades performance at times (2310.01798). Not code, and it has no external checker.
- Security over iterations (2603.08520): 43.7% of GPT-4o chains have more vulnerabilities than baseline after ten rounds; SAST gating raised latent degradation from 12.5% to 20.8%.

## Surprises
- Little direct evidence compares counterexample against natural-language explanation on the same task. The closest are Self-Debugging's feedback families and PGS's feedback forms.
- The round-count question is answered mostly by caps (5, 8, 10 rounds) rather than by curves.

## Still open
- Termination: CEGIS terminates only over finite candidate sets or bounded validators (our reading from the theory papers). No LLM paper I opened gives a termination bound.
- Whether AlphaEvolve's "No evolution" ablation (feeding the same program again) is a fresh-start control: its results are in Figure 8 only, not in text.
- The Solar-Lezama thesis full text was not checked beyond its abstract.

## Sources not opened
- FunSearch, Nature 2023, DOI 10.1038/s41586-023-06924-6 (found, not opened).
- DafnyPro, arXiv 2601.05385; ATLAS, arXiv 2512.10173.
- Delta Prover, arXiv 2507.15225; APOLLO, arXiv 2505.05758.
- CodeARC, arXiv 2503.23145 (differential-testing feedback, budget ablations).
- Loop invariants with repair: InvWeaver, arXiv 2607.05478.
- Jha et al., arXiv 2309.16436, has no quantitative results in the HTML.
