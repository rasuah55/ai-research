# Psychology and sociology

> **Evidence only.** What this report used to recommend was judged against a narrower aim, so it has been [withdrawn](../../archive/withdrawn/11.md). The findings and their sources stand.

## In short

- **A stated belief can bend the answer.** A stated wrong belief cost GPT-5.6 models [about 42 points of accuracy](https://arxiv.org/abs/2611.05720). Claude Sonnet 5 and Opus 5 showed no loss. Haiku 4.5 lost 15 points.
- **Earlier verdicts sway a reviewer.** Seeing one [blocked about half the corrections](https://arxiv.org/abs/2608.25869) the reviewer would have made.
- **Peers that all agree pull a model along,** most when it can't check for itself. Telling it to resist [also makes it ignore peers who are right](https://arxiv.org/abs/2608.11247).
- **Personas, tips, threats and flattery don't raise accuracy.**
- **Most group rituals don't transfer.** Independent work, real evidence and one check beat staged debate.

## How to state a request (Y1, Y3)

- **Personas change style, not knowledge.** On small models they [helped tone and format and hurt facts](https://arxiv.org/abs/2603.18507). Use one only when style is the job.
- **Tips and threats** had [no general effect](https://arxiv.org/abs/2508.00614). **Emotion** moved accuracy [only slightly](https://arxiv.org/abs/2604.02236).
- **One-sided questions get one-sided answers.** Asked why something should be banned, AI search tools [often gave only that side](https://arxiv.org/abs/2509.04499).
- **A preference that conflicts with the right method hurts.** All [eight models](https://arxiv.org/abs/2604.24668) did worse on finance questions when a user profile pulled the other way, except Opus 4.5 on one of two tests.
- **People do it too.** We type search terms that [lean toward what we already believe](https://knowledge.uchicago.edu/record/14793/files/leung-urminsky-2025-the-narrow-search-effect-and-how-broadening-search-promotes-belief-updating.pdf). Broader terms changed minds more.

**Rule:** say what you must decide, by when, and what would change your mind. Leave out what you expect. If you must state a belief, add "this may be wrong; look for evidence against it" (our own wording, untested).

## Arranging workers and reviewers (Y4, Y5, M1)

1. **A reviewer gets the task and the evidence, never the earlier verdict.** *Evidence.* In a second round, though, a reviewer that saw the earlier questions and answers [did better than one starting fresh](https://arxiv.org/abs/2603.16244), and both did worse than a single pass. So hide verdicts, share facts.
2. **Reviewers don't read each other before they finish.** Eight AI reviewers who did [became more alike, not more right](https://arxiv.org/abs/2612.05742). *Evidence.*
3. **Workers report evidence, not votes.** A quote can be checked. A count of opinions only adds pressure. *Inference.*
4. **Don't say "experts agree".** Models gave up right answers more when the wrong ones were [said to come from experts](https://arxiv.org/abs/2602.13568). *Evidence.*
5. **Treat a changing answer as a weak one.** Models switched far more when [their own answers were already unsteady](https://arxiv.org/abs/2605.27288). *Evidence.*
6. **If you do use two models, give each the job it does better.** On coding, one mixed pair did [44 points better](https://arxiv.org/abs/2606.20629) than same-model pairs at equal cost, and another did 36 worse. On finance questions mixing made almost no difference. *Evidence, but one good model alone is still the default.*
7. **Judge each worker's output separately.** People slack when work is pooled, and [the effect vanished](http://www.communicationcache.com/uploads/1/0/8/8/10887248/social_loafing-_a_meta-analytic_review_and_theoretical_integration.pdf) when each output could be judged. *Evidence in people, inference for AI.*

## Group methods and their record

| Method | Measured record in people | Use with AI? |
|---|---|---|
| Work alone, then pool | More ideas than [brainstorming together](https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/wintersemester2011-12/seminarthemenfelderdersozialpsychologie/08_diehl_stoebe_productivityloss-brainstorming_jpsp1987.pdf) | Yes, for ideas |
| Delphi (answer alone, see the group, revise) | Beat a plain average [in most studies](https://Www.Gwern.net/doc/statistics/prediction/2001-rowe.pdf) | No. The "see the group" step is what bends AI |
| Real dissent | Made others [think more broadly](https://escholarship.org/content/qt1pz676t7/qt1pz676t7_noSplash_278592b93a175fddc1dd12f9d2ab7c79.pdf). An assigned devil's advocate didn't | Search for counter-evidence instead of acting it out |
| Premortem | [Lowers confidence](https://dlab.sauder.ubc.ca/sjdm/presentations/2020-Poster-Elizabeth-premortem-confidence-brainstorming.pdf); not shown to improve results | Skip |
| Analysis of competing hypotheses | Trained analysts were [no more accurate](https://www.cambridge.org/core/product/1530E9DAE8F42B2E8FC2B5FE374DB50F/core-reader) | Skip the ritual |
| Forecast markets | As good as well-pooled polls. [Picking proven forecasters mattered more](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/Crowd-Prediction-Systems.pdf) | Pick the model that has done well on your tasks |

**Our reading:** these methods work in people because people know different things and make different mistakes. Copies of one model don't. *Wrong if* models from different makers turn out to make mostly different mistakes on your work.

## Don't build on these

- "Accountability makes people less loss averse": [failed to repeat](https://journals.sagepub.com/doi/10.1177/17470218251369493) with nearly twice the sample.
- "Missing blinding always inflates results": a large later study found [no average exaggeration](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7190062/fullTextXML). It is real for [subjective scales](https://www.cmaj.ca/content/185/4/e201.full.pdf).
- Strong classroom expectation effects: real, but [usually small](https://www.Gwern.net/doc/statistics/bias/publication/2005-jussim.pdf).
- "Being rude works better": one [small test on one model](https://arxiv.org/abs/2510.04950). Larger ones [disagree](https://arxiv.org/abs/2512.12812).

## Open and unverified

- Most conformity tests use small open models. Results on current Claude models are few: Opus 5.5 gave up a fact in [9.2% of conversations](https://arxiv.org/abs/2612.02296).
- Nobody we found tested whether stating a *decision* rather than a *belief* keeps the evidence balanced. Test A does.
- Fifteen of 56 findings are marked `reported`.
- A second reading judged 32 statements: 94% right, 6% overstated, none wrong. Every fault it found is fixed here. That packet held no planted mistakes, so we can't say how many it would miss.
