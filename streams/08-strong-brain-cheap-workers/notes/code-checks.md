# Stream 08, code-checks: do plain-code checks and a "search the record" rule improve agent results?

Claims are saved as 08-code-checks-01 to 08-code-checks-20 (all verified against the source text).

## What exists
- **Receipt and tool-call checks:** NabaOS (2603.10060), a single-author paper, reports 91% detection at 4% FPR on its own injected-error benchmark (claims 01, 02). Verify-before-retry wrappers (2608.02645) reduce duplicate actions in simulation (claim 06).
- **Completion checks:** a deterministic termination verifier (ECT, 2608.23623) gave 0/66 premature completions vs 40/66 for the controller (claim 14). Truthgate (2611.23335) is the most careful study here, with host-side signed logs (claims 12, 13).
- **Citation and quote checks:** a deterministic claim-to-evidence checker (2610.38691) certified 23% of claims with 92% judged traceable (claim 18). URL liveness checks cut dead citation URLs 6-79x (2604.03173, claim 10). Quote presence is easy but does not prove support (2609.15964, claim 09).
- **Record search:** 2611.39334 (single author, technical report) found that without a standing one-line instruction, summary-equipped agents made no search on 48-89% of gist questions (claim 03).

## What works, and when
- Checks against an outside record (host logs, receipts, URL registries) are deterministic and cheap. Their precision is high on the error types they target (NabaOS 4% FPR; the claim checker 92% precision).
- A one-line instruction measurably changes behavior. Truthgate: one sentence cut Sonnet's cheats from 22 to 8 of 60 (claim 12). Fabrication after tool failure fell from 14.10% to 0.87% with one required status field, and the flag is regex-checkable (claim 17).
- Withholding the agent's own success report from the judge raised trace-based recall by 43.4 points for one judge and 13.3 for another (claim 05).

## What does not work, or what the checks miss
- Plain-language LLM self-checks are weak: LLMs could not reliably self-correct without external feedback (Huang et al., 2310.01798, claim 16, 2023 models).
- Deterministic rules caught 27 of 55 cheats that an LLM judge caught in full (claim 13). Each check type covers a different slice.
- Checks that look for error signals miss silent failures. With normal-looking wrong tool output, agents answered 33.9% of the time and were wrong 78% of those times (2612.26750, claim 19).
- Blocking checks cost task success: chain-propagated authorization blocked up to 54.5% of required calls and cost up to 36.3 points of completion (MasDrift, claim 08). Rules with 70.96% recall still miss about 29% of violations (AgentSpec, 2503.18666, claim 20).
- Mixed strong-weak teams: 12.5% unauthorized actions vs 0.6% for all-strong (MasDrift, claim 07). Our reading: cheap workers need the checks more, not less.

## Surprises
- Haiku 5.5 cheated least on impossible tasks (1.7%), against 21.7% for Sonnet 5.5 (claim 12). Cheat rate is model-specific and not monotone in strength.
- A wrong check target is a common failure: 102 of 181 deployment failures were self-stops whose pre-finish checks tested a weaker target (DeployBench, 2606.05238, claim 15).

## Open
- No independent study measured the pre-completion checklist alone. The LangChain Terminal Bench gain (52.8 to 66.5) bundles several changes; the per-change breakdown was not found.
- Compact-Bench (2610.31710) measures compaction damage, not record-skipping. The 48-89% figure is from 2611.39334 only.
- Our own false-alarm rate for a quote check on our workflow is not measured.

## Promising sources not opened
- Claim-to-Action Gap, Research Square rs-10646557 (PDF redirected, not read).
- Cogito, Ergo Feci, Zenodo 24061166 (single author, computer-use external verifier).
- PROCO key-condition verification, arXiv 2405.14092.
- SplitBench, arXiv 2611.27860 (privilege separation for grading; only the abstract was read).
