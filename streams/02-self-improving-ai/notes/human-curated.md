# Stream 02, helper human-curated: notes

Question: where do humans curate or steer an improvement loop, and how does that compare with a fully automatic loop, by measurement?

## What exists
- **Human steering of a long autonomous campaign (2611.37759).** One researcher steered a 30-day campaign. Of 302 typed messages, 178 steered the loop, with a median of 10 words. Steering per +0.01 official score rose from about 11.5 messages early to 19.1 at the end (claims 01, 03). The paper does not measure human minutes.
- **Human baseline versus automatic loop with a gate (2611.26912).** Table III: bare model 66.0% ±7.2; human-authored baseline 77.5% ±5.3; automatic Round 2 80.0% ±3.1 (40 test tasks, 5 runs). The 2.5-point gap to the human arm is within the standard deviation. The human arm reports no authoring time (claims 05, 07).
- **Developer-written versus LLM-generated context files (2602.11988).** Developer-committed AGENTS.md beat LLM-generated files by about 7% on average and cost more than 20% more (claim 08). The "+4% over no context" figure circulating in commentary was not found in the paper text (claim 09).
- **Fully automatic search (2408.08435, ADAS).** Meta Agent Search beat hand-designed agents, for example reading-comprehension F1 79.4 against 65.8 (claim 11).
- **Automatic prompt optimisation (2402.08702, PROMST).** With GPT-3.5, WebArena rose from 0.22 with a human-written prompt to 0.39 (claim 15). Human feedback wording had little effect (claim 16).
- **Human-in-the-loop test-time learning (2507.17131, ARIA).** Human experts took about 12 minutes per case; the agent asking for guidance took 0.13 to 0.41 minutes per case (claim 18). Gains grew with query budget, which the authors read as more efficient use of human expertise (claim 19).

## What works, what does not, and when
- Human steering is cheap in messages but its value is in interpretation and rules, not method proposals (claim 02). Rules held after one statement; judgments had to be repeated (claim 03).
- A held-out automatic gate can reject bad rounds (claim 06), so a human need not approve every edit.
- Context files: developer-written ones beat LLM-written ones (claim 08), yet another study finds context strategy does not move correctness (claim 10).
- Verifiers can be unreliable. An LLM judge gave the same score in 9 of 37 settings without error, and a deployed change altered 17% of tasks beyond noise (claim 17). This argues that the human check is needed where the verifier is weak.

## What surprised me
- Almost no paper measures human approval against no approval. The human arms that exist are baselines, not controls.
- Automatic and human arms are often in different papers, on different tasks and models, so comparisons are indirect.

## What is still open
- Human minutes per round, per edit or per message, in any loop. None of the opened sources reports them, apart from the ARIA handling-time figure, which measures a different task.
- A run with the human approval step removed from the same loop.
- The 2608.07555 abstract ("You Don't Need To Stay in The Loop") claims gates reduce false promotions to 0.001 against 0.005 to 0.021. I read only the abstract, so its numbers are not yet claims.

## Promising sources not opened
- https://arxiv.org/abs/2608.07555 (automatic gates, abstract only).
- https://arxiv.org/abs/2609.26457 (recursive self-improvement of research agents, cited 103).
- https://arxiv.org/abs/2607.07663 (bounded self-refinement to autonomous research loops).
- https://www.anthropic.com/engineering and OpenAI harness posts on skill and harness upkeep were not searched in this round.

## Our reading
Humans matter most where the verifier is weak and where rules or interpretations are needed. Where a held-out gate exists, the measured gain from human approval per edit is still unknown.
