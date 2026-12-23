# Expert iteration: why slow-search-then-teach loops improve, and where they fail

Helper: expert-iteration. Claims: 03-expert-iteration-01 to -17 in claims/expert-iteration.jsonl.

## What exists
- **Exact policy iteration** converges in a finite number of steps when states and actions are finite (Puterman 1994; Bertsekas and Tsitsiklis 1996, as restated in Scherrer arXiv 0711.0694). I did not find a clean monotone-improvement theorem in the sources I opened; the "monotone" wording in the brief comes from standard textbooks I did not open.
- **Approximate policy iteration**: if approximation errors are uniformly bounded, the limsup loss is at most 2γ/(1-γ)² times the sup error (Bertsekas and Tsitsiklis, quoted as Eq. 5 in arXiv 0711.0694). This is the constant the brief asked for, but it is asymptotic and sup-norm, and I read it only through Scherrer's restatement. Munos 2003 was not reachable.
- **Expert Iteration** (1705.08439): the apprentice imitates a tree-search expert, then the expert is improved by search guided by the apprentice. No formal bound is given; the paper says the learning rate depends on the apprentice-expert gap, which "induces an upper bound".
- **Dual Policy Iteration** (1805.10755) gives the formal version: J(π_{n+1}) - J(π_n) ≤ βε/(1-γ)² - (improvement terms). Improvement is guaranteed only when the mismatch β is small.
- **AlphaZero** (1712.01815) trains the net toward visit-count search probabilities. The paper gives Elo curves and match results, not a guarantee.

## What works
- ExIt beat 10,000-iteration MoHex in 75.3% of Hex games, and beat a 100,000-iteration MoHex in 59.3% (1705.08439, Section 6.3). The net-guided search beat plain MCTS 97% of the time (Section 5.1).
- AlphaZero outperformed Stockfish in chess after 4 hours (300k steps) and Elmo in shogi after under 2 hours (1712.01815). These are the authors' own matches.
- Imitation of a search expert avoids the T² compounding error of plain supervised imitation (1011.0686). The DAgger guarantee is linear in T under the condition that a good policy exists in the class.

## What fails or stalls
- **Compounding error**: a classifier with mistake rate ε can make up to T²ε mistakes under its own state distribution (1011.0686, Section 1). The linear fix needs the per-step cost-to-go bound u to be O(1) (forward training, Theorem 2.2).
- **Oscillation**: Bertsekas (2011 survey) reports that TD-style evaluation can cause policy oscillation, but aggregation does not. This is a linear-function-approximation result, not a deep-net one.
- **Narrow data**: AlphaZero's self-play starts from the opening and rarely reaches deep states. Go-Exploit (2302.12359) reports better sample efficiency on Connect Four and 9x9 Go, not full-board Go.
- **Exploitation**: adversarial policies beat KataGo at more than 97% win rate, including at 10^7 visits (2211.00241). Defences trained against the attack did not generalise: fine-tuned cyclic variants beat the defended agent 90% of the time using 26% of its training compute (2406.12843).

## Surprises
- The exploit works even though the adversary loses to amateur players. The "strong" policy is not the same as robust play.
- Defences fail on fresh attacks, which is the same pattern as compounding error: the training distribution is not the one the loop later meets.

## Still open
- **UCT regret**: Kocsis and Szepesvári (2006) was not opened. The PDF returned HTTP 403, and no open copy was found. The "Theorem 6, O(log n) regret" claim is unverified.
- **Munos 2003** (the original API error bound) was not opened.
- **Stall vs cycle**: I found no source that measures a stall in expert iteration on a real game. Our reading: the stall and cycle cases are the oscillation and churn results above, not a demonstrated AlphaZero stall.
- Wording in claims 06, 08, and 09 includes our gloss ("monotone improvement is the mechanism", "stronger policy"). Check against the source text before quoting.

## Promising sources not opened
- Munos 2003, ICML, "Error Bounds for Approximate Policy Iteration".
- Kocsis and Szepesvári 2006, ECML, "Bandit based Monte-Carlo planning".
- Farahmand et al. 2010, "Error Propagation for Approximate Policy and Value Iteration" (NeurIPS; open PDF at proceedings.neurips.cc).
- Scherrer 2014, "Approximate Policy Iteration Schemes: A Comparison" (arXiv 1405.2878).
- Trudeau and Bowling, Go-Exploit (2302.12359) is open; Tseng et al. (2406.12843) is open.
