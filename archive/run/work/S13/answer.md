# Gap 3: can a model judge how much a request needs?

## 1. Answer

**Only roughly: it sorts tasks somewhat, not well enough to decide alone.** I found no test of current Claude models on ordinary Claude Code requests.

- Don't let "easy" or "I'm sure" skip a check that matters.
- Start at the default effort. Spend more on something observable: a failed test, a mismatched source.
- Look at the material before estimating.
- For the draft instructions, keep "Ask again whenever something surprises you" and maybe add *"Feeling sure is not a check."* (Untested.)

## 2. Evidence

1. **Predicting success is weak.** On 100 hard coding tasks, Claude Opus 4.5 told passes from failures at AUROC 0.64 [0.49–0.78] (0.5 is chance), 37 points overconfident; GPT-5.2-Codex 0.62, Gemini 3 Pro 0.53. Feb 2026. [A]
2. **Working on the task doesn't reliably help.** Same study, a quarter to three quarters through: Claude fell 0.62→0.52, Gemini rose 0.49→0.64. Elsewhere, Claude Sonnet (to 4.5) grew more overconfident along the way; reasoning models (Claude, OpenAI) did no better than others. Dec 2025. [B]
3. **Token estimates rank moderately and run low.** Correlation with real use was 0.43–0.65 for Sonnet 5, Opus 5 and Kimi K3. Raw input estimates averaged 0.22 of actual (four models). Exploring the repository first gave 0.61, against 0.43 from the issue alone, for 13% extra tokens (both corrected on past tasks). Revised Dec 2026. [C]
4. **Looks mislead.** On riddles altered so the plain reading is right, Claude Opus 4.6 scored 30% (98.8% on originals), Haiku 4.5 62%. Thinking was off. No self-estimate was measured. June 2026. [D]
5. **A later check can do far better, on look-ups.** A fresh Haiku caught 97% of 32 wrong Haiku answers and rejected 1% of right ones. This repository's test. [E]
6. **Outside control beat self-knowledge.** External control cut confident failures from 0.60 to 0.14 (5 models); showing models their calibration scores did nothing significant. April 2026, abstract only. [F]

## 3. Against it

- The best token predictor, GPT-6 Astra, reached 0.77, and the models solving most tasks predicted best [C]. Claude's success estimates also improved across generations [B]. Current models may be clearly better.
- Anthropic advises keeping Claude's own per-request choice of how much to think until your tests show too much or little [G]. Cheap, but vendor advice without published accuracy.

## 4. Doubts

- Unknown: how current Claude models judge need in code, writing or planning, and whether any instruction helps.
- Runs vary: even a near-ideal predictor correlates only about 0.8 with a single run [C].
- My judgment: where nothing can test a result, I know of no good signal.

## 5. Elsewhere

- Claude tends to think less as a conversation grows; steer a late, hard turn in the prompt. [G]
- Budgets taken from agents' uncorrected token estimates will be far too low. [C]
- A "cheap signal" for escalating may only track how hard a question looks; test it against that. [H, abstract only]

## Sources

- [A] [Agentic Uncertainty Reveals Agentic Overconfidence](https://arxiv.org/pdf/2602.06948)
- [B] [Do LLMs Know What They Are Capable Of?](https://arxiv.org/pdf/2512.24661)
- [C] [How Do AI Agents Spend Your Money?](https://arxiv.org/pdf/2604.22750)
- [D] [The Riddle Riddle](https://arxiv.org/pdf/2606.27103)
- [E] [Tests 1 and 2](../../../../evidence/results/Tests-1-and-2.md)
- [F] [MIRROR](https://arxiv.org/abs/2604.19809)
- [G] [Adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive)
- [H] [Evaluating Escalation Signals](https://arxiv.org/abs/2610.07354)
