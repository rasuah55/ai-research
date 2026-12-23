# 03. Improvement by repetition in maths and computer science

Plan sections to read (private kit, `plan.md`): Part 2 sections 5, 7C and 9.

## Purpose
The question behind this stream is what has been worked out about methods that improve something step by step, in every field and not only in AI. Your job is the exact principles: what mathematics and computer science have proved or learned about doing something again and getting a better result, and what that says about an AI workflow where a cheap model does work, something checks it, and an expensive model steps in.

## Your questions (idea codes R1, F9, F10, F11, M1, M4, P5, P8)
1. **When does repeating converge, and to what?** Fixed points and contraction; Newton's method; iterative refinement in numerical linear algebra (a cheap low-precision solver plus a precise residual check: work out exactly when this beats a precise solver, since it is the closest old relative of "cheap worker, exact check"); multigrid (fix rough errors at a coarse level); extrapolation; stochastic approximation and step sizes under noise; expectation-maximisation; policy iteration and expert iteration (AlphaZero).
2. **Improving under noisy tests.** Bandits, successive halving and racing, boosting (weak learners made strong, and what weak must mean), the reusable holdout, the Ladder leaderboard, optimisation from noisy comparisons. What do they say when there are 7 to 30 test cases?
3. **Checking is cheaper than doing.** Probability amplification, interactive proofs, program checking and self-correcting programs (Blum and others), certifying algorithms, property-based testing, translation validation. Which AI tasks have a cheap sound check, and what happens to the whole when the check itself is unreliable?
4. **Limits.** Kleene's recursion theorem, Gödel and Löb as they bear on a system trusting its own successor, the Gödel machine, Levin search, no free lunch, Rice's theorem, the data-processing inequality (a loop with no new information cannot gain any). State each exactly, with its conditions, and say what it does and does not forbid.
5. **Systems that build themselves.** Bootstrapped compilers, Futamura projections and partial evaluation (the closest old relative of F11, a strong model working once offline to produce cheap rules), superoptimisation, tiered just-in-time compilers with fallback (the closest relative of model tiers that step up when an assumption breaks), counterexample-guided synthesis, fuzzing with coverage, delta debugging, profile-guided optimisation, self-tuning systems (MAPE-K), library learning by compression.
6. **How mathematics improves itself.** Lakatos on proofs and refutations, lemma libraries and refactoring in Lean's mathlib, AlphaProof and successors, conjecture-and-test loops.

## Start from (then go wider)
2006.08381 DreamCoder; 2211.16605 Stitch; Dwork et al. on the reusable holdout; Blum and Hardt on the Ladder; Schmidhuber's Gödel machine; Blum, Luby and Rubinfeld on self-testing and self-correcting programs; Higham's and Carson's work on mixed-precision iterative refinement; Hyperband and successive halving; Ross and Bagnell on compounding errors in imitation; Aczel, Kocsis-Szepesvári and Anthony et al. as needed for the search-and-improve loop.

## Special outputs
In the report: (a) a principles sheet, one row each: exact statement, conditions, how it breaks, what it says for an AI workflow, a prediction that could be tested; (b) small simulations run in your sandbox where they settle something (for example: cheap worker plus imperfect check plus rescue, as a function of worker accuracy, check error and price ratio; or accept/reject with noisy small tests). Save the code and show the result as a table; (c) a plain verdict on which analogies are exact, which are loose, and which are wrong.
Go to founding papers and good modern reviews, not popular summaries. For theorems, quote the statement and its assumptions from the source.

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science (this one). 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.

