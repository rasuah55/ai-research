# Start here: what we know so far

*24 December 2026. All 14 topics have a report. Every line in them that cites a source was read a second time against it: of 542 lines, 80% were right as written. The rest are fixed. None of the verdicts below changed.*

## Do these now

None of these needs a test.

**In every request**

1. **Say what you must decide, not what you believe or hope.** A stated wrong belief cost some models [over 40 points of accuracy](https://arxiv.org/abs/2611.05720). Recent large Claude models resisted it, Haiku 4.5 didn't.
2. **Ask for the proof first:** "First write down what would prove the answer. At the end, show that proof." Many agents [report success on failed work](https://arxiv.org/abs/2606.09863).

**In your set-up**

3. **Make one good model at low effort the default.** On one public index, Opus 5.6 at low effort scores [59 for $1.42 a task, Sonnet 5.6 at high effort 54 for $1.40](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6). If the work can be checked, redo only what fails, at high effort.
4. **Switch off skills and connectors you don't use.** Big lists make the model [pick wrong or pick nothing](https://arxiv.org/abs/2605.24050). Every topic session here also began with about 84,000 tokens, [$0.67 on Opus](../analysis/Our-own-sums.md) before any work.
5. **On long jobs, hand down the legwork.** Haiku helpers read, search and run tests. The strong model keeps the job and its own tools. Expect [about a third off](../streams/08-strong-brain-cheap-workers/report.md).
6. **Leave automatic shortening at its default, and start fresh for each new job.** In [the one direct test](https://arxiv.org/abs/2612.05657), shortening earlier made Claude Code dearer and less successful.

**In your processes**

7. **Measure your checks.** Nothing gets better than its check. If 15% of wrong work slips through, [try a cheap model once](../streams/03-repetition-maths-cs/report.md), then step up.
8. **Hide earlier verdicts from a reviewer.** Seeing one [blocked about half the corrections](https://arxiv.org/abs/2608.25869).
9. **Don't write a rule after one failure.** Run the task twice more. If it keeps failing, make one small edit and test it on [14 chosen cases](../streams/02-self-improving-ai/report.md).

## One verdict per idea

**Use as planned**

| Idea | In one line | Reports |
|---|---|---|
| H1 Harnesses | Reuse a finished one. Don't build your own. | [01](../streams/01-harnesses/report.md) |
| F3 Claim, quote, place | Add the conditions around the quote. Check separately that it supports the claim. | [05](../streams/05-shrinking-ai-context/report.md), [06](../streams/06-compression-elsewhere/report.md), [08](../streams/08-strong-brain-cheap-workers/report.md) |
| F5 Limit the brain by effort | Yes, and no tight output cap. | 05, 08 |
| F8 Search the full record first | Yes. Let code trigger it. | 01, 05, 08 |
| F9 Checks in plain code | Yes, first. Code proves form, not meaning. | 01, [03](../streams/03-repetition-maths-cs/report.md), 08 |
| F10 No tuning while running | Yes. Keep the checker out of the editor's reach. | [02](../streams/02-self-improving-ai/report.md), 03 |
| P1 Small index, skills on demand | Yes, and keep it small, with no look-alikes. | 01, 05, [09](../streams/09-skills-choosing-indexing/report.md) |
| D5 Tagging a fixed list | Works at eight to nine in ten. Haiku will do. | [10](../streams/10-decision-models/report.md) |
| Y5 Independent review | Yes. Give the task and evidence, never the verdict. | [11](../streams/11-psychology-sociology/report.md) |
| N3 Obscure primary sources | Follow references both ways. Open what you cite. | [12](../streams/12-finding-what-search-misses/report.md) |
| M1 Panels and votes | Stay set aside. Models make the same mistakes: [nine AI judges were worth about two](https://arxiv.org/abs/2605.29800). | 03, [07](../streams/07-several-models/report.md), 11 |
| M2 Cheap draft, strong rewrite | Keep skipping the draft. A second pass by the strong model helps; the cheap draft's content holds it back. | 07 |
| M3 Routing | Fixed rules. A trained router did [no better than random mixing](https://arxiv.org/abs/2611.15911). | 07 |
| M4 Step up when a check fails | Yes. The check must catch at least 82% of failures. For bulk sorting, the model's own confidence can do, once measured. | 03, 07, 08 |
| M7 Fixed roles for cheap models | Yes, on thin evidence. | 08 |

**Change**

| Idea | Change it to | Reports |
|---|---|---|
| R1 Recursive improvement | Many small repairs tried, few kept. Never "rewrite it better" in a loop. | 02, 03, [04](../streams/04-other-fields-improve/report.md), 06 |
| C1 Compression | Choose and copy. Don't squeeze or rewrite: the first rewrite does the most damage. | 05, 06 |
| F1 Strong brain, cheap workers | Hand down legwork, not the job. | 08 |
| F4 One long session | One per connected job, shortened in time. Fresh calls for separate jobs. | 05, 08 |
| F6 The brain's diary | A log that is only added to, each entry written from the work and not from older entries. Plus one short page of current state. | 01, 05, 06, 08 |
| F7 Prose first, format after | A reasoning field before the answer field, in one call. | 05, 08 |
| F11 Strong model as compiler | For recurring jobs only. Repair the rules with the actual cheap worker. | 03, 08 |
| M6 Second model | A strong one from another family, on the part it does better. A weak one doesn't help. | 07 |
| P2 Process library | Ten cards, not twelve. Then test them against one plain sentence. | 01, [14](../streams/14-proof-before-work/report.md) |
| P3 What the chooser sees | A short card: what, when, when not, one example. | 09 |
| P5 Order of checks | Sort by cost ÷ chance of failing. | 03, 09 |
| P6 Promoting a card | A repair: 14 chosen cases, three runs each. A general change: 8 cases, then 20 new ones three times. | 02, 04, 14 |
| P8 How the library improves | One small edit at a time, with reason, result and expiry date. Test removing cards too. | 02, 03, 04 |
| D4 "Worth reading?" filter | Let it sort the pile and drop only clear misses. Once a month, read the 30 just below the line. If one was worth it, lower the line by 30. | 10 |
| D7 Decision models or older tools | No labels: a decision model or Haiku. About 200 labels: a small trained classifier. | 10 |
| Y3 Telling the AI your intent | The decision and the kind of need, not the belief. | 11 |
| Y4 Conformity | It is real. Pass on evidence, not opinions. | 11 |
| N1 Forums | Leads only, and only for new, fast topics. | 12 |
| N2 Beyond English | When the topic is tied to a place. Let the first results name the language. | 12 |
| E1 Comparing with few cases | 7 or 8 cases show what is broken, not which is better. Use 15 to 30, three runs each. Halve any gain. | 02, 04, [13](../streams/13-does-it-work-when-to-stop/report.md) |
| E2 When to stop | Write down what the answer needs. Let code stop the search after five useless results in a row. | 12, 13 |
| E3 Tracing a failure | Change one suspected step and replay. Reading the log finds the step in [27 to 32% of long runs](https://arxiv.org/abs/2609.17930). | 13, 14 |

**Test first:** F2 (where the strong model sits), M5 (one review pass), D3 (checklist grading).

**Drop:** P4 (several scorers that agree), P7 (nested index of rules), D2 (a decision model to pick skills), D6 (several decision models), Y1 (personas, tips, threats), Y2 (WHISPER endings).

**Settled:** D1. All eight named decision models exist. You don't need one yet.

Common tips from outside, held against all this: [Common advice, checked](../analysis/Common-advice-checked.md).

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
- One contrasting case is too few to promote a card. Use ten, plus four that show the fault. Those are the 14 cases above.
- The formula for ordering checks used the wrong rate. B runs only if A passes.
- "Late fixes cost far more" has no solid data behind it.

## What comes next

The reading is finished. What is left is seven tests, about $100 at list price ([test plan](Test-plan.md)). They start only when the person says so.
