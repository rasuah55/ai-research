# Compression everywhere else

## In short

- **A rewrite can only lose.** Whatever a note left out, no later rewrite brings back. So keep the full record, and rewrite as rarely as possible.
- **Add notes, don't rewrite them, and write each one from the work itself.** On one test, notes rewritten in place ended at [43% accuracy](https://arxiv.org/abs/2605.12978). Notes only added to got 50% if the writer saw the older notes first, and 70% if it didn't. The raw records got 77%.
- **Short first, detail on demand, works.** A model with short gists that could look up pages scored [86.2%, level with the full text at 85.8%](https://arxiv.org/abs/2402.09727). Gists alone scored 77.5%.
- **What gets lost first is the caveat.** Over half of the abstracts of trials with no clear result [put a favourable spin on it](https://scispace.com/pdf/reporting-and-interpretation-of-randomized-controlled-trials-293878lmqx.pdf). News kept a caveat [46% of the time if the press release had one, 10% if not](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5158314/fullTextXML).
- **A longer report doesn't repair a misreading.** Money spent on a worker that reads correctly beats money spent on more words.

## What this means for the plan

| Idea | Does it hold up? | Verdict | Why |
|---|---|---|---|
| **C1** Compression | As "choose", not as "squeeze" | `change` | Decide what the reader needs, copy that exactly, keep the rest findable. |
| **F3** Worker reports | Yes | `keep` | A fixed form made students' abstracts [more complete](https://link.springer.com/doi/10.1007/s10664-010-9139-3), and hospital handovers too. Whether it prevents errors is less certain, see below. |
| **F6** The brain's notes | Only if added to | `change` | An added-to log, each entry written from the work itself, plus one short page of current state. |
| **P7** Indexed rulesets | One flat level | `drop` the nesting | On a single book a second level [never helped](https://arxiv.org/abs/2607.17598) and sometimes hurt. It won only in some tests with many books, open questions and a weaker set-up. |
| **R1** Self-improvement | Not by rewriting | `change` | Rewriting loops drift to the model's own habits, not to better text. |

## What the theory says, and how far it carries

| Principle | Holds when | For an AI workflow | Prediction to test | Fit |
|---|---|---|---|---|
| [Nothing done to a copy adds information about the original](https://www2.isye.gatech.edu/%7Eyxie77/ece587/Lecture4.pdf) | The writer sees only the copy | A second summary can't fix the first. Go back to the source | A cleaned-up summary never beats searching the record | **Exact** |
| [Noisy view, noisy result](https://arxiv.org/abs/1505.04875): below some error, no length helps | The observer's view is itself faulty | If a worker misread the page, ask for a new reading, not for more words | Doubling report length leaves misreadings unchanged | Loose |
| [Many observers, one decider, limited channel](https://arxiv.org/abs/1408.0573) | They can't compare notes; endless data | See the sums below | Good workers: few and fuller. Poor ones: more and shorter | Loose |
| [What the reader already knows can be left out](https://arxiv.org/abs/2402.07997) | You know how it relates to yours. You needn't see it | Workers never repeat the brief back | Cutting the echo loses no accuracy | Loose |
| [Short now, more later, at no waste](https://isl.stanford.edu/~cover/papers/transIT/0269equi.pdf) | Only for some kinds of data | Answer first, passage behind it, page behind that | Gist plus look-up equals full text. Already seen once | Loose |
| Keep only what bears on the decision ([information bottleneck](https://arxiv.org/abs/physics/0004057)) | You know how the facts and the decision relate | Tell workers the decision | Fewer missed facts when the decision is named | Loose; its use to explain deep learning is [disputed](https://artemyk.github.io/assets/pdf/papers/Saxe%20et%20al_2018_ICLR.pdf) |
| A better model compresses better | Model size isn't counted | A stronger summariser gave [shorter and more accurate](https://arxiv.org/abs/2512.21720) summaries | Haiku loses more facts than Sonnet at equal length | Loose |

The theorems assume endless streams of similar data and known odds. One report on one page is neither. They show the direction, not the amount.

## Our own sums ([code](analysis/relay.py))

**1. How fast do facts die in a relay?**

| Kept at each rewrite | After 2 | After 5 | After 10 |
|---|---|---|---|
| 98% | 96% | 90% | 82% |
| 95% | 90% | 77% | 60% |
| 90% | 81% | 59% | 35% |

Real losses don't come evenly. People passing on a risk message [lost most in the first two steps](https://pmc.ncbi.nlm.nih.gov/articles/PMC4426405), then about a fifth of the rest at each step. Models rewriting one text 100 times kept [34%, with most of the loss in the first 20 rounds](https://arxiv.org/abs/2602.17674). So the table is too hopeful for the first steps and too gloomy for long chains. **The first retelling is the costly one.** Copying by code keeps everything.

**2. Many short reports or a few long ones?** Total length fixed, workers don't confer:

| Workers | Little room | More room |
|---|---|---|
| Good readers | 2 or 3 | about 10 |
| Poor readers, separate mistakes | as many as possible | as many as possible |
| Poor readers, 40% of the mistakes shared | about 5 | about 20, for little gain |

With shared mistakes, poor workers never got below 0.31 on an error scale from 0 to 1. One good worker started at 0.09. **One worker who reads well beats any number who misread together.** *Wrong if* your workers' mistakes are mostly unrelated.

**3. A cheap model that tidies the context every turn costs more than it saves.** Each rewrite breaks the cache. At 60,000 tokens on Opus, a plain cached call costs $0.012. With a Haiku tidier in front it costs $0.024, and it loses details as well.

## What people in other fields found

**Handovers.**
- Hospitals that brought in a fixed handover form with training saw [23% fewer errors](https://www.gov.br/hubrasil/pt-br/atencao-a-saude/vigilancia-em-foco/2014/anexo-vig-foco-no-24-2014.pdf/@@download/file) than before, and all 14 key items were passed on more often.
- A randomised trial of a similar form found [no difference in harm](https://www.medrxiv.org/content/10.1101/2020.09.07.20188672.full.pdf): 60.4 against 60.4.
- So a form makes handovers more complete. That it prevents harm is not proven.
- Copying everything forward is no answer either: [half of all words](https://pmc.ncbi.nlm.nih.gov/articles/PMC9513649/) in one hospital group's notes were copies of earlier notes.

**Summaries.**
- AI summaries of science papers were [4.85 times as likely](https://arxiv.org/abs/2504.00025) as expert ones to overgeneralise. Asking for accuracy made it worse. Claude models didn't show this.
- All 22 models tested passed on spin. Making them [look for the spin first](https://arxiv.org/abs/2502.07963) cut its effect from 3.38 to 1.14.
- AI discharge letters left out [twice as much as doctors' letters](https://pmc.ncbi.nlm.nih.gov/articles/PMC12053800) and read just as well. Reading well is no sign of being complete.
- Assistants answering news questions had [a significant problem in 45% of answers](https://www.mediaguru.cz/media/xfhplvup/report_ebu-mis-bbc.pdf), most often with sources.

**Memory and reading.**
- People hold [about four things at once](https://memory.psych.missouri.edu/assets/doc/articles/2001/cowan-bbs-2001.pdf).
- The gist [outlasts the wording](https://pmc.ncbi.nlm.nih.gov/articles/PMC4815269).
- Learning a topic from a ready AI summary gave [shallower knowledge](https://smtnet.com/library/files/upload/AI%20critical%20thinking%201.pdf) than following links.

**AI agents' notes.**
- Rewriting a whole notebook once shrank it [from 18,282 tokens to 122](https://arxiv.org/abs/2510.04618), and accuracy fell below having no notes.
- After shortening, agents answered [22 to 35% of questions about their earlier work](https://arxiv.org/abs/2611.39334). With the record searchable, 81 to 94%.
- On one benchmark, [a third of the rules against cheating](https://arxiv.org/abs/2610.31778) were gone after the first shortening. Scores hardly moved for the two models with the largest windows, because agents can re-read their files. The model with the smallest window did worse when shortened early. So shortening is mostly safe where the files hold the truth, and unsafe for rules.
- A model trained to overwrite its memory [kept most of its accuracy](https://arxiv.org/abs/2507.02259). You can't train Claude, so that doesn't apply.

**Rewriting loops.** Retold by people, stories drift to [what the tellers expected](https://cocosci.princeton.edu/tom/papers/LabPublications/memorybias.pdf). Models repeatedly paraphrasing [flip between two versions](https://arxiv.org/abs/2502.15208). Asking a model to "improve" its own text over and over is this experiment.

## Decided rules

**Worker reports (F3).** The answer in one line. Then, for each claim: the exact passage, its place, and the conditions. "Not found" is a full answer. Limit the number of items, not the words. No echo of the brief.

**The brain's notes (F6).** Code saves everything to a log that is only added to. Each entry is written from the work just done, not from older entries. One short page holds the current state: goal, decisions and why, done, next, open. Change single lines on that page. Never ask for "an updated version of the notes".

**The index of rules (P7).** One flat list, one line each, full text opened when needed.

**What the person reads.** The decision first. Then at most four points. Each caveat in the same sentence as its claim. A link to the full version. For a subject the person needs to *understand*, go to the source, not to a summary.

## Never summarise

Copy these by code, word for word:

1. Standing rules, limits and approvals. Shortening keeps the goal and drops some of these.
2. Caveats and conditions. Retelling drops them, and the claim then sounds surer. In medical texts, one rewrite by Haiku 4.5 [raised the stated certainty in 20% of cases](https://arxiv.org/abs/2606.07951), five in 40%. In science texts, most of the shift came at the first rewrite.
3. Names, numbers and units. Names and numbers [seldom last more than a few retellings](https://www.qualitative-research.net/index.php/fqs/article/download/2367/3870?inline=1).
4. Quotes that carry a claim, with their place. About [one in six citations](https://peerreviewcongress.org/abstract/quotation-inaccuracy-in-medicine-a-systematic-review-and-meta-analysis/) doesn't match its source.
5. Commands, errors, paths, links and IDs ([report 05](../05-shrinking-ai-context/report.md)).
6. What failed, and why it was given up.

## Open and unverified

- Storage design (logs, snapshots, caches) was in this topic's question list, but the look-ups didn't cover it. The advice to log everything rests on the AI studies above.
- No study joins these theorems to teams of language models with numbers. Our simulation uses bell-curve noise, not text.
- Twenty-nine of 84 findings are marked `reported`, among them both hospital handover results and the risk-message study.
- Writing entries without seeing older ones rests on one test of one model.
- A second reading judged 31 statements: 74% right, 19% overstated, 6% wrong. Every fault it found is fixed here.
