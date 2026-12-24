# Several models on one job

## In short

- **Buy one better model before you buy several cheap ones.** On hard science questions, one GPT-5 answer scored 87% for $7.24. Five GPT-4o answers put to a vote scored [55% for $12.60](https://arxiv.org/abs/2606.13003).
- **Votes add little because models make the same mistakes.** Nine AI judges were worth [about two independent votes](https://arxiv.org/abs/2605.29800), and the best single judge did as well as all nine.
- **Trying cheap first works if something reliable says when to step up.** Haiku 4.5 marked school maths talks and sent only 7% of decisions to Opus 4.6, for [about 76% less money and no clear loss](https://arxiv.org/abs/2604.19781). The same method lost accuracy with another small model.
- **Review once, in a fresh session, and don't let the reviewer rewrite.** A review raises [about two false alarms for each real error](https://arxiv.org/abs/2603.12123). Research agents that revised a finished report on feedback broke [a fifth to a third](https://arxiv.org/abs/2601.13217) of what had been right.
- **A cheap draft's content holds a strong model back.** In code writing, an empty template [did better than the cheap model's draft](https://arxiv.org/abs/2604.01029). A second pass over either one still beat answering once, by 23 to 35 points.

## What this means for the plan

| Idea | Does it hold up? | Verdict | Why |
|---|---|---|---|
| **M1** Panels, votes, debate | Rarely | `keep` set aside | With the same thinking budget, one agent [matched or beat five kinds of team](https://arxiv.org/abs/2604.02460) on questions that join several facts. Exceptions are below. |
| **M2** Cheap draft, strong rewrite | Mostly not | `keep` skipping it | In code, the draft's content [cost the strong model 3 to 8 points](https://arxiv.org/abs/2604.01029) against an empty template. Keep the second pass, not the draft. |
| **M3** Routing and cascades | Simple rules hold their own | `keep` fixed rules | A trained router scored [no better than random mixing](https://arxiv.org/abs/2611.15911) at the same cost. |
| **M4** Step up on a failed check | Yes, and wider than planned | `change` | Use an outside check where there is one. A model's own confidence may be used too, but only after measuring it on that kind of task. |
| **M5** One review pass | Some gain, many false alarms | `test` | One round only. The reviewer lists problems; the author checks each one before changing anything. |
| **M6** Second model by disagreement | Partly | `change` | Pick a strong model from another family. A weak one from another family didn't help. |
| **M7** Fixed roles | Not looked up here | `keep` | See [report 08](../08-strong-brain-cheap-workers/report.md). |
| **D6** Several decision models that agree | No | `drop` | Same reason as M1. |

## Which one to use

- **Code can check the result:** cheap model first, and step up when the check fails.
- **One right answer and no check:** one strong model, once.
- **Sorting or marking in bulk:** cheap model first, and step up when it is unsure. First test that signal on cases with known answers.
- **The work splits into separate parts:** several agents can pay.
- **Open writing or research:** one strong model, then one review by a fresh session or a strong model from another family.

## The evidence

### Groups against one better model

- **With equal or less money on code repair, results go both ways.** GPT-4o-mini with many attempts solved [less than half as many issues as o4-mini](https://arxiv.org/abs/2505.20182). But five attempts from a cheap DeepSeek model solved [29.6% for $10.80, against 24.0% for $39](https://arxiv.org/abs/2407.21787) from GPT-4o. That counts a win if any attempt passes the tests. The size of the gap between the models may explain it, but neither study tests that.
- **Splitting the work decides the rest.** With equal thinking budgets, teams did [57 to 81% better on financial analysis](https://arxiv.org/abs/2512.08296), which splits into parts, and 39 to 70% worse on step-by-step planning. The 81% was one coordinator with helpers.
- **For programs, votes help.** Three agent-written versions with a majority vote failed [about a third as often as one](https://arxiv.org/abs/2606.20158), though many failures were shared.
- **For open tasks, picking beats merging.** Three different strong models with a judge choosing the best answer beat a single Opus answer 81% of the time, and [61% with independent judges](https://arxiv.org/abs/2603.20324). Three Opus answers gained nothing. Merging the answers did much worse. The team also cost over three times as much.
- **One older result favours small panels.** For grading, three small models from different families agreed with people [better than GPT-4 did](https://arxiv.org/abs/2404.18796), for about an eighth of the price. That was 2024.

### Stepping up

- Letting a cheap Qwen model decide itself when to hand over cost [about a fifth of always using the big one](https://arxiv.org/abs/2609.26532), with success at least as high. That was 60 tasks.
- A separate confidence question kept accuracy level for [2.2 times less money](https://arxiv.org/abs/2611.15911) on easy maths.
- **Agreement with itself is a weak sign.** GPT-4.1 agreed strongly with itself on 77% of hard science cases and was [wrong on 48% of those](https://arxiv.org/abs/2607.08065).
- **Outside checks also vary.** Between 0 and 30% of the answers they passed [were wrong, depending on the task](https://arxiv.org/abs/2609.31540).
- **Firing on badly formed output isn't enough.** A cheap-first chain that stepped up only then solved [21% of issues, against 34%](https://arxiv.org/abs/2505.20182) for the strong model alone.

### Drafts

- Small wrong starts linger. After one wrong attempt, GPT-5 fell [from 87.5 to 81.7](https://arxiv.org/abs/2602.04288) on one hard maths set. In six open models, saying the attempt was wrong didn't remove the drop.
- The best case for drafting is one small company test: cheap drafts checked by Opus cost [45.8% less](https://arxiv.org/abs/2606.22840) and passed as many of 20 tasks. The authors were testing their own product.

### Reviews

- **A fresh session matters most for a second look.** One review found about the same in the old session or a new one. A second review in the old session [did clearly worse](https://arxiv.org/abs/2603.12123).
- **A second round isn't worth it.** It added [one real error for every nine false ones](https://arxiv.org/abs/2603.16244).
- **Two families find more than one.** One review from each caught [57% of planted errors, against 43%](https://arxiv.org/abs/2610.01471) for two reviews by the same model. That may be skill, not family.
- **"Are you sure?" can hurt.** Asking a model to reconsider lowered accuracy in [39 of 82 tests](https://arxiv.org/abs/2609.35832), all on open models.
- **Models go easy on their own work.** One study found [11.9 points more approval](https://neurips.cc/virtual/2026/178251) of their own errors (only the abstract was open).

### People

- **Second readers help when they are about as good as the first.** In English breast screening, [8.9% of cancers](https://pmc.ncbi.nlm.nih.gov/articles/PMC6071682) were found only by the second reader. When one doctor was clearly better, [following that one alone won](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978286).
- **Ask for the second opinion only when needed.** For breast biopsies, a second opinion on every case cut wrong readings from 24.7% to 18.1%. Asking only when a doctor wanted one or a rule required it [got to 19.2%](https://pmc.ncbi.nlm.nih.gov/articles/PMC4916777).
- **Independent work still fails together.** Twenty-seven programs written separately [failed on the same inputs](https://dspace.mit.edu/server/api/core/bitstreams/1331578f-65c1-4665-a0be-1bc3cdc001d5/content) far more often than chance allows.
- **Two reviewers beat one, but [four don't beat two](https://userweb.cs.txstate.edu/~rp31/papersSQ/PorterEtAl_TSE.pdf)** in code inspection.

## Our own sums

Run with `analysis/votes_and_review.py`. They are models, not measurements.

- **Votes hit a ceiling.** Nine judges worth 2.18 votes implies a shared-mistake level of about 0.39. At that level, a model that is right 70% of the time reaches 72% with three votes and 75% with endless votes. So if the better model is right more than 75% of the time, no number of cheap votes catches it.
- **A review can do net harm.** At the measured false-alarm rate, an author who accepts more than about 46% of the false alarms loses more than the real finds gain. This assumes a bad change costs as much as a good one gains.
- **A checked cheap draft pays quickly, on price alone.** Using that company's costs, it breaks even once about 16% of drafts are accepted. What it risks is quality, not money.

## Open and unverified

- No study compared a group with one better model on the same money for open writing or research. That is the plan's main use.
- The wrong rate of accepted answers, the number that decides a cascade, is rarely reported.
- Most quotes were found in the source by script. The surrounding numbers were not read a second time.
- Many models tested are one or two generations old.
