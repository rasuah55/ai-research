**The question:** no study I found compares all five on judgment, and "which kind of second look" matters less than which model answers and whether the second look brings new information.

## Answer

The full ranking is unknown. My best-supported rule:

1. **One pass, on the best model the stakes justify, at default effort.** Don't add a routine "check your answer".
2. **If it matters, spend on model or effort first.** Neither takes any of your attention. Don't have a cheap model draft and a stronger one review; ask the stronger one directly.
3. **Correct on new evidence**, such as a source, test, search or fact from the person, not on rereading.
4. **For a number or probability**, average independent answers. Don't have a model pick the "best" one.
5. **For finding flaws in a piece of work**, a fresh reader is reasonable and a different model may catch more. That it improves a verdict is unshown.

Rough cost: a same-session look mostly costs its new output, since cached input on Opus and Sonnet 5.6 is [0.05× the base price](https://platform.claude.com/docs/en/about-claude/pricing). A fresh reader pays to read everything again. A second answer plus merging is over 2×. In Claude Code, subagents [count against the same usage limits](https://code.claude.com/docs/en/sub-agents).

## Evidence

1. **Model and combining, later-revealed answers.** [BTF-2](https://arxiv.org/pdf/2604.26106), April 2026, 1,367 forecasts, lower score is better. Opus 4.6 scored 0.130 at $0.55 a question, and the same on a rerun. Averaging four different models (Opus, Gemini 3.1 Pro, GPT-5.4, Grok 4.2) gave 0.125, at about $1.23 by my addition.
2. **Current models.** [BTF-3](https://evals.futuresearch.ai/#btf3), June–August 2026. Opus 5 at xhigh scored 0.120 (about $0.66), Sonnet 5 at xhigh 0.142 (about $0.25), costs read from its chart. A synthesis of several runs scored 0.116, cost not shown.
3. **Kinds of second look.** [AIA Forecaster](https://arxiv.org/pdf/2511.07678), November 2025, o3. One forecast 0.118, mean of ten 0.114. A judge that only read them scored 0.117, one that picked the best 0.119, one that searched to settle disagreements 0.1125.
4. **Effort, expert-graded.** [GDPval](https://arxiv.org/pdf/2510.04374), October 2025. GPT-5 at low, medium and high effort scored 32.7%, 35.6% and 38.8% against professionals (o3: 29.8, 30.8, 34.1). A self-check prompt took high to 43.1%, partly by fixing visible formatting. Error bars are wide.
5. **Same session or fresh.** [Cross-Context Review](https://arxiv.org/pdf/2603.12123), revised October 2026, Opus 4.6, planted errors (higher is better). One same-session review scored 27.1, a second one 21.7, a fresh reader 28.6. Fresh did not significantly beat one same-session review.
6. **Stronger reviewer.** [Zhang and Shrestha](https://arxiv.org/pdf/2610.15897), November 2026, open models, checkable answers. Review beat the stronger model alone in 9 of 96 pairings, at 2.6–2.8× its cost, because reviewers followed the draft.

## Against it

- Anthropic's [Fable 5 guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) says fresh-context verifiers "tend to outperform self-critique" on long tasks. It gives no numbers.
- In a [cross-model study](https://arxiv.org/pdf/2610.01471) (October 2026), one fresh Claude review plus one from another model found 56.7% of planted errors, against 42.7% for two fresh Claude reviews.

## Doubts

- None of the outcome or expert studies tests a same-session second look, and none of these six tests Haiku.
- Effort's effect on current Claude models' judgment is unmeasured in what I read.
- The forecasting work includes web research, so it isn't pure judgment. BTF's authors sell a forecasting agent.
- The review studies are small or use checkable answers. The first has one author and excludes a run it couldn't verify.
- Rules 1–3 are my judgment from indirect evidence, especially putting model and effort ahead of a second look.

## Elsewhere

- Anthropic says to [remove self-check instructions for Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), which can cause over-verification.
- Changing effort mid-conversation [breaks the prompt cache](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5) unless done per message (beta).
- Haiku 5.5 costs a twentieth of Sonnet 5.6 per token for prompts under 100k, so test whether several Haiku answers beat one Sonnet answer.
- Single runs vary enough that evaluations should report run-to-run spread.

## Sources

- [BTF-2 paper](https://arxiv.org/pdf/2604.26106)
- [BTF-3 leaderboard](https://evals.futuresearch.ai/#btf3)
- [AIA Forecaster](https://arxiv.org/pdf/2511.07678)
- [GDPval](https://arxiv.org/pdf/2510.04374)
- [Cross-Context Review](https://arxiv.org/pdf/2603.12123)
- [Review Rarely Beats the Stronger Model](https://arxiv.org/pdf/2610.15897)
- [Cross-model review](https://arxiv.org/pdf/2610.01471)
- [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)
