# Start here: what we know so far

*24 December 2026. Nine of 15 topics are finished or have a report. The rest wait for look-ups, so some verdicts can still change.*

## Do these now

None of these needs a test.

1. **Make one good model at low effort the default.** On one public index, Opus 5.6 at low effort scores [59 for $1.42 a task, Sonnet 5.6 at high effort 54 for $1.40](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6). If the work can be checked, redo only what fails, at high effort.
2. **On long jobs, hand down the legwork.** Haiku helpers read, search and run tests. The strong model keeps the job and its own tools. Expect [about a third off](../streams/08-strong-brain-cheap-workers/report.md).
3. **Measure your checks.** Nothing gets better than its check. If 5% of wrong work slips through, retry a cheap model two or three times at most. If 15% does, [try it once](../streams/03-repetition-maths-cs/report.md).
4. **Don't write a rule after one failure.** Run the task twice more. If it keeps failing, make one small edit and test it on [14 chosen cases](../streams/02-self-improving-ai/report.md).
5. **Start fewer cloud sessions, and load less in each.** Every topic session here began with about 84,000 tokens, mostly instructions and tool descriptions. On Opus that is [$0.67 before any work](../analysis/Our-own-sums.md). Turn off connectors a scheduled job doesn't use.
6. **Leave automatic shortening at its default, and start fresh for each new job.** In [the one direct test](https://arxiv.org/abs/2612.05657), shortening earlier made Claude Code dearer and less successful. On Haiku, keep every prompt under 100,000 tokens, because the price jumps there.

## One verdict per idea

**Use as planned**

| Idea | In one line | Reports |
|---|---|---|
| H1 Harnesses | Reuse a finished one. Don't build your own. | [01](../streams/01-harnesses/report.md) |
| F3 Claim, quote, place | Add the conditions around the quote. Check separately that it supports the claim. | [05](../streams/05-shrinking-ai-context/report.md), [08](../streams/08-strong-brain-cheap-workers/report.md) |
| F5 Limit the brain by effort | Yes, and no tight output cap. | 05, 08 |
| F8 Search the full record first | Yes. Let code trigger it. | 01, 05, 08 |
| F9 Checks in plain code | Yes, first. Code proves form, not meaning. | 01, [03](../streams/03-repetition-maths-cs/report.md), 08 |
| F10 No tuning while running | Yes. Keep the checker out of the editor's reach. | [02](../streams/02-self-improving-ai/report.md), 03 |
| P1 Small index, skills on demand | Yes, and keep it small. With 202 skills loaded, [success fell by 21%](https://arxiv.org/abs/2605.24050), because the wrong one got picked. | 01, 05 |
| M1 Panels and votes | Stay set aside. Models make the same mistakes: [nine AI judges were worth about two](https://arxiv.org/abs/2605.29800). One better model beats several cheap ones. | 03, [07](../streams/07-several-models/report.md) |
| M2 Cheap draft, strong rewrite | Keep skipping it. The weak draft pulls the strong model down. | 07 |
| M3 Routing | Fixed rules. A trained router did [no better than random mixing](https://arxiv.org/abs/2611.15911). | 07 |
| M4 Step up when a check fails | Yes. The check must catch at least 82% of failures. For bulk sorting, the model's own confidence can do, once measured. | 03, 07, 08 |
| M7 Fixed roles for cheap models | Yes, on thin evidence. | 08 |

**Change**

| Idea | Change it to | Reports |
|---|---|---|
| R1 Recursive improvement | Many small repairs tried, few kept. | 02, 03, [04](../streams/04-other-fields-improve/report.md) |
| C1 Compression | Pick whole passages before the strong model reads them. Don't delete words. | 05 |
| F1 Strong brain, cheap workers | Hand down legwork, not the job. | 08 |
| F4 One long session | One per connected job, shortened in time. Fresh calls for separate jobs. | 05, 08 |
| F6 The brain's diary | One short handoff file. Code keeps the state. | 01, 05, 08 |
| F7 Prose first, format after | A reasoning field before the answer field, in one call. | 05, 08 |
| F11 Strong model as compiler | For recurring jobs only. Repair the rules with the actual cheap worker. | 03, 08 |
| M6 Second model | A strong one from another family. A weak one doesn't help. | 07 |
| P2 Process library | Keep only cards that fix a failure already seen. In two maths studies, a model's own library [gained nothing](https://arxiv.org/abs/2504.03048) once [cost was equal](https://arxiv.org/abs/2507.22069). | 01 |
| P5 Order of checks | Sort by cost ÷ chance of failing. | 03 |
| P6 Promoting a card | A repair: 14 chosen cases, three runs each. A general change: 8 cases, then 20 new ones three times. | 02, 04 |
| P8 How the library improves | One small edit at a time, with reason, result and expiry date. Test removing cards too. | 02, 03, 04 |
| E1 Comparing with few cases | 7 or 8 cases show what is broken, not which is better. Use 15 to 30, three runs each. Halve any gain. | 02, 04, [13](../streams/13-does-it-work-when-to-stop/report.md) |
| E2 When to stop | Write down what the answer needs. Let code stop the search after five useless results in a row. | 13 |
| E3 Tracing a failure | Change one suspected step and replay. Reading the log finds the step in [27 to 32% of long runs](https://arxiv.org/abs/2609.17930). | 13 |

**Test first:** F2 (where the strong model sits), M5 (one review pass).

**Drop:** P7 (mixing frameworks through an index) and Y2 (WHISPER endings). Also D6 (several decision models that agree), for the same reason as panels.

**Waiting for look-ups:** P3, P4, D1 to D5, D7, Y1, Y3 to Y5, N1 to N3.

## What the reports agree on

- **The outside check sets the ceiling.** Reports 02, 03, 04 and 08 each found this on their own.
- **Most ideas fail when tested.** Of those that win, about half the measured gain survives.
- **Context costs more than answers.** In our own Opus topic sessions, carrying context was [82% of the cost](../analysis/Our-own-sums.md) and writing 18%.
- **Help written for weak models can hold strong ones back.** Test a card separately on each.

## Where they disagreed, and how it was settled

- **F1:** one good study found the split much worse, another found it as good at half the cost. In the first, the lead model had no tools and only read reports. In the second it kept its tools.
- **P6:** three reports gave three rules. They answer two different questions: repairing one failure, and improving in general. Each now has its own test.
- **F11:** the "98 times cheaper" result comes from three simple jobs. Elsewhere, written rules needed a round of repair first.

## Corrections to the plan that change a decision

- DeepSeek Flash is no longer the cheapest worker. Haiku 5.5 costs less for fresh reading and for writing.
- Fable is hard to justify as the brain. Opus 5.6 is level with it on that index, for about a tenth of the money.
- 6 of 7 against 5 of 7 doesn't show that the process library helps. It is one case.
- One contrasting case is too few to promote a card. Use ten.
- The formula for ordering checks used the wrong rate. B runs only if A passes.
- "Late fixes cost far more" has no solid data behind it.

## What comes next

1. The remaining look-up and checking jobs (`duet/`). Six of the first twelve are back.
2. Six tests, about $85 at list price ([test plan](Test-plan.md)).
3. The final version of this page.
