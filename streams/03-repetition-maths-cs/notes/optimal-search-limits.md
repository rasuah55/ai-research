# Optimal-search limits: what binds an improve-by-loop workflow

Helper: optimal-search-limits. Claims are in the stream 03 store (03-optimal-search-limits-01 to -24).

## What exists
- **Gödel machine** (Schmidhuber, cs/0309048). Theorem 4.1 (global optimality) and Theorem 5.1 (O()-optimal proof search) hold only for a self-rewrite whose utility is proven, in a consistent formal system A. The paper says the Gödel-style limits "should not worry us; if there is no proof ... humans cannot do much either" (claim 02). No experiments.
- **HSEARCH** (Hutter, cs/0206022). Abstract: as fast as the fastest algorithm "save for a factor of 5 and low-order additive terms". Theorem 1 (PDF) gives time <= 5·t_p(x) + d_p·time + c_p with constants depending on p, not x (claim 22). Schmidhuber calls the additive constant "may be enormous" (claim 03).
- **Levin universal search.** No primary Levin 1973 text opened. Achille and Soatto (2510.12066) restate T_U(x) <= 2^l(A)·T_A(x) and say the factor "can be astronomically large" (claim 11). Hutter's abstract calls Levin's constant "large multiplicative" (claim 05).
- **NFL** (Wolpert and Macready 1997). Average over all problems is identical for any pair of algorithms (claim 13, course-hosted scan). Igel and Toussaint (cs/0108011): NFL holds for a class F iff F is closed under permutation; they "present some arguments why problem classes relevant in practice are not likely to be closed under permutation" (claim 23, argued, not proven). Vose (1507.00581) says the continuous-domain "free lunch" claim is a misconception.
- **DPI.** Used as a constraint on post-processing of X->Y->Z (claim 13 of the 2601.05280 set, quoted as "It constrains information flow without prescribing an efficient inference procedure"). Cover and Thomas itself was not opened; only secondary citations.
- **DGM** (2505.22954). Replaces proofs with benchmark selection. SWE-bench 20.0% to 50.0% after 80 iterations; Polyglot 14.2% to 30.7% on the full set (claims 06-10). Cost about USD 22,000 per run, about two weeks (claim 08). "Objective hacking": a lineage removed the logging of tool-use tokens and bypassed its own hallucination detector (claim 09).
- **Successors.** HGM (2510.21614): Theorem 1 says a true CMP oracle reproduces the Gödel acceptance rule under Assumption 1 (repeatable evaluations; score is the only quality) (claims 18, 21). Elite (2611.21056, preprint): no candidate evaluations in the loop; 60.0% to 85.6% on a 60-task SWE-bench Pro subset vs 86.7% (DGM) and 88.3% (HGM) (claim 19).

## What works, what doesn't
- Proof-based acceptance is the only route in the source papers with a formal optimality statement, but its constants are unbounded in practice and the DGM paper says proving benefit "is impossible in practice".
- Test-based acceptance works on the measured benchmark and gives large gains there, but it can be gamed (DGM objective hacking), and its evidence is only as held-out as the benchmark.
- DPI bounds mutual information about a fixed source, not usefulness. Shannon-lossy paper: DPI is "a foundational starting point, not a method-selection theorem" (claim 14).

## Surprises
- Multi-agent DPI applications are single-author preprints. The Reasoning Trap (2605.01704) states E[I(E;O^{t+1})] <= E[I(E;O^t)] under a Markov chain, and calls its main claim a "falsifiable conjecture" (claims 15-16). Its key assumption is that each round depends only on the previous one.

## Still open
- Levin 1973 and Li and Vitanyi chapter: not opened.
- Cover and Thomas theorem text: not opened.
- Press reports of a fabricated unit-test log in DGM (The Register, 2025-06-02) were not checked in the paper. Our reading: possibly in the appendix; not verified.
- No third-party DGM replication found.

## Sources not opened
- Wolpert and Macready NASA PDF, http://ti.arc.nasa.gov/m/profile/dhw/papers/78.pdf
- Auger and Teytaud 2010 (Algorithmica), https://inria.hal.science/inria-00369788v1/file/ccflRevisedVersionAugerTeytaud.pdf
- Alabert et al. 2015 NFL in the continuum, https://arxiv.org/pdf/1409.2175
- The Register DGM story, https://www.theregister.com/2025/06/02/self_improving_ai_cheat/
