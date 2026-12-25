# G6: how to divide the work

## 1. Answer

**By default, don't divide.** One good session does the job, and effort is the first dial. Divide by the shape of the *material*, not by "thinking" and "doing". Four exceptions earn their place.

1. **Default: Opus 5.6, medium effort, one session that also plans.** Use low where code can check the result (tests, sums, format) and redo only failures at high. Don't use low for research or fault-finding without such a check [A].
2. **Many separate pieces, each needing full attention:** let code make one call per piece, on Sonnet 5.6 at medium, with the piece in the prompt; the main session judges the results. This holds only if a piece can be judged without the others. With three pieces or fewer, don't bother [T].
3. **Long legwork (from about ten calls) whose output isn't needed later:** one Sonnet helper, which returns exact passages with their place. Use Haiku 5.5 only if code can check its output or misses don't matter.
4. **Start afresh from saved notes** when the task changes, the session passes about 100,000 tokens with 20 or more calls to go, or it has sat idle past its cache time (one hour within a subscription's included use, five minutes otherwise [G]).
5. **After a noticed failure:** a clean session with a stronger setting, given the failure itself, not the whole failed attempt.

**Leave out:** a strong model that only directs, a separate planner model, a standing adviser, panels, and a model as orchestrator (code can do that). Several sessions at once buy time, not quality.

**Subscriptions:** all Claude products count towards the same limits [H], so moving work between sessions or devices frees nothing; a cheaper model or less context does. Another provider's spare room suits independent pieces.

## 2. Evidence

- **Effort first [A]** (vendor's own, "directional", Sept–Nov 2026, mostly Opus 5.5). 478 coding tasks: low 87.4% at $0.11, medium 92.8% at $0.21, high 95.3% at $0.29. Low with failures redone at high: about 97% at $0.17. On research, low lost 13.3 points against medium.
- **Helpers follow the same curve [A].** 134 coding tasks: Opus 5.5 medium alone 72.1% at $4.78; with Haiku helpers 67.9% at $3.27; low alone 63.0% at $1.84.
- **Dividing pays when the job is larger than one context [A].** 22 million tokens: Opus with Sonnet 0.831 at $139; Opus alone 0.827 at $200; Opus with Haiku 0.677 at $47.
- **Independent, coding [B]** (Nov 2026, GPT-5.6 to 6.1; part repeated on Opus 5.5): helpers gained 1 to 5 points at 2.6–3.8 times the cost. At equal cost one agent did as well or better. Chains of fresh sessions led early in all six comparisons, but ended clearly ahead in one.
- **Legwork helper [C]** (Nov 2026, GPT-6.1 with a 27B helper): total cost fell to 38% on long tasks without losing tasks; with Opus 5.5 it fell to 69%, helper not counted. No low-effort rival was tested.
- **Planning scaffold, same model [D]** (Sept 2026, open models): +11.6 points for the weakest; stronger ones got about 30% cheaper but 0.4–2.0 points worse.
- **Published wins fade [E]** (abstract only): 53 of 123 multi-agent wins vanished against a fair baseline.
- **Newest models [F]** (Dec 2026, read through a summarising tool): Opus 5.6 low scored 59 at $1.42 a task; Sonnet 5.6 high 54 at $1.40.

## 3. What I tested

Small faults planted by a script in files of Python's own library; criteria fixed first (`plan.md`). One run each, helpers included in cost. No way gave a false report.

| 10 files, 20 faults | Found | Cost |
|---|---|---|
| Whole, Opus 5.6 low | 18 | $0.89 |
| Whole, Sonnet 5.6 medium | 17 | $0.47 |
| **By file, Sonnet medium** | **20** | **$0.53** |
| By file, Opus low | 20 | $1.00 |
| Opus medium, Sonnet helpers | 20 | $0.84 |
| Opus medium, Haiku helpers | 20 | $0.85 |
| By file, Haiku 5.5 medium | 9 | $0.04 |
| Haiku's list, judged by Opus low | 9 | $0.11 |

With 3 files and 12 faults, Sonnet found all 12 whole ($0.14) and by file ($0.15); Haiku found 8 ($0.01).

- By file with Sonnet met my criterion: two more faults than the best whole-job run, for 60% of its cost.
- Haiku helpers saved nothing: Opus spent $0.82 itself over 25 turns.

**It can't show** small differences (two or three faults may be luck), linked work, or writing. The models may know these files by heart. By-file runs had the text in the prompt; whole-job runs used tools. I skipped whole-job Opus medium to stay near $5: it couldn't find more than 20, and very likely costs more than low.

**Sums** (`sums.py`, assumed sizes, list prices): 20 more calls in a 200,000-token session cost $1.31, or $2.87 with an expired cache; fresh, $0.68. At 50,000 tokens it's even. Ten calls of legwork, followed by 100 others, cost $0.60 in the main session, $0.19 with a Sonnet helper.

## 4. Against it

- My test favours dividing at a size that still fits one context, where the vendor's rule says not to.
- Weak workers under a strong manager reached 62% against 60% for the strong model alone (abstract only [I]).
- On three hard coding tasks, Opus 5.5 with helpers gained 12.6–18.6 points, at 2.6–5.2 times the cost [B].

## 5. Doubts

- Nothing found compares divisions on Opus 5.6 over days or weeks.
- How much each model takes from a subscription isn't published, as far as I found; I used list prices.
- My own judgment: the thresholds of three pieces, ten calls and 100,000 tokens, and carrying results from Opus 5.5 to 5.6.
- "Low, then redo" depends on noticing failures.
- **What would settle it:** ten real jobs of three lengths, each done whole, by piece and with a helper, three times, judged blind.

## 6. Elsewhere

- Coverage fades in long reading: check a list of pieces, not one "read everything".
- Count helpers' spending; a budget that sees only the main session misleads.
- A cheap filter before a strong judge sets the ceiling on what is found.
- A model told to delegate may still do the work itself.

## Sources

Opened, unless marked as abstract only.

- [A] Anthropic, cost and intelligence: https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
- [B] Parallel subagents for coding (read in part): https://arxiv.org/abs/2611.33893
- [C] Delegent: https://arxiv.org/abs/2611.33098
- [D] Harness design: https://arxiv.org/abs/2609.20804
- [E] PACE, abstract only: https://arxiv.org/abs/2611.17610
- [F] Artificial Analysis, Opus 5.6 and Sonnet 5.6: https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6
- [G] Claude Code, prompt caching: https://code.claude.com/docs/en/prompt-caching
- [H] Usage limits: https://support.claude.com/en/articles/11647753
- [I] Manager and worker, abstract only: https://arxiv.org/abs/2603.26458
- Prices used in the sums: https://platform.claude.com/docs/en/about-claude/pricing
- [R] Earlier findings in this repository, used in the lines below: `streams/07-several-models/`, `streams/08-strong-brain-cheap-workers/`
- [T] Own test: `plan.md`, `make.py`, `run.py`, `results.jsonl`, `large-key.json`, `small-key.json`, `sums.py`

