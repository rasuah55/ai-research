**The question is slightly wrong.** Better: *how will a bad result be noticed, and what is the cheapest attempt that check allows?*

## 1. Answer

**Don't divide by default.** Use one session, one subscription and one model: Opus 5.6 at its default, medium. Exceptions:

| Situation | Do |
|---|---|
| Plain question | Answer directly; no plan, helper or reviewer |
| Routine work, or you review each step | Opus low, or Sonnet low/medium if good enough; never Sonnet above medium |
| A script can reject bad work | One Haiku 5.5 try, prompt under 100,000 tokens; on failure, Opus in a fresh session |
| Checked Opus work fails | Rerun at high, then xhigh; avoid max |
| Hunting hidden faults | Opus medium or high, never low |
| Independent parts exceeding one context window | One Sonnet helper per part; Opus combines |
| Interdependent parts | One session |
| Costly mistake, no mechanical check | One review in a fresh session that sees only the result |

- **Planning:** plan inside the same session when work is vague. Don't hand the plan to a weaker model.
- **Strong adviser:** skip it. Claude Code switches its advisor off on 5 January 2027 and recommends one strong model. [14]
- **Start afresh** at each finished unit, after two failed corrections, or once the cache has expired. Otherwise continue.
- **Work lasting weeks:** keep the goal, prohibitions, decisions, dated facts and next step in a file. Load it with a `SessionStart` hook; run the check in a `Stop` hook. Recheck dated facts before relying on them.
- **Subscription:** start with Pro ($20). Max is 5x the price for 5x the usage, Ultra 10x for 10x weekly. With no bulk discount, upgrade only when limits stop you. [1]

## 2. Evidence

"Abstract" means I read only that.

- **Prices** per million tokens, input/output: Opus 5.6 $4/$20, Sonnet 5.6 $2/$10, Haiku 5.5 $0.10/$0.50 (five times more above 100,000-token prompts). [1]
- **Effort:** on Artificial Analysis's index (21 Dec 2026), Opus 5.6 low scores 58.7 at $1.42 per task, medium 58.9 at $1.58, max 64.8 at $11.37. Sonnet 5.6 high scores 54.2 at $1.40. [2, secondary; 3 confirms Opus medium]
- **Escalation:** Opus 5.5, 478 coding tasks, Sept 2026. Low, with failures rerun at high, solved about 97% at $0.17; all at high solved 95.3% at $0.29. [4]
- **Low effort misses things:** 34 points below medium at finding defects (Opus 5.5). [4]
- **Adviser:** Fable 5.1 advising Opus 5.5 added 1.7 points for 2.1 times the cost. [4]
- **Helpers:** on 22 million tokens of code, Opus 5.5 with Sonnet 5.5 helpers scored 0.831 at $139; Opus alone at medium, 0.827 at $200. [4]
- **Equal budgets:** single agents matched or beat groups at multi-step reasoning (Qwen3, DeepSeek-R1-Distill, Gemini 2.5; Apr 2026). [5, abstract] Elsewhere, groups ranged from +81% on divisible work to −70% on sequential planning. [6, abstract]
- **Cooperating coding agents** succeeded 30% less often than one doing both tasks (Jan 2026). [7, abstract]
- **Planning** made stronger models cheaper, barely more accurate (Sept 2026). [8, abstract] A poor plan was worse than none. [9, abstract]
- **Automatic summarising** first dropped about a third of the task's anti-cheating rules (Nov 2026). [10, abstract]
- **Second review:** F1 28.6% in a fresh session, 21.7% in the same one; no significant lead over a single same-session review. [11, abstract]

**My sums** (Opus): returning to a 100,000-token session after its cache expires costs about $0.80 at the one-hour cache price. Rereading 30,000 tokens afresh instead of carrying 200,000 pays off after about 7 requests.

## 3. What I tested

