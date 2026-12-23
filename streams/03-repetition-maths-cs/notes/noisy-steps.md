# Noisy steps: stochastic approximation and EM (helper noisy-steps)

## What exists
- Robbins-Monro (1951) is available as a Columbia PDF (https://www.columbia.edu/~ww2040/8100F16/RM51.pdf). Its OCR is partial, so the exact 1951 step-size equation is not quoted here.
- Bottou, Curtis and Nocedal (arXiv 1606.04838) restate the conditions and give the clearest open theorems (claims 01-05).
- Polyak and Juditsky (1992, SIAM) and Dempster, Laird and Rubin (1977) were checked only through open copies: DLR (Kentucky PDF) was readable; Polyak-Juditsky returned HTTP 403, so its rate statement is secondhand (only via Mou et al., claim 15).
- Wu (1983) was not openly fetchable; claims rely on Vaida (2005, Statistica Sinica) and Neath/MCEM (arXiv 1206.4768), which restate it.
- Kiefer-Wolfowitz (1952) was not openly fetchable. Its conditions (c_n to 0, sum a_n infinite, sum a_n^2/c_n^2 finite, sum a_n c_n finite) appear only in a search summary, so they are not saved as claims.

## What works, and when
- Diminishing steps with sum a_k = infinity and sum a_k^2 < infinity give convergence for unbiased stochastic gradients (Bottou eq. 4.19, claim 01).
- A fixed step converges only to a neighbourhood whose size grows with the step (Bottou eq. 4.14, claim 02). The bound's limit is alpha*L*M/(2*c*mu).
- Averaging (Polyak-Ruppert) with constant steps gives a CLT, but the covariance has an extra term that scales with the step size (Mou et al., claim 14).
- EM never decreases the likelihood and any limit is a stationary point (DLR; Wu; claims 06, 11).

## What does not work
- Biased measurement: Karimi et al. (arXiv 1902.00629) get E||h||^2 = O(c0 + log n/sqrt n), so the bias c0 remains as a floor for any number of iterations. They also state a matching lower bound (claims 19-21).
- Non-diminishing bias: a 2026 preprint (arXiv 2601.11462) shows iterates reach only a neighbourhood of the equilibrium, under an a.s. boundedness assumption (claim 18).
- EM at local optima: a stationary point can be a local maximum that is not global, or a saddle (claim 07). A 2026 preprint shows fixed-weight Gaussian-mixture EM stuck at a suboptimal local maximum even when components are well separated (claim 10). Freeing the weights lets EM escape in that example (claim 22).

## Surprises
- Bottou's theorem on diminishing steps needs beta > 1/(c mu), and they say this matters for the O(1/k) rate (claim 05).
- The Karimi floor is in gradient-norm terms, not distance to the optimum. Our reading: it does not directly give a distance bound for our process library.

## Open
- Exact 1951 step conditions and Polyak-Juditsky rate are not verified from primary text.
- The Kiefer-Wolfowitz conditions need a primary copy.
- Whether a library edited after each noisy trial matches any of these settings (for example, with a single trial per edit) is our reading only.

## Promising sources not opened
- Polyak and Juditsky 1992, https://doi.org/10.1137/0330046 (403 here)
- Wu 1983, https://doi.org/10.1214/aos/1176346060 (not fetchable)
- Kiefer and Wolfowitz 1952, https://projecteuclid.org/euclid.aoms/1177729392 (not fetchable)
- Delyon and Juditsky 1993 accelerated SA (connection reset here), https://perso.univ-rennes1.fr/bernard.delyon/1993Accelerated.pdf
- Cappe and Moulines 2009 online EM (cited by Karimi et al.)
