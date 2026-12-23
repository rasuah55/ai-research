# 01 packs: process packs on top of a harness

Claims are in streams/01-harnesses/claims/packs.jsonl (25 claims, all verified against the source text).

## What exists (licence; latest release checked 23 Dec 2026)
- **Superpowers** (obra, MIT): skills library for TDD, debugging, brainstorming, plans, subagent-driven work. Installed per harness. Release date not found (GitHub API blocked here); the CodeMySpec run used v7.1.0.
- **BMAD Method** (bmad-code-org, MIT): specialist agents, phases, shared specs. npm `bmad-method` 7.3.0, published 23 Dec 2026.
- **GitHub Spec Kit** (MIT): spec, plan, tasks, constitution per feature. PyPI `specify-cli` 1.5.1, 15 Dec 2026.
- **OpenSpec** (Fission-AI, MIT): changes folder with delta specs. npm `@fission-ai/openspec` 2.4.2, 21 Dec 2026.
- **GSD** (get-shit-done): the gsd-build repo is archived and redirects to **GSD Core** (open-gsd, MIT). npm `@opengsd/gsd-core` 1.25.0, 12 Dec 2026. The older npm `get-shit-done-cc` last published 16 May 2026, so it may be a different line.
- **SuperClaude** (SuperClaude-Org, MIT): 30 commands, 20 agents, 7 modes, not affiliated with Anthropic. PyPI `superclaude` 4.3.1, 27 Nov 2026. Warning: npm `superclaude` 1.0.3 is a different project.
- **compound-engineering** (Every, MIT): 39 skills, "14 agent hosts". npm `@every-env/compound-plugin` 3.8.3, 18 May 2026.
- **Kiro** (AWS): commercial IDE, not open source (Uvik).

## What works, and what does not
- Uvik (vendor test, 50 Python tickets, one model, claude-sonnet-5): OpenSpec merged 42/50, Spec Kit 40, Kiro 41, BMAD 41, no-spec control 36. Cost per merged ticket: Kiro $2.35, control $2.43, OpenSpec $2.71, Spec Kit $3.33, BMAD $4.23. Specs helped on feature and data-pipeline tickets, not on bug fixes, refactors or tests. Spec writing took about a third of tokens, more than 40% for BMAD. Kiro ran in its own IDE, a harness confound the authors admit.
- Spec Kit Agents (arXiv 2604.05278, the authors' own spec-kit-style pipeline): spec-first full workflow 3.51 vs 3.66 with context hooks on a 1 to 5 LLM judge (p<0.05); completed runs took 24 to 37 min against 14 to 16 min for the direct arm.
- CodeMySpec eval (vendor, sells a competing product): with a plain brief, BMAD passed 2 to 10 of 26 stages at $8.98 to $13.62; Spec Kit 6 to 12 at $2.09 to $4.60; Superpowers 7 at $3.16 to $3.72. With a full spec, every Base CRM run reached 26/26, so cost and time separate the packs, not pass rate.
- RigorBench (arXiv 2606.22678, co-authored by the owner of the planning harness): Superpowers scored 0.41 process vs 0.40 baseline; outcome 0.70 vs 0.64. Authors call their own gain partly by construction.

## Surprises
- No pack has a controlled success or cost result from an independent team. Every measured result above comes from a vendor, the pack's own authors, or a single-author study.
- The evals disagree on token cost of Spec Kit vs OpenSpec; a Medium write-up (not opened, 403) reports 181,040 vs 91,729 tokens, from a search snippet only.

## Still open
- GSD, SuperClaude and compound-engineering: no measured success or cost found.
- Superpowers token claims (12 paired sessions, 14% fewer tokens; 11.8k tokens for subagent-driven development) come from blogs I did not verify.
- Superpowers release date: GitHub API blocked.
- CodeMySpec 0/21 blind Superpowers result came from a page summary, not the table.

## Sources not opened
- https://medium.com/it-chronicles/is-your-safe-choice-burning-your-budget-1cfddf8782e4 (403)
- https://github.com/obra/superpowers/issues/832 (per-skill token sizes)
- https://arxiv.org/abs/2609.09671 (Consort, framework paper, no pack results)
- https://arxiv.org/abs/2612.25996 (Software Engineering 3.0)