Five real sympy bugs fixed in Nov–Dec 2026, judged by the project's merged tests, which agents never saw. I fixed the decision rules first, but cut arms for budget after two runs. Spend: about $5.60.

| Arm | Solved | Cost |
|---|---|---|
| Opus low | 2 of 5 | $4.08 |
| Haiku medium | same 2 of 5 | $0.40 |
| *Those two bugs only:* Opus low | 2 of 2 | $0.65 |
| Haiku medium | 2 of 2, twice | $0.03 each time |
| Opus plans, Sonnet low works | 2 of 2 | $0.96 |
| Opus plans, Haiku works | 2 of 2 | $0.78 |

- Planning for Sonnet lost by my rule; for Haiku it was undecided. The plan alone cost more than Opus doing the job.
- Haiku first, then Opus on failures, works out at $3.83 against $4.08: undecided. The saving came from easy bugs.
- **Clearest warning:** Haiku on one bug and Opus on another reported success, and the report's examples passed. Hidden tests still failed.

**Can't show:** much beyond five bugs in one library, mostly single runs. Two Opus runs hit my $1.20 cap and one Haiku run hit 15 minutes. Hidden tests may demand unstated details. Fresh versus continued sessions went untested.

## 4. Against it

**Devin Fusion** (Fable 5.1 leading, cheaper SWE-2 working) tied Fable alone at 62, for $7.90 against $12.40 per task, independently measured. [12] But the solo model ran at a higher effort, and SWE-2 was trained for that role. With GPT-6 Astra leading, the pair scored three points lower.

## 5. Doubts

- The best cost evidence is Anthropic's own, mostly on 5.5 models. The 5.6 models are four days old.
- I found no equal-cost comparison over weeks of changing facts. About 30 jobs of three lengths, three runs per arrangement, judged blind, would settle more.
- I found no official weighting of models against limits. A reseller's measurements suggest cache reads barely count, so many fresh or parallel sessions drain limits fastest. Usage counts half until 3 January. [13]
- I found no clear rule on, or benefit from, two subscriptions.
- My judgment: the table's thresholds, skipping Sonnet when escalating, medium as default.

## 6. Elsewhere

- Keep some checks hidden from the worker.
- Compare cost per *accepted* result, not per token.
- Put prohibitions in files or hooks, not only in conversation.
- Retest at every model release.
- Changing effort mid-session keeps the cache on current models; changing model discards it. [14]

## Sources

1. [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing); plans: [claude.com/pricing](https://claude.com/pricing)
2. [Digital Applied, Opus 5.6 and Sonnet 5.6](https://www.digitalapplied.com/blog/claude-opus-5-6-sonnet-5-6-pricing-benchmarks)
3. [Anthropic launch post, 21 Dec 2026](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
4. [Anthropic, Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
5. [Tran and Kiela, 2604.02460](https://arxiv.org/abs/2604.02460)
6. [Kim et al., 2512.08296](https://arxiv.org/abs/2512.08296)
7. [CooperBench, 2601.13295](https://arxiv.org/abs/2601.13295)
8. [Harness design study, 2609.20804](https://arxiv.org/abs/2609.20804)
9. [From Plan to Action, 2604.12147](https://arxiv.org/abs/2604.12147)
10. [Benchmarks Are Surprisingly Compaction-Friendly, 2610.31778](https://arxiv.org/abs/2610.31778)
11. [Cross-Context Review, 2603.12123](https://arxiv.org/abs/2603.12123)
12. [The Batch on Devin Fusion, 25 Sept 2026](https://www.deeplearning.ai/the-batch/one-agent-works-another-directs)
13. [Wokey, measured limits](https://wokey.ai/claude-usage-limits) (sells competing access)
14. Claude Code docs: [caching](https://code.claude.com/docs/en/prompt-caching), [advisor](https://code.claude.com/docs/en/advisor), [hooks](https://code.claude.com/docs/en/hooks), [best practices](https://code.claude.com/docs/en/best-practices)
