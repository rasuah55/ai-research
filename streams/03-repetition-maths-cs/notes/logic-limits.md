# logic-limits (stream 03): exact scope of the self-reference limits

Claims saved as 03-logic-limits-01 to -19 (see claims folder for quotes).

## What exists
- **Kleene's recursion theorem** (SEP, Thm 3.5, Kleene 1938): for total computable f there is an index n with phi_n = phi_{f(n)}. It does not give an extensional fixed point f(n)=n (SEP says so explicitly). The 2026 preprint 2610.21646 states it as "Kleene's Recursion Theorem (Fixed-Point Theorem)" and cites Kleene 1952. The "second" label is the usual textbook name for this index form; I did not find a source that uses it in those words.
- **Rice's theorem** (SEP Thm 3.4, Rice 1953; formal form on Wikipedia): a non-trivial index set (non-empty, not all of N, closed under extensional equivalence) is undecidable. It quantifies over all programs. A decider for one fixed program always exists (hard-coded answer). Syntactic properties are outside it.
- **Gödel's second theorem** (SEP): if F is consistent and contains elementary arithmetic, F does not prove Cons(F). The general form needs extra derivability conditions on the provability predicate.
- **Löb's theorem** (SEP): PA proves Prov(B) -> B only when PA proves B. GL axiom: Box(Box A -> A) -> Box A. Fixed-point theorem (de Jongh, Sambin 1975): self-reference needs only be under the box.
- **Löbian obstacle** (Yudkowsky and Herreshoff draft, 2013): T cannot trust its own proofs in the abstract. The obstacle is for proof-based trust; the draft says it is only partly resolved.

## What works, what does not
- Proof-based trust of a system's successor, in full generality: blocked (Löb; Yudkowsky and Herreshoff).
- Probabilistic trust: the 2013 early draft (Christiano et al.) gives a reflectively consistent probability P that gives probability 1 to each sentence of a consistent T. It is nonconstructive; the naive reflection schema is inconsistent.
- Logical induction (1609.03543): a logical inductor over PA learns to trust PA's consistency for proofs of length f(n) by day n, for any computable f (Thm 4.9.2). This is bounded, probabilistic trust. The paper itself says strong self-trust is impossible in a formal proof setting.
- Verification-gated self-improvement (2610.21646, preprint): no total computable gate is both sound and complete for strict improvement over unbounded programs, Theorem 1. Randomised gates with error at most 1/3 do not escape (Prop 1). Under bounded evaluation and a finite proposal budget, exhaustive checking gives a sound, weakly complete searcher. Prop 2: a chain of updates can raise a bounded proxy while lowering the true score.
- Gödel machine (Schmidhuber): must ignore self-improvements it cannot prove; no full implementation (Wikipedia).

## Surprises
- The bounded regime is where the escape lies, and the same paper shows the proxy gap there. Our reading: a practical workflow is in the bounded regime by construction, so its risk is proxy drift, not impossibility.
- Rice is often cited against checking one program. Our reading: it does not apply to that; it applies to a universal checker.

## Open
- No source found on statistical (sampled, finite-test) evidence for successor trust beyond the logical-induction and probabilistic-reflection results.
- 2610.21646 is an unreviewed 2026 preprint; I did not verify its proofs.
- 2605.27381 (relative computability, Turing jump) was not used; its claims are not checked.
- The Löb-safe logics (2408.09590) were only skimmed from the abstract.

## Promising sources not opened in full
- Fallenstein and Soares, reflective oracles, arXiv 1508.04145 (read only the abstract).
- Christiano et al. Definability of Truth draft, full text (read partly).
- Schmidhuber, Gödel machine, arXiv cs/0309048 (read only the limits section).
- Hutter / Blum-style self-testing programs are for stream 03 base, not this one.
