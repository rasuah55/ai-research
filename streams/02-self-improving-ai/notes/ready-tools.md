# Ready-made tools for improving written procedures (helper: ready-tools)

Claims: 02-ready-tools-01 to 30 (streams/02-self-improving-ai/claims/ready-tools.jsonl). Known flaw: claim 03 overstates the README's dependency wording; claim 11's number field lists dates for other packages, but its quote is the TextGrad date.

## What exists and what it needs
- **GEPA / optimize_anything** (pip install gepa; PyPI 0.1.4, 2026-07-15). Any text artifact, an evaluator and an objective (01). Reflection model through LiteLLM, so an API key; frontier model recommended (22). Ships a Claude Code skill (02). Gains with 3 examples; 30 to 300 recommended (21). No dollar figure in docs.
- **gskill** (GEPA): repo-specific skills. Docker, SWE-smith images, OpenAI key; default 600 rollouts on 200 generated tasks (28). Built for code repos, a poor fit here.
- **DSPy** (PyPI 3.5.1, 2026-12-18). "around 10" examples for BootstrapFewShot; 200 or more for MIPROv2 (23); "5 or 10 examples" to start (24). API keys only.
- **OpenEvolve** (PyPI 0.4.1, 2026-11-02). Evaluator-driven code evolution. Documents Claude Code CLI with no API key (16) and a max_budget_usd cap (see 16). Its API estimate: about $0.01 to $0.60 per iteration (12).
- **ShinkaEvolve** (shinka-evolve 0.0.8, 2026-11-13). headless/claude model strings for subscription use, May 2026 (15). max_api_costs is advisory: "Not a hard limit" (15). Four agent skills.
- **LEVI** (levi-evolve 0.1.1, 2026-06-22, MIT, arXiv 2605.09764). Claude Code or Codex subscription at $0 extra; API about $0.05 to $0.10 per quickstart run (17). Author claim: under half GEPA's rollouts on prompt tasks (18).
- **claude-evolve** (third-party Claude Code plugin). No API keys (26). Slow arms take 10 to 30 minutes per call (27). One benchmark.
- **promptfoo** (npm 0.128.0, 2026-12-13, MIT, now part of OpenAI). Claude Agent SDK provider on a local login with apiKeyRequired: false (25). An eval harness, not an optimizer.
- **TextGrad** (PyPI 0.1.8, last 2025-03-26). Needs OpenAI or Anthropic keys; litellm engine "experimental" (10). Looks stale.
- **ACE**: API providers only, default DeepSeek-V3.1 (08). Its own GEPA comparison is "-75.1% rollouts" (09), authors' claim.
- **autoresearch**: one NVIDIA GPU; Claude or Codex session with permissions disabled (04, 05). A SkyPilot scale-up (16 GPUs, 8 hours) put Claude Code API cost at about $9 and GPUs near $260 (19). Not a text tool.
- **EvoSkill** (sentient-agi, Apache 2.0): Claude Code harness, but the README lists ANTHROPIC_API_KEY (13). Dataset of question/answer pairs (14).

## What works, what does not
- Subscription routes are documented for OpenEvolve, ShinkaEvolve, LEVI, claude-evolve and promptfoo. None reports a measured subscription cost per run.
- Decagon (one task, vendor): 20 to 100 examples beat 500; frontier reflection needed (29).
- Effloow (Sept 2026, editorial): GEPA compiled prompts overfit; no verified holdout (30).
- Codeberg issue (not opened): subscription login showed "Not logged in" and graders scored 0. Single report.
- Independent user reports are thin. HN searches show launches with 1 to 8 points and no community complaints. An HN thread on a GEPA + Claude Haiku blog (+20%) had no readable body.

## Maintenance
GitHub API and repo pages were blocked here, so activity dates come from PyPI and npm only. A repo may be active without a release.

## Open
- Billing: a third-party post says Agent SDK usage moves to subscriptions from June 15, 2026. Unverified; the billing stream should check Anthropic's terms.
- RSIHub (arXiv 2610.32253): open-source harness; abstract only, no cost or code link checked.
- Not opened: sakanaai.github.io/ShinkaEvolve docs; EvoSkill arXiv 2603.02766; the gskill blog and CAIS demo.
