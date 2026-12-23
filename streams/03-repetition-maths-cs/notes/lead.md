# Lead notes (working conclusions)

Wave 1: 19 scouts started 23 Dec, about 22:50 UTC. Names: iterative-refinement, fixed-points, noisy-steps, expert-iteration, bandits-racing, boosting-amplification, holdout-reuse, program-checking, checks-in-practice, imperfect-verifier, logic-limits, optimal-search-limits, compile-once, tiered-jit, cegis-loops, library-learning, maths-itself, ordering-selftuning, negative-results.

## From my own simulations (analysis/, results in out_*.txt)
1. Cascade identity: quality gap to strong-only = accept rate x (strong accuracy - precision of accepted answers). So only the precision of what the check lets through matters. Worker 70%, strong 95%, false rejects 10%: false accepts must stay under 11%; worker 50%: under 4.7%. Saves money iff accept rate > (1 + check cost)/price ratio.
2. Retries: harmless if errors are independent, but if tasks are uneven each retry lowers precision (0.90 to 0.86 from 1 to 10 tries).
3. "A win and no loss" (P6) with 7 cases: accepts a useless change 16%, a +10 point change 53%. It gets too strict as the test grows (100 cases: accepts +10 only 13%).
4. Best of 10 equal versions on 7 cases shows 94% when truth is 70%.
5. Patch-the-failing-case loop: 7 or 15 reused cases reach 100% on own test with truth flat (60% to 60.5/61.7%). Caveat: the reused test runs dry and stops the loop; the fresh arm uses far more cases in total.
6. Unchecked revision has end point f/(f+b), whatever the start.
7. Order rule cost/rejection chance: within 1% of best even with overlapping checks; cheapest-first 4 to 6% worse, strictest-first 15 to 33% worse.

## Correction to the plan
Section 9: "A's cost plus (1 minus A's pass rate) times B's cost" is misworded. B runs only if A passes, so it is A's cost plus A's PASS rate times B's cost. Its example (5 against 5.5 minutes) uses the right version. Pure reordering changes cost, never which work gets through.

## Housekeeping
This session's clone came from before the shared history was rewritten, so saves failed until my own commits were replayed on the current branch (nothing of other sessions was touched, old line not pushed).

## Helpers running (wave 1 plus diggers)
- `logic-limits` is back (19 claims). The other 18 wave 1 scouts are still running.
- Three diggers launched on the questions that decide verdicts:
  - `check-error-rates`: real false-accept and false-reject rates of checks; step-up on a failed check against the strong model alone and against confidence (M4, F9).
  - `compile-evidence`: how much of the strong model's quality survives when it writes rules once for a cheap model (F11, P2).
  - `revision-rates`: measured fix and break rates per round, to test the f/(f+b) prediction (R1, M4).
- Next: when most are back, take stock, then 2 to 5 readers on claims that carry verdicts, then draft the report.

## Added step: second reading
- After the skeptic's changes and before finishing: `python3 tools/sample.py report 03`, one `checker` per packet, `score`, fix the lines (protocol step 6).
- Treat scout findings as leads until the source has been read again. The commonest fault is a finding broader than its source: name the model, task and arm in the report.
- Back so far: `logic-limits`, `iterative-refinement`, `tiered-jit`.
