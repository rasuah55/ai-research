# Fixed points, contraction and iteration (stream 03, helper fixed-points)

## What exists (claims 03-fixed-points-01 to 20)

- **Banach.** Linz lecture notes, Theorem 1.27: for a contraction G of a closed subset W of a Banach space into W with constant q < 1, there is a unique fixed point u. A priori bound: q^k/(1-q) times ||u_1 - u_0||. A posteriori bound: q/(1-q) times ||u_k - u_{k-1}|| (claim 10).
- **Newton-Kantorovich.** Ferreira and Svaiter (arXiv 1209.5704), Theorem 1: F'(x0) nonsingular, Lipschitz constant L, ||F'(x0)^-1 F(x0)|| <= b, 2bL <= 1, and B[x0, t*] inside the domain, t* = (1 - sqrt(1-2bL))/L. Iterates stay in the ball and converge to the unique zero there, at least Q-linearly with ratio 1/2; with 2bL < 1, Q-quadratically (claim 09).
- **Local Newton.** UMD notes: a radius delta exists in the scalar case (claim 20). The radius is not computed.
- **Two-grid multigrid.** NASA CR 195045 (1992): the smoother must reduce the rough error; after the coarse-grid correction the residual is rough; the smoothing factor is the max over rough wavenumbers (claims 07, 08). Exception in the same notes: for convection-diffusion with large cell Peclet number there may be no smoother.
- **Anderson acceleration.** 1810.08455 (Evans, Pollock et al.): AA improves a linear rate but adds quadratic terms, so it does not speed up quadratic iterations (claim 11). 2610.30073 (windowed AA, affine contractions): AA(m) can reproduce plain fixed-point iteration exactly from some starting points (claim 17). 2609.28950: AA "generally lacks global convergence guarantees" (claim 16).
- **Richardson.** The asymptotic expansion E_h = alpha h^p + beta h^q + O(h^r) is an assumption (2406.08257, claim 15). For wave problems with discontinuities, measured rates often disagree with the a priori rate (1205.6504, claim 13).

## What works, what does not

Banach gives existence, uniqueness and computable bounds, but only for a map that is a contraction on the set in question. Newton converges fast only near a root with nonsingular derivative. Multigrid needs a smoother whose factor is bounded away from 1 uniformly in h. Richardson needs the expansion to hold; the 2406.08257 abstract says output is "not always amenable" to it.

## LLM loops

- 2607.22653 (GPT-5.5, 50 ICML 2025 abstracts, 10 iterations): exact fixed points in 94% of default-temperature and 100% of temperature-0 runs (claim 01). Exponential fit R^2 = 0.990 (claim 02). The authors say they did not estimate contraction and call the result empirical (claim 03). The criterion is surface edit distance, not meaning.
- 2502.15208 (successive paraphrasing, 15 rounds): a 2-cycle across models, tau from 0.60 (Llama3-70B) to 0.92 (Qwen2.5-72B) (claim 04). The "attractor" reading has no stability proof (claim 05).
- 2603.11228 (2026): under greedy decoding, chains enter small recurrent sets after few steps; sampling delays this (claim 18).
- 2502.20258 (broken telephone): meaning drift accumulates over translation chains (claim 19).

## Surprises

Every LLM study here is empirical and uses surface similarity. None proves contraction for an LLM refinement operator.

## Our reading

- A contraction converges to a fixed point of the operator G, not to the task's answer. The theorems are about G. I found no source that says this in one sentence.
- A 2-cycle is not a fixed point of the paraphrase map; the papers treat it as an attractor, and the periodicity numbers do not separate it from noise.

## Open

- Ortega-Rheinboldt, Kelley, Briggs' tutorial and Walker and Ni (2011) were not opened: no open copy found. The Walker and Ni local theory is only described secondhand in 1810.08455.
- Numbers in Figure 2 of 2603.11228 and the tables of 2502.20258 were not extracted.

## Unopened, promising

- Walker and Ni, SIAM J. Numer. Anal. 2011: no open copy found.
- 2609.28950 and 2612.02735 (global AA convergence): abstracts only.
- 2607.04904 (sketched AA and GMRES equivalence, 2026): search snippet only.
- 2512.10350 (semantic trajectories under iterated prompts): search snippet only.
