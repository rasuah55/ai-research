**The question needs a small change.** "How well can the model size up this request?" matters less than "what cheap check shows that this attempt isn't enough?"

## Answer

Models judge this weakly: often better than chance, usually overconfident, and poor at predicting cost. Judging mid-task doesn't reliably help. So the instructions should say:

1. Don't run a separate step to rate difficulty. Start at default effort, with the cheapest model that usually handles that kind of work.
2. Take a quick look at the material before judging. Wording misleads.
3. Trust tests, builds and reproductions over confidence. If there is no check and a mistake is costly, start stronger.
4. When reviewing, hunt for how it fails instead of asking whether it is right.
5. After a failed check, try once more. If the model tried properly with full context and still failed, move up, with a short fresh brief instead of the transcript. If it skipped work, raise effort.
6. Treat overrunning a budget as a reason to reassess, not to restart automatically.

## Evidence

1. **Success (Feb 2026; 100 hard coding tasks):** Claude Opus 4.5 was 37 points overconfident beforehand. It ranked passes above failures 64% of the time (50% is chance; interval 49–78%), and 62%→52% as work progressed. A bug-hunting review beat a plain one (64% vs 55%, not statistically significant). GPT-5.2-Codex and Gemini 3 Pro were also overconfident. [1]
2. **Cost (v4, Dec 2026):** Sonnet 5 and Opus 5, after exploring the repository, predicted only 0.07× and 0.12× of actual input tokens. After correction, correlation was about 0.55. Separately, 4.6% of tasks humans rated under 15 minutes cost more than the average over-an-hour task. [2]
3. **Newer is better (Dec 2025; short Python tasks):** Overconfidence fell from about 36 points (Haiku 3.5) to 10 (Sonnet 4.5), and ranking rose from about 55% to 73% (read from a figure). On multi-step tasks, reasoning models did no better. [3]
4. **Retries (Nov 2026):** Run-to-run chance explained 42% of outcome variation. Sending every failure to a second model added 6.9 points; picking a model per task up front added 0.4. [4]
5. **Switching (Aug 2026):** Haiku 4.5 alone passed 60.7% at $0.40; Opus 4.7 alone 79.2% at $0.72. Handing Haiku's transcript to Opus mid-task gave 69.2% at $1.61. Restarting Opus fresh cost $0.90, including Haiku's spend. [5]

## Against

- Self-prediction has value. In an offline replay, declining predicted over-budget tasks avoided about 31% of cost, and prediction cost Opus 5 only 2.8% of a task. [2]
- A stronger watcher helps: Opus 5 judging Sonnet 4.6 runs scored 70–75%, against 60% for Sonnet judging. Net cost ran from 35% worse to 27% better. [6]
- Cheap-first can pay. With open-weight models and perfect tests it cut compute 16%, near an ideal router's 18%, but took longer. [7]

## Doubts

- I found no self-judgment study of Haiku 4.5 or later, or any 5.5 or 5.6 model, and none testing how effort level changes self-estimates.
- **Cheap-first may barely save with Claude.** From [5], Haiku first and then Opus on failures is about $0.68 against $0.72. This is my rough arithmetic and assumes a perfect check.
- The six instructions are my judgment. "Try once more" and "fresh brief" go beyond what was tested: [4] switched models, and [5] switched at fixed points, not on failure.
- "Raise effort for skipped work" is Anthropic's guidance, not a measured result. [8]
- Nearly all the data is coding benchmarks.

## Elsewhere

- Judge any failure predictor against task difficulty alone: difficulty scored 92%, trajectory readers about 62%. [4]
- Showing models their past record roughly halved one calibration error (0.107→0.062). [9]

## Sources

I opened each and read the relevant sections, not every paper in full.

1. [Agentic Uncertainty Reveals Agentic Overconfidence](https://arxiv.org/pdf/2602.06948)
2. [How Do AI Agents Spend Your Money?](https://arxiv.org/pdf/2604.22750)
3. [Do LLMs Know What They Are Capable Of?](https://arxiv.org/pdf/2512.24661)
4. [Hard Issue, Weak Model, or Bad Run?](https://arxiv.org/pdf/2611.08285)
5. [The Handoff Tax](https://arxiv.org/pdf/2608.24358)
6. [StopLoss](https://arxiv.org/pdf/2610.25525)
7. [Timeout Cascades](https://arxiv.org/pdf/2611.24324)
8. [Claude model and effort level in Claude Code](https://claude.com/blog/claude-model-and-effort-level-in-claude-code)
9. [MarketBench](https://arxiv.org/pdf/2604.23897)
