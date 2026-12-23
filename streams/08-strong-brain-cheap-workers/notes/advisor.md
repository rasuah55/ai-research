# Advisor strategy: scores and costs (stream 08, helper advisor)

## What exists
- Anthropic blog, 9 Apr 2026 (claude.com/blog/the-advisor-strategy): the only source with the headline pairs. Sonnet 4.6 + Opus 4.6 advisor vs Sonnet 4.6 solo on SWE-bench Multilingual: +2.7 points and -11.9% cost per agentic task (5 trials x 300 problems, nine languages). Haiku 4.5 + Opus 4.6 on BrowseComp (1,266 problems, one attempt): 41.2% vs 19.7% solo. Haiku + Opus "trails Sonnet solo by 29% in score but costs 85% less per task". Sonnet + Opus also "improved scores" on BrowseComp and Terminal-Bench 2.0 at lower cost than Sonnet alone; the text gives no absolute figures for those.
- Anthropic docs (platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool.md) and the cost-optimisation page (.../models/optimizing-for-cost-and-intelligence). The docs have moved on to a newer lineup (Sonnet 5.x, Haiku 5.5, Opus 5.x, Fable 5.x). Their numbers are not the blog's numbers.

## Confirmed and corrected
- The 2.7-point and 11.9% figures are confirmed at source, but the blog gives no absolute scores. Sonnet solo used adaptive thinking; the advisor arm had thinking off and a coding prompt, so the comparison is not clean.
- A builder.io explainer says the 11.9% is "less than running Opus solo" and quotes 74.8% vs 72.1%. Neither matches the Anthropic text. Treat it as wrong.
- Tokens per call: "typically 400-700 text tokens" (blog); "400 to 700 text tokens, or 1,400 to 1,800 total including thinking" (docs).
- Caps: the blog example uses max_uses 3 with no recommended value. The docs default is unlimited. Recommended max_tokens 2048 (about 7x less output, near-zero truncation, n=40). 1024 truncates about 10%.
- Caching only for conversations expecting three or more advisor calls.
- The docs say the advisor tool definition adds about 1,000 prompt tokens per request.

## What works and what does not
- Anthropic's own tests: the advisor helps most when the executor consults often. In the docs' coding row (Opus 5.5 executor, Fable 5.1 advisor), the pairing scored +1.7 points at about 2.1x cost, at the edge of noise.
- Against it, the same docs report GPQA Diamond with zero consults on 198 questions (cost +12% to +25%, no gain), and Chartography at -7 points with 1 consult in 300 tasks.
- Haiku nudges: about +7 points for Haiku 4.5 on internal tasks, nothing for Sonnet, slightly worse for Opus. Anthropic's Haiku coding prompt gained about 7.5 points, but cost about 4 points on browse tasks.

## Independent tests
- ETH Zurich, "Ask Your Advisor" (arXiv 2610.13870). Gemini 3 Flash executor, Gemini 3.1 Pro advisor, Magentic-One, SWE-bench Verified-Mini (50 tasks), three seeds. Executor alone 18.0% at $11.48; advisor alone 62.0% at $45.90; Anthropic-style heuristic 41.3% at $21.50; always-consult 34.0% at $21.39; learned policy ARIA 48.0% at $22.09. It is not Anthropic's tool or models, and the heuristic is the authors' reconstruction.
- ADAPT (arXiv 2611.27443, workshop). Out of the box, advisor tools are miscalibrated; Haiku 4.5 gained 51 to 58 on TextWorld with 0.1 asks per episode. Post-training fixes this.
- LEASH (arXiv 2610.22280). Handoff, not advice. A weak agent escalating about 45% of OSWorld tasks: 42.37% to 67.18% at $0.36 per task, vs 59.16% at $0.40 for Sonnet 4.5 always-on.
- No Hacker News thread found in two searches.

## Open
- No independent test of the exact Anthropic tool with Haiku or Sonnet executors on the benchmarks above.
- The blog's "trails Sonnet by 29%" is ambiguous (relative or points).
- Dollar costs per task for the blog pairs are not published in text. A third-party $0.96 vs $1.09 figure was seen only in a search summary.

## Not opened
- dev.to (raxxostudios; harrisonsec cost-curve post); MindStudio pages; TACIT-Switch (arXiv 2608.27911); AgentCollab (arXiv 2603.26034); LangChain switchyard benchmark (langchain.com/blog/switchyard-agent-routing-benchmark).
