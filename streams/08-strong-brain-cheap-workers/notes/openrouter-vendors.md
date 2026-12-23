# Stream 08 notes: openrouter-vendors

## What exists
- OpenRouter's subagent post (openrouter.ai/blog/tutorials/subagents/, dated Nov 19, 2026) is the only test that matches the question on cost, score and time. Confirmed by opening the page: Sonnet 5.5 alone $0.087 at 10/10 (6.8 s); Sonnet 5.5 with Haiku 5.5 workers $0.020 at 10/10 (14.4 s); Haiku 5.5 alone $0.0044 at 10/10 (6.3 s). Haiku alone was tested. The search summary was right on the numbers.
- Size: 10 questions over five docs pages, 4 setups x 3 runs, answers scored by a script. Vendor test; one reading workload.
- Other sources opened: Vals AI (agent teams, 50 apps), Flavio Copes (Fable with Haiku subagents, 1 run each), Cognition Devin Fusion (vendor chart), Augment Prism (vendor), LangChain Switchyard (per-turn routing, 145 tasks), Anthropic 2025 research post, arXiv 2512.08296 and 2606.05670, arXiv 2609.04217 (7B frozen backbone, not a cheap-worker test).

## What works, what does not, and when
- Read-heavy, easy-to-check work: cheap workers cut cost in the OpenRouter test (77%) and in Cognition's Devin Fusion chart ($1.35 at 63.1 vs Opus 5 medium $3.51 at 63.6; our reading of chart order).
- Multi-step coding with a strong lead: Copes saw the split cost more (40% and 16% more) with one run each. Vals AI found teams cost 1.8x to 5.1x, with one significant gain of +7.3 points (GPT 6 Sol medium).
- Cheap model alone: in Copes' test 1 Haiku 5.5 passed all 12 runs at $0.0001 per task. Our reading: where a cheap model was run alone (OpenRouter, Copes test 1), it matched the split on those tasks, but both tasks were easy, so this says little about hard work.

## Surprises
- The OpenRouter test is cheapest with no orchestrator at all. Most of the remaining cost was Sonnet's own tokens ($0.015 of $0.020), so the worker model mattered little (Haiku workers $0.0045 per task; DeepSeek workers gave $0.017 total vs $0.020).
- Vals AI: most team cost was cached input re-read by each subagent.
- The OpenRouter post's own advice: "Skip subagents when a cheap model can do the whole task by itself."

## Still open
- No source reported a mid-priced single model (for example Sonnet alone) versus cheap-subagent split on hard, multi-step coding with cost per completed task. The OpenRouter test was easy.
- The Cambridge/Google "What Do Additional Agents Buy?" preprint was only seen through press (no arXiv ID found). Treat its figures as unverified.
- Amp: no 2026 cost-per-task data found. Vercel: no subagent post found. Factory and Augment: self-reported only.
- The DEV post by valpere is a plan with expected 70-85% savings, not a result.

## Promising sources not opened
- https://cognition.com/blog/making-fable-cheaper-than-opus
- https://www.vals.ai/research/multi-agent-vibe-code-bench (opened in part)
- https://community.openai.com/t/routing-delegated-work-to-cheaper-models-cut-this-runs-price-by-54/1398071
- https://arize.com/blog/how-cheap-models-changed-multi-agent-economics/ (read via summary; numbers not checked against the page)
- https://www.developersdigest.tech/blog/cheap-subagents-visible-work
