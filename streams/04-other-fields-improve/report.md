# How other fields improve themselves

> **Evidence only.** What this report used to recommend was judged against a narrower aim, so it has been [withdrawn](../../archive/withdrawn/04.md). The findings and their sources stand.

Factories, hospitals, armies, schools and scientists have tried to improve step by step for a century, and some of them measured whether it worked. This report collects what several fields found independently of each other. Then it turns that into rules for a small library of written procedures that an AI follows.

## In short

- **Most ideas for improvement don't work.** At Google and Bing [only 10 to 20% of experiments give a positive result](https://web-docs.stern.nyu.edu/executive/The%20Surprising%20Power%20of%20Online%20Experiments.pdf). Across Microsoft a third help, a third do nothing and a third harm.
- **Even experts can hardly tell in advance which ones will.** Their forecasts for 53 fitness programmes [didn't match the results and were nine times too hopeful on average](https://www.Gwern.net/doc/statistics/prediction/2021-milkman.pdf).
- **So a win on a small test means little.** If ideas help as rarely as at Google and Bing, then of the rules that win on 8 cases run once, [only 28% are truly good](analysis/what_a_win_means.txt).
- **Expect half of any gain you measure, or less.** When 21 studies from two top journals were repeated, effects were [about 50% of the original size](https://www.nature.com/articles/s41562-018-0399-z.pdf).
- **Don't change anything after one bad result.** On a steady process, correcting after every result [doubles the variance, so the spread grows by about 40%](https://support.minitab.com/en-us/minitab/macro-library/macro-files/educational-macros/funnel/). First check whether the failure repeats.
- **Writing lessons down is easy; using them is the hard part.** Of 28 NASA project managers, 16 had used the agency's lessons database, and [only 6 called it useful](https://oig.nasa.gov/wp-content/uploads/2024/02/IG-12-012.pdf).
- **Rules pile up unless they expire by themselves.** Dutch education law gained [1,815 rules and lost 383](https://pure.rug.nl/ws/files/117135858/mup004.pdf) between 1960 and 2004. When Idaho let its whole rulebook lapse and approved a slimmer one, [about 20% of the pages disappeared](https://link.springer.com/content/pdf/10.1007/s11149-025-09498-5.pdf).
- **The big advantage here is cheap testing.** A hospital can't treat the same patient twice from the same start. An AI can redo the same task as often as you like.

## Laws that several fields found on their own

| Law | Where it was found | Strength | For the library |
|---|---|---|---|
| **1. Most ideas fail, and experts are poor at picking the winners** | Web companies (above). In 70,000 guesses about web tests people were right [59% of the time, against 50% by chance](https://goodui.org/blog/beyond-opinions-about-opinions-real-a-b-test-prediction-rates-from-70-000-guesses/). Education: 141 large trials, [average effect 0.06 standard deviations](https://eprints.whiterose.ac.uk/141754/3/LFI_2019_manuscript_supp.pdf). Fitness: [5 of 52 added features](https://www.Gwern.net/doc/statistics/prediction/2021-milkman.pdf) beat the simpler package. Medicine: 40% of 363 tests of an established practice [reversed it](https://pubmed.ncbi.nlm.nih.gov/?term=10.1016/j.mayocp.2013.05.012). | Strong | A sensible-looking rule is a guess until tested |
| **2. Gains shrink when tested again** | Psychology: [half](https://discovery.dundee.ac.uk/ws/files/7385883/RPP_SCIENCE_2015.pdf). Cancer biology: [85% smaller](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651293/). Government nudges: [8.7 points in journals, 1.4 at scale](https://eml.berkeley.edu/~sdellavi/wp/NudgeToScale2020-07-06.pdf). Trials stopped early [overstate benefits](https://si.biostat.washington.edu/sites/default/files/modules/Bassler.pdf). | Strong | Halve it, and test again later |
| **3. Reacting to noise makes things worse** | Process control: the variance doubles, so the spread grows about 1.4 times. A student experiment: [11 inches became 28](https://peer.asee.org/30605.pdf). Theory: with a cost per change, the best policy is to [act only outside a set band](https://arxiv.org/abs/1912.08337). | Strong for steady processes | One failure isn't a signal |
| **4. Lessons get collected, not used** | Space: only 6 of 28. US Army: problems flagged [about two years earlier, still not fixed](https://govinfo.gov/content/pkg/GAOREPORTS-NSIAD-93-231/html/GAOREPORTS-NSIAD-93-231.htm). UK emergencies: [recommendations made and not acted on](https://jesip.org.uk/uploads/media/Documents%20Products/Pollock_Review_Oct_2013.pdf). Medicine: sending out advice alone worked [13% of the time, active steps 65%](https://pubmed.ncbi.nlm.nih.gov/?term=10.1111/1468-0009.12531). | Strong, mostly descriptive | Put the lesson where the work happens |
| **5. Rules grow; pruning needs a push** | Law (above). US federal rules: [54,834 pages in 1970, 186,644 in 2020](https://uploads.federalregister.gov/uploads/2023/02/23171215/2022_Cfr_Volumes.pdf). Software: a company with 56,000 switches has [1,659 it knows are dead](https://arxiv.org/abs/2610.31351). Psychology: asked to improve something or make it worse, people gave [1,155 ideas that add and 297 that remove](https://psyarxiv.com/4jkvn/download), though this [doesn't show in every task](https://www.nature.com/articles/s41598-024-51549-y.pdf). | Strong | Expiry by default |
| **6. Knowledge goes stale, weak knowledge first** | Guidelines: [half out of date in 5.8 years](https://www.rand.org/pubs/external_publications/EP20010910.html). Heart guidelines: advice resting on opinion was dropped or reversed [about three times as often (in odds)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4346183/) as advice resting on several trials. A car plant lost [3 to 7% of its stock of experience a week](https://s3.amazonaws.com/fieldexperiments-papers2/papers/00463.pdf). | Strong | Weaker evidence, earlier re-test |
| **7. A measure that becomes the target stops measuring** | Schools: gains on Kentucky's own test were [3.6 to 4.1 times those on an independent one](https://www.rand.org/pubs/research_briefs/RB8017.html). AI: pushing a stand-in score too far [lowers the real one](https://arxiv.org/abs/2210.10760). But English waiting-time targets [worked without visible harm](https://www.bristol.ac.uk/media-library/sites/cmpo/migrated/documents/wp205.pdf). | Strong, not universal | Keep one check the library never sees |
| **8. Copying the form isn't using the method** | Of 72 "plan, do, study, act" projects, [3 used all four key features](https://bmchealthservres.biomedcentral.com/track/pdf/10.1186/s12913-019-4482-6). Yet 118 of the 120 projects reviewed reported improvement. Lean in hospitals: [no link to better health outcomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833201/). | Strong | Check that a card is actually followed |

## What works, what doesn't, and when

**When adjusting is right.** Law 3 has a limit. If the process really drifts, leaving it alone is the mistake. In a chemical plant, adjusting held the error to [3.48, against a calculated 8.62 with none](https://www.stat.cmu.edu/technometrics/90-00/vol-34-03/v3403286.pdf). Operators adjusting by hand had managed 4.15 the year before. So the question after a failure is always the same: does it repeat?

**Checklists.** They work on missed steps, less surely on results.
- In a simulated surgical crisis, teams missed [6% of steps with a checklist and 23% without](https://pubmed.ncbi.nlm.nih.gov/?term=10.1056/NEJMsa1204720).
- In eight hospitals deaths fell [from 1.5% to 0.8%](https://pubmed.ncbi.nlm.nih.gov/?term=10.1056/NEJMsa0810119), but there was no comparison group. When all of Ontario had to use the checklist, they went [from 0.71% to 0.65%, within chance](https://pubmed.ncbi.nlm.nih.gov/?term=10.1056/NEJMsa1308261).
- In India, good practice was higher with coaching than without: [73% against 42% after 2 months, 62% against 44% after 12, with no fall in deaths](https://pubmed.ncbi.nlm.nih.gov/?term=10.1056/NEJMoa1701075).

So "the steps were followed" and "the result got better" are two different tests. A card needs the second.

**Looking back after the work.**
- Structured debriefs help: about [25% better performance over 46 samples](https://www.cebma.org/assets/Uploads/Tannenbaum-Cerasoli.pdf). Most had no control group, and all drew on more than one source: team members sharing views, or an outside observer or recording. The study says nothing for looking back alone.
- Analysing the causes of accidents rarely leads to strong fixes. Of the recommendations from 227 hospital analyses, [8% were strong; 72% of the analyses had none](https://eld.bl.uk/catalog/100096623452_0x000001). Typical weak ones: train people, update the policy.
- Judges are swayed by how things ended. Doctors rated identical care as appropriate [31 points less often when the harm was permanent](https://pubmed.ncbi.nlm.nih.gov/2008024/).

**Fixes break things.** In four large operating systems, [15 to 24% of sampled fixes were themselves wrong](https://www.eecg.utoronto.ca/~yuan/papers/incorrect_fix_abstract.html) and reached users.

**Feedback.** Across 292 studies, feedback to health workers improved practice by [a median of 2.7 points](https://www.cochrane.org/evidence/CD000259_audit-and-feedback-effects-professional-practice). It worked best when it compared people with top performers and gave concrete steps. The effect settled early: [the figure barely moved after the first 30 trials](https://pmc.ncbi.nlm.nih.gov/articles/PMC4238192/).

**Warnings wear out.** Clinicians accepted fewer computer alerts [the more they got, above all repeated ones](https://bmcmedinformdecismak.biomedcentral.com/articles/10.1186/s12911-017-0430-8). NASA's cockpit researchers said a clumsy procedure ["will probably be ignored on the line"](https://ntrs.nasa.gov/api/citations/19940029437/downloads/19940029437.pdf).

**Accuracy from several different checks.** Living cells copy DNA with [three checks in a row](https://link.springer.com/content/pdf/10.1007/s00294-018-0820-1.pdf), each catching what the last one missed. Precision engineers do something similar: they compare [three imperfect plates in pairs](https://patents.google.com/patent/US6018990A/en) and work out the error of each. Both need errors that differ from check to check. Both have limits: in one model of the cell's method, [more time or energy didn't always buy accuracy](https://arxiv.org/abs/1703.03398).

**Where skill lives.** In the car plant above, a second shift started [without having to learn again](https://s3.amazonaws.com/fieldexperiments-papers2/papers/00463.pdf). The knowledge sat in the plant, not in the workers. A procedure library is the same bet.

## Famous claims that didn't hold up

| Claim | What we found |
|---|---|
| "70% of change programmes fail" | [No valid evidence behind it](https://strategyu.co/do-70-percent-of-change-initiatives-really-fail) (second-hand account of a 2011 paper) |
| "Being watched makes people work harder" (Hawthorne) | The original data show [little sign of it](https://gwern.net/doc/economics/2011-levitt.pdf) |
| "10,000 hours make an expert" | Practice explained [14% of differences in performance; 1% in professions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7461852/) |
| "Fixing it later costs far more" | In 171 software projects, [no consistent effect](https://arxiv.org/abs/1609.04886) |
| "Failure is the best teacher" | Founders who had failed succeeded [22% of the time, first-timers 21%, those with a past success about 30%](https://gwern.net/doc/economics/2010-gompers.pdf) |
| "Match teaching to learning styles" | [Virtually no evidence](https://digitalcommons.usf.edu/psy_facpub/1765/) in 2008; a 2024 review found [a small average gain, but in only 26% of measures](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1428732/pdf) |
| "Experience cuts costs by a fixed share" | Simply assuming steady yearly falls [often predicts about as well](https://ora.ox.ac.uk/objects/uuid:998827e5-c5c9-460c-97de-c663a641b6eb/files/mcc67d11670d2b193fff9876c30d91bf0) |
| "Root cause analysis prevents repeats" | In a review of 21 studies, [2 could show it to some extent](https://pmc.ncbi.nlm.nih.gov/articles/PMC7768139) |

## Where the comparison breaks

- **Testing is far cheaper here.** Other fields live with untested rules because tests cost years or lives. That excuse is gone.
- **An AI doesn't get bored, resist or play politics.** Much of what sinks programmes in firms doesn't apply. Other things do: distraction by irrelevant rules, limited space, and models that change underneath the rules.
- **The numbers are tiny.** A typical Bing test has [about 20 million users](https://www.Gwern.net/doc/statistics/decision/2019-azevedo.pdf). With 7 to 40 cases only large effects show.
- **Evolution is the wrong picture.** It needs huge numbers of variants and generations. A dozen cards with a few edits a month have neither.
- **Practice alone teaches an AI nothing.** Between sessions it remembers only what someone wrote down.

## Our analysis

**1. What a win is worth.** We took the success rates other fields measured and asked how often a rule that wins its test is truly good (adds 10 points).

| Test | If a third of ideas help | If 15% help |
|---|---|---|
| 8 cases, one run, "came out ahead" | 58% | 28% |
| 8 cases, three runs, clearly ahead | 81% | 52% |
| 20 cases, three runs, clearly ahead | 85% | 58% |
| Screen on 8, then confirm on 20 | 91% | 71% |

The price of screening is that it misses more: it finds 44% of the good ideas instead of 76%. Per good rule found, it still needs about a fifth fewer runs. *Wrong if* most of the edits come from real, repeated failures. Then more than a third may help, and a lighter test will do.

**2. Many light tests or few heavy ones?** One study of Bing argues for many light ones, because [a few rare ideas bring most of the gain](https://www.Gwern.net/doc/statistics/decision/2019-azevedo.pdf). That assumes keeping an idea is free. In a library it isn't: every kept rule takes space and attention. So search widely and lightly for new ways of working, but let a rule into the library only after the heavy test. *Wrong if* unused rules cost nothing, for instance because loading is perfectly targeted.

**3. In two other fields, a fifth to two fifths of untested rules turned out to be dead weight.** Idaho's rulebook lost about 20% of its pages when all of it had to be approved again. In medicine, 40% of the tests of an established practice went against it. *Wrong if* nearly every card was written after a confirmed failure.

**4. Halving is not pessimism.** Repeats in psychology and social science kept about half of the effect, and so did [tuned AI systems on new tasks](../02-self-improving-ai/report.md). Cancer biology and government nudges kept far less, about 15%. The cause is the same everywhere. We notice an idea because it did well, and part of that was luck. *Wrong if* the gain was measured on cases nobody had looked at before.

## Open and unverified

- Almost all this evidence is about people and organisations. The step to AI is our inference, except where an AI study is cited.
- One planned part is missing: what biology says about how much change a system can absorb at once. The helper on it was stopped by a safety filter, and we did not redo it.
- Many medical sources were read as abstracts, not full papers. The Hawthorne, learning-styles and "70%" rows rest on one or two sources each.
- "Expire within a month" and the case numbers are our choices, to be adjusted once the library has its own record.
- We found no field that measured the right size for a rulebook.
