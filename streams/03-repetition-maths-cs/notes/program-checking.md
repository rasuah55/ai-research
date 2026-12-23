# Program checking, self-correction and certifying algorithms (helper: program-checking)

## What exists
- **Blum-style checkers.** Blum's definition, as quoted by Kompella and Adleman, requires the checker's time, apart from queries to the program, to be o(T), "such that ... the checker run much faster than any program for x" (claim 08). Blum-Kannan 1989/1995 is the origin; the JACM copy was blocked (403), so the wording is secondary.
- **Self-testing/self-correcting (BLR 1990/1993).** A tester estimates how often P is wrong on random inputs. A corrector computes f(x) "nearly all the time" using P as an oracle. Passing the test shows P is right on most inputs (claims 12-13, via Warmbrand 2003).
- **Random self-reducibility.** A 2024 paper defines it with a combining function F that "can be computed asymptotically faster than f" (claim 09). It restates that a self-corrector turns a program that is correct on most inputs into one correct on every input with high probability (claim 10).
- **Certifying algorithms.** Each output comes with a witness, and the checker is "usually much simpler than the original algorithm" (claim 07, Mehlhorn et al. 1301.7462). Example: extended Euclid's s, t with g = s·a + t·b.
- **Freivalds.** The check A·B = C costs O(n^2) per round. If AB ≠ C, the chance of passing is at most 1/2 per round, so k rounds give 2^-k at O(k·n^2) total (claims 04-06; Theorem 2.1 in 0912.3925). The original 1977 paper ("Probabilistic machines can use less running time") was not opened.
- **Delegation.** GKR 2008/2015: for log-space uniform circuits of depth d, the verifier runs in (n+d)·polylog(n) time and the prover in polynomial time (claims 17-18). This is unconditional and interactive.

## What works, and when
- Freivalds is cheap for matrix products over a field. Limit: for one dense matrix-vector product, the check vector costs as much as the product itself (claim 14, Maverick 2609.10264). A sparse vector is needed to save time.
- Self-correction works only for random self-reducible functions. It does not apply to free-form text.
- Shallow computations (small depth d) get cheap GKR verification.

## What does not, or is unclear
- The 2024 self-proving-models paper requires a hand-written verifier, proven sound by a human, and the verifier must be more efficient than the prover (claim 02). Its experiment is one arithmetic task (GCD, 6.3M-parameter transformer, over 99% correct; claim 19).
- LLM-as-verifier results are statistical. Across 9 benchmarks, cross-family verification beat self-verification (claim 11, 2512.02304). This is not a soundness guarantee.
- Approximate (floating-point) checks need separate theory; the 2611.11618 preprint covers approximate GKR (single-author, not peer reviewed).

## Surprises
- Blum's "much faster than the program" condition is asymptotic, not a constant factor.
- Most "LLM verification" work uses statistical verifiers, not sound checks.

## Still open
- Original texts not reached: Blum-Kannan (JACM 1995, DOI 10.1145/200836.200880); BLR (JCSS 1993, DOI 10.1016/0022-0000(93)90044-W); Blum-Wasserman JACM 1997 (DOI 10.1145/268999.269003); McConnell et al. (Computer Science Review 2011, DOI 10.1016/j.cosrev.2010.09.009); Freivalds 1977; GKR ECCC copy (eccc.weizmann.ac.il/report/2017/108 was down).
- Liverpool matrix-correctness paper (https://livrepository.liverpool.ac.uk/3019893/1/matcor-janalgr.pdf) could not be opened (connection reset).
- Blum-Wasserman's list of problems with cheap checkers was not found.

## Promising unopened sources
- Blum-Kannan Purdue TR 88-013: https://cerias.purdue.edu/apps/reports_and_papers/view/701
- Kompella-Adleman checker paper: https://link.springer.com/content/pdf/10.1007/3-540-38424-3_36.pdf
- Freivalds-based verifiable inference, 2609.27367 (Freivalds as a diagnostic): https://arxiv.org/abs/2609.27367
- Approximate interactive proofs, 2611.11618: https://arxiv.org/abs/2611.11618

Our reading: a sound, cheap check exists for linear algebra and shallow computations, and for functions with random self-reducibility. For open-ended LLM output, no sound cheap check was found; the verifiers in the 2024-2026 papers are either hand-built for one task or statistical.
