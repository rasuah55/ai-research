# Two readings: parallel helpers (2611.33893) and PANINI-DR (2610.15208)

## Parallel subagents on repository building (UIUC, preprint, Nov 2026)

No vendor stake or funding statement found. Main test: Codex, one agent against a main agent allowed (not required) to delegate, GPT-5.6 Sol, 30 random tasks per benchmark.

- A cheaper helper was tried. GPT-5.6 Luna helpers ended below one agent on both benchmarks while costing more; Haiku 4.5 under Opus 5.5 ended below on NL2Repo but not on ProgramBench, where the team was mixed with Opus helpers (read-delegation-01, -02).
- "Equal cost" means cutting finished curves at a spend level. The team never had a budget (-03).
- On GPT-5.6 Sol ProgramBench the helpers mostly tested; few wrote files (-04).
- Bootstrap intervals exist for NL2Repo final scores only. Repeat runs differ by about 7 points (-12).
- Where teams won: hard tasks at much higher cost; one of three long tasks (delta) clearly at equal cost, one tie, one reversal; Opus 5.5 at natural stop and on two long tasks, one run each.
- Fresh sessions started faster than a resumed one but ended close in five of six panels.
- Clock time: faster on NL2Repo, mixed on ProgramBench; Claude Code 2 h team about equal to 4 h single (-05, -06).

Not shown: research or writing; a helper team given an explicit plan by the director; helpers on separate parts with no shared code.

## PANINI-DR (UCLA, preprint, Oct 2026)

Authors build on their own workspace representation (GSW). One backbone (gpt-oss-120b), frozen corpus, fact-finding questions; no writing, no strong planner.

- Ablations use the 150 BrowseComp-Plus test questions. No development set is mentioned (-09). Ablation arms ran once (seed 42); only the headline system ran three times (mean 72.7).
- Plan plus saved state plus revision: +16.7 points [+8.0, +25.3] on reduced harnesses, at 1.38M to 1.78M prompt tokens.
- Verification with citation checks: +16.0 [+8.0, +24.0], but prompt use goes from 0.453M to 1.042M, and the two checks are not separated (-08).
- A final synthesis call is worth much of the headline (-11).
- The vote control is equal only under an estimate that drops cached input (-10).

## Carry-over

Our reading: neither paper tests a strong planner directing cheap workers on research or writing. The coding paper's findings would transfer least where the work splits into independent reads with no shared state (research), where no program exists to probe (writing), or where the director's briefing and review cost is small against the workers' volume. It would transfer where the director redoes or heavily supervises the work: there the director alone cost 1.6 times a single run. PANINI's gains would likely shrink with a strong backbone that already keeps state and checks itself; the coding paper saw that shrinkage across model generations. In writing there are no short checkable sub-answers, which its verifier depends on.
