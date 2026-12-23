# Mixed-precision iterative refinement: convergence, accuracy, speed, failure

Helper: iterative-refinement. Claims are in `streams/03-repetition-maths-cs/claims/iterative-refinement.jsonl` (IDs 03-iterative-refinement-01 to -25).

## What exists
- Carson & Higham (2018, SISC 40(2)), three-precision IR, open copy at https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf. Gives the main sufficient conditions (Cor. 3.3, Thm 4.1, Thm 5.1).
- Carson & Higham (2017, SISC 39(6)), GMRES-IR, open copy at https://eprints.maths.manchester.ac.uk/2537/1/.
- Higham & Mary (2022, Acta Numerica 31), survey with the restated theorems, at https://www.cambridge.org/core/services/aop-cambridge-core/content/view/43CA701BA29251B5790C653E66F46197/S0962492922000022a.pdf/mixed-precision-algorithms-in-numerical-linear-algebra.pdf (Theorem 6.1, Theorem 7.2).
- Langou et al. (2006), LAPACK Working Note 175: https://hpcg.icl.utk.edu/files/publications/2006/icl-utk-273-2006.pdf
- Haidar et al. (SC18 / 2020 version): https://eprints.maths.manchester.ac.uk/2664/1/International%20ACM%20Conference.pdf
- HPL-MxP (2025): https://arxiv.org/pdf/2509.19618

## What works, and under which conditions
- Standard LU-IR (factor in u_l, residual in u_r): the survey states convergence is guaranteed when kappa(A) u_l < 1 (claim 09). For half precision that means kappa below about 2000 (fp16) or 300 (bfloat16) (claim 12).
- Three-precision bound: phi_i = 2 min(cond(A), kappa(A) mu_i) u_s + ||E_i||, convergence while phi_i is "sufficiently less than 1" (claim 01, quoted in the survey as Thm 6.1). The limit is about u + 4p cond(A,x) u_r (claim 07). Residual precision sets the limit; solver precision sets the rate (claim 02).
- Two-precision GMRES-IR (Carson & Higham 2017): limiting accuracy of order u while kappa is not much larger than u^-1 (claim 13). Their experiments: order-u error in at most 3 steps on their tested matrices (claim 23).
- Five-precision GMRES-IR (Amestoy et al. 2021): guarantee if kappa^2 u_l^2 (u_g + kappa u_p) is sufficiently less than 1 (claim 16).

## Speed
- Carson & Higham's abstract predicts "up to twice as fast" for half-precision LU, but it is analytic only (claim 05).
- Measured: Langou et al. (2006) state the single/double time ratio is often 2, so the saving is at most about 2 (claim 19); their survey cites up to 8x on Cell (claim 10).
- Haidar et al.: dhgesv-TC about 3x over dgesv on diagonally dominant matrices, dsgesv 1.7x (claim 22); up to 4x on V100 (claim 14). Speed of the whole solve depends on the number of refinement steps.

## Where it fails or stops paying
- Pure fp16 LU-IR: on one matrix class it "converges very slowly and needs more than 400 iterations" (claim 20). The FP16 variant with GMRES needed about 14.
- On a marginal matrix class, Haidar et al. report dhgesv "fails to converge within 400 iterations for most of" the class (claim 21). Performance drops around 200 iterations.
- Langou et al. (2006) on 147 matrices: 96 converged, 15 did not, 18 overflowed on conversion, 18 failed in single LU; the fallback to double LU handled all failures (claim 18).
- HPL-MxP paper: failures show up as "the iterations diverging or permanently stagnating" (claim 25). No count.

## Surprises
- The convergence guarantee is a sufficient condition, and the survey itself says the kappa bounds "are not always sharp" (claim 16 limits). Tests cover only a few matrix classes.
- The cost model in the survey (9/20 example, claim 17) assumes equal cost per iteration, which the survey itself says may fail.

## Still open
- We did not open Amestoy et al. (2021) directly; the GMRES-IR5 claim rests on the survey's restatement.
- We did not read Langou et al.'s Table 2 timings. The 2x claim is the ratio of routine times, not the refinement solve time.
- No source on whether the failure rates hold for modern bf16 or fp8 hardware.

## Promising sources not opened
- Amestoy, Buttari, Higham, L'Excellent, Mary, Vieublé (five-precision GMRES-IR), SIAM J. Matrix Anal. Appl. 2024: https://research.manchester.ac.uk/en/publications/f377b09f-1e32-4247-8494-0c69c7763410
- Oktay & Carson, multistage iterative refinement (2022), cited in the survey.
- Baboulin et al., "Accelerating scientific computations with mixed precision algorithms": https://baes.uc.pt/bitstream/10316/11224/1/Accelerating%20scientific%20computations%20with%20mixed%20precision%20algorithms.pdf
