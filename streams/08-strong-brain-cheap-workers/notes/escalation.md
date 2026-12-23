# Escalation triggers: cheap model to strong model (stream 08, helper escalation)

## What exists
- Two papers named in the brief are real. REFLEX (arXiv 2609.26532) and Signed Rescue Routing (arXiv 2609.07786) both exist.
- The "52%" in the brief is not REFLEX's trigger accuracy. It is the BFCL figure "deciding whether to call any function is only 52.0% accurate" (function selection is 98.4%). Claim 08-escalation-01.
- The SRR abstract still has "TBD" placeholders in place of its numbers. I did not find the 5.3% harm figure in the text I read. SRR is a small-to-large cascade on MMLU, HellaSwag and ARC with Qwen3 models, not an agent trigger.
- The planned trigger set is covered by about 12 candidate papers (claims 08-escalation-01 to 22).

## What works, and where
- Learned or latent triggers beat chance and failure-only triggers in some agent settings:
  - LEASH (2610.22280, OSWorld): latent-uncertainty escalation beats random escalation by 6.55 to 11.94 points at matched rates; 73.66% at $0.4117 vs 72.90% for always-on strong model (claim 11).
  - Calibration Is Not Control (2606.21399, ALFWorld): training on intervention value instead of failure cut regret from 0.51 to 0.09. Online on 300 tasks, handoffs fell from 48% to 35% and success rose from 37% to 45% vs failure-triggered routing (claims 15, 16).
  - TACIT-Switch (2608.27911): learned handoff timing solved 159 vs 137 of 274 ALFWorld tasks against a development-selected fixed step, at similar cost (claim 22).
- Test-failure-triggered escalation (2611.38055, Aider Polyglot): escalation after failing tests solved 215 to 222 vs 205 for a fast-only baseline. Single-author preprint, tuned in-sample.

## What does not work, or is unproven
- Confidence can rank well and still not help. In 2611.21651 a verifier reached AUROC 0.990, yet in a 840-episode study it replaced the proposal on none of 60 GSM8K decisions (claim 09). Our reading: ranking quality is not the same as escalation value.
- Failure predictors are weak. On SWE-bench Verified, trajectory predictors reach about 0.62 AUROC vs 0.92 for issue difficulty alone. Per-issue model switching gains nothing on held-out runs (claims 07, 08).
- The SWE-Router value head on partial trajectories gives small, split-dependent gains (SWE-Bench Verified AUROC 0.613 without trajectory vs 0.617 with it) (claim 18).
- Self-escalation by the cheap model is a strong baseline. In REFLEX on tau2, the Flash self-escalation cascade was cheaper and had higher success (0.917 vs 0.850), unresolved statistically (claim 06). On the authors' own benchmark, though, REFLEX beat it 0.95 vs 0.87 (claim 06 table).

## Rescue: continue or restart?
- Rolling back to a checkpoint with failure memory (AgentRewind, 2608.14380) reached 87.8% vs 78.0% for restart with experiences and 62.2% for continuing (claim 21). Removing the environment rewind dropped it to 43.9%.
- RestartSmart (2608.03222) gained +5.2 points at 25% alarm rate vs +0.2 for cold restart (claim 20). Textual summaries of the failed run caused anchoring, so the restart used command replays instead.
- Repair choice matters: greedy replay of the deployed agent loses 0.08 to 0.13 in success gain on ALFWorld (2610.38610, claim 19).

## Still open
- No paper I found directly compares a test or tool-error trigger with a confidence trigger under matched cost. The Stanford CS224R cheap-then-escalate project is not on arXiv.
- Tool-error escalation (as opposed to test failures) was not found in an escalation study.

## Sources not opened
- AgentCollab, self-reflection trigger, https://arxiv.org/abs/2603.26034 (no numbers extracted)
- Atropos, GNN failure predictor with context migration, https://arxiv.org/abs/2604.15075
- Fail-Fast, Restart-Smart, https://arxiv.org/abs/2608.03222 (opened, partial)
- Who Pays for Efficient Inference, https://arxiv.org/abs/2610.23249 (confidence reliability across tasks; likely stream 07)
- Uncertainty-Aware Clarification, https://arxiv.org/abs/2606.03135
- HiL-Bench (asks humans, not models), https://arxiv.org/abs/2604.09408
- Selective Risk Control for LLM Decision Agents (Research Square, not opened)

Caveat: the SWE-Router claim notes a range 0.52 to 0.70 that is derived from the table, not quoted from it.
