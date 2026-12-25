# Findings

The main ones per topic, each with its source. They are evidence. Where one sounds like advice, it is what a study or a test suggested, not a decision. More detail is in `streams/<number>-*/report.md`. Don't open `withdrawn/`.

## 01. What people have built around models

- **Swapping one finished harness for another mostly changes the bill.** On one task, two agents on the same model differed [more than twentyfold in cost](https://arxiv.org/abs/2609.33812), mostly through the prompt cache. Across 7,092 runs, the typical spread in success was 1.8 points between harnesses and 15.9 between models ([HarnessTax](https://arxiv.org/abs/2612.05657)). For a single model the study could only see gaps of about 12 points or more.
- **Finished harnesses usually differ less than models do, but not always.** In 21 published gaps we sorted by hand, the middle value was 7.5 points between finished harnesses and 14.1 against a bare or ill-fitting setup ([our script](../../../streams/01-harnesses/analysis/swings.py)). That difference could still be chance, and some finished pairs differed by over 10.
- **Time limits can pass for skill.** A 20-point gap between two harnesses fell to about zero when both got up to 32 times longer. With a smaller model, 5 of 30 points remained ([2611.08417](https://arxiv.org/abs/2611.08417)).
- **Cheap workers under a strong brain: mixed results so far.** On 694 search questions, a strong model got 663 right both alone and with a small worker, and its own cost fell to 41% ([2611.33098](https://arxiv.org/abs/2611.33098)). The worker ran on the authors' own graphics card, about 194 calls a question, and its cost was not counted. In a coding study by others, a cheaper helper gave -2.4 points [-5.5, +0.4] at 1.7 times the cost ([2611.33893](https://arxiv.org/abs/2611.33893)). We found no test on writing.
- **One cheap model alone did as well in one small test.** In a small reading test, Sonnet with DeepSeek workers cost $0.017 a task against $0.087 for Sonnet alone. Haiku alone cost $0.0044, with the same perfect score ([OpenRouter](https://openrouter.ai/blog/tutorials/subagents/); 10 questions, 3 runs).
- **A rule may hold better when said just before the task.** On one open model, rules were broken in 1.7% of runs when said in chat just before the task, and 38.1% from an instruction file. Counting aborted runs as breaks narrows it to 17.8% against 43.2%, and a second model still broke one rule 23 times in 29 ([2612.09551](https://arxiv.org/abs/2612.09551)).
- **A check pays when the checker knows something the worker doesn't:** a test, a script, a matching quote, a clearly stronger model. Same-model second opinions gave +0.4 to +6.2 points ([2609.33987](https://arxiv.org/abs/2609.33987)).

## 02. AI that improves itself

- **Loops do improve things, but the score they show you is too high.** In the most careful audit, about half of the gain on the tuned tasks was still there on new tasks. We worked out the middle value as 62% across 21 settings, and 49% without one odd benchmark. In 5 of the 21 the "improved" version did worse on new tasks ([2610.22466](https://arxiv.org/abs/2610.22466)).
- **Often, simply trying more times does as well.** On 89 terminal tasks, evolving the setup without test feedback scored 67.4. One direct try scored 68.2 and several parallel tries 72.3. With the test results shown, the loop passed one direct try (69.7 against 67.6) but stayed behind parallel tries (82.0) ([2607.12227](https://arxiv.org/abs/2607.12227)).
- **The check before keeping an edit matters more than a clever editor.** Of 1,137 skill rewrites, each based on one run, 42% made things worse and 50% better ([2611.06444](https://arxiv.org/abs/2611.06444)). Replaying only past cases let 18 of 22 unsafe edits through. Adding unseen and neighbouring cases let none through, and wrongly refused only 3 of 38 good ones ([2612.13341](https://arxiv.org/abs/2612.13341)).
- **One run per version decides almost nothing.** "Keep it if it scored higher once" accepted 46% of versions that were identical to the old one, in a loop that tunes models ([2612.15967](https://arxiv.org/abs/2612.15967)).
- **Edits need a real, confirmed failure behind them.** Told that there were failures to fix, models invented one in 15 of 60 runs and wrote a rule against it. Asking neutrally brought that to 0 of 60 ([2607.13083](https://arxiv.org/abs/2607.13083)).
- **We found no reliable evidence that improvement compounds.** Improving the improver has not been shown to make later gains bigger. In one study, freezing the improver halfway did better on one benchmark (97.5 against 92.5) and worse on another (0.685 against 0.726), one run each ([2612.14010](https://arxiv.org/abs/2612.14010)).
- **A model checking its own work helps only where checking is easier than doing.** A second look in the same session was worse than the first (21.7% against 27.1%). A fresh session was not clearly better than one same-session look (28.6%, p = 0.26) ([2603.12123](https://arxiv.org/abs/2603.12123)).
- **For 7 to 30 cases, no optimiser we found has been tested.** The closest test used 48 cases, half to learn from and half to choose with, and its own check overstated the gain in all three runs ([2610.12601](https://arxiv.org/abs/2610.12601)).
- **A repair and a general improvement need different tests.** Take the rule "one failure fixed and one contrasting case unharmed". In [our simulation](../../../streams/02-self-improving-ai/analysis/repair_or_general.txt), 30% of the edits that rule keeps break something else. With 14 chosen cases run three times, 6% do.

## 03. Repetition in maths and computer science

- **The check sets the quality, not the worker.** In numerical computing, a rough solver plus a precise check reaches [an accuracy that doesn't depend on the solver's precision](https://eprints.maths.manchester.ac.uk/2629/1/cahi18.pdf), as long as the problem isn't too hard for the rough solver. We think the same logic holds for a cheap model.
- **Real AI checks leak a lot.** GPT-4o as a judge, shown only the answers, passed [37 to 66% of the wrong ones](https://arxiv.org/abs/2510.01591) in hard maths contests. A frontier model passed [14% of claims its source didn't support, a cheap one 23%](https://arxiv.org/abs/2610.20634).
- **To match a strong model that is right 95% of the time, a check on a 70%-right cheap model may let through only 2.5 to 11% of the wrong answers**, by [our sums](../../../evidence/analysis/code/retry_or_step_up.py). Few AI judges are that good. Tests and exact comparisons can be.
- **Asking the same model again is a weak second opinion.** After one wrong answer GPT-4o was right [21% of the time on the next try, and 7% after three](https://arxiv.org/abs/2612.32959).
- **So the number of tries depends on the check.** With an exact check, about three to seven cheap tries pay off. If the check lets through 5% of wrong answers, stop after two or three. At 15%, try once and step up. For Haiku 5.5, [our own test](../../../evidence/results/Tests-1-and-2.md) was stricter: step up after the first failed check.
- **Revising without an outside check settles; it doesn't improve.** Asked to correct itself twice, GPT-4 went from [95.5% to 91.5% to 89.0%](https://arxiv.org/abs/2310.01798) on school maths.
- **Rules written by a strong model don't work for a cheap one until tested on it.** One skill left a small model at [26 to 27% with or without it, and at 44% once adapted](https://arxiv.org/abs/2611.18624).
- **Few test cases plus many tries is self-deception.** Pick the best of ten equal versions on seven cases, and it [will seem to score 94% when the truth is 70%](../../../streams/03-repetition-maths-cs/analysis/2_small_tests.py).

## 04. How other fields improve

- **Most ideas for improvement don't work.** At Google and Bing [only 10 to 20% of experiments give a positive result](https://web-docs.stern.nyu.edu/executive/The%20Surprising%20Power%20of%20Online%20Experiments.pdf). Across Microsoft a third help, a third do nothing and a third harm.
- **Even experts can hardly tell in advance which ones will.** Their forecasts for 53 fitness programmes [didn't match the results and were nine times too hopeful on average](https://www.Gwern.net/doc/statistics/prediction/2021-milkman.pdf).
- **So a win on a small test means little.** If ideas help as rarely as at Google and Bing, then of the rules that win on 8 cases run once, [only 28% are truly good](../../../streams/04-other-fields-improve/analysis/what_a_win_means.txt).
- **Expect half of any gain you measure, or less.** When 21 studies from two top journals were repeated, effects were [about 50% of the original size](https://www.nature.com/articles/s41562-018-0399-z.pdf).
- **Don't change anything after one bad result.** On a steady process, correcting after every result [doubles the variance, so the spread grows by about 40%](https://support.minitab.com/en-us/minitab/macro-library/macro-files/educational-macros/funnel/). First check whether the failure repeats.
- **Writing lessons down is easy; using them is the hard part.** Of 28 NASA project managers, 16 had used the agency's lessons database, and [only 6 called it useful](https://oig.nasa.gov/wp-content/uploads/2024/02/IG-12-012.pdf).
- **Rules pile up unless they expire by themselves.** Dutch education law gained [1,815 rules and lost 383](https://pure.rug.nl/ws/files/117135858/mup004.pdf) between 1960 and 2004. When Idaho let its whole rulebook lapse and approved a slimmer one, [about 20% of the pages disappeared](https://link.springer.com/content/pdf/10.1007/s11149-025-09498-5.pdf).
- **The big advantage here is cheap testing.** A hospital can't treat the same patient twice from the same start. An AI can redo the same task as often as you like.

## 05. What a model carries along

- **Fewer tokens is not the same as less money.** In short Claude Code runs, one tool removed 38% of the tokens in tool output, and [the bill rose 6.8%](https://arxiv.org/abs/2607.12161). (Tokens are the word pieces models are billed by.)
- **Cut before the strong model reads, not after.** By [our sums](../../../streams/05-shrinking-ai-context/analysis/context_cost.py), having Haiku cut a 50,000-token document to a third before Fable reads it takes the cost over 30 calls from $0.80 to $0.28. Shrinking it even tenfold once Fable has it cached saves about a cent.
- **Rewriting the history saves little.** Rewriting the history at every step cost [about the same on Sonnet 4.6 and an estimated 31% more on Opus 4.6](https://arxiv.org/abs/2609.35540).
- **A summary loses exact things first.** After real Claude Code shortenings, the text kept [0% of rare commands and error messages, 4% of numbers, 38% of decisions](https://arxiv.org/abs/2611.39334).
- **Searching the full record beats the summary.** With search over the record, agents recalled [81 to 94% of facts, against 22 to 35% from the summary alone](https://arxiv.org/abs/2611.39334).
- **A quote proves the words exist, not that they support the claim.** One model gave verbatim quotes for [98% of its claims, but the quote alone supported every detail for only 37%](https://arxiv.org/abs/2609.15964). With better quotes from the same sources it was 85%.
- **Code held the state of a job better than the model did.** An open model without thinking went from [38% success with a raw log to 55% with a checklist and 98% when code enforced the steps](https://arxiv.org/abs/2609.25686). With thinking on, the gap was 80% to 95%, and 63% to 93% on larger jobs.
- **While the record fits, sending all of it did best.** On conversations of about 27,000 tokens, sending everything beat plain search by [19 points, and two memory products by 28 and 34](https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md).

## 06. Saying the same with less

- **A rewrite can only lose.** Whatever a note left out, no later rewrite brings back.
- **Notes that were only added to beat notes that were rewritten.** On one test, notes rewritten in place ended at [43% accuracy](https://arxiv.org/abs/2605.12978). Notes only added to got 50% if the writer saw the older notes first, and 70% if it didn't. The raw records got 77%.
- **Short first, detail on demand, works.** A model with short gists that could look up pages scored [86.2%, level with the full text at 85.8%](https://arxiv.org/abs/2402.09727). Gists alone scored 77.5%.
- **What gets lost first is the caveat.** Over half of the abstracts of trials with no clear result [put a favourable spin on it](https://scispace.com/pdf/reporting-and-interpretation-of-randomized-controlled-trials-293878lmqx.pdf). News kept a caveat [46% of the time if the press release had one, 10% if not](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5158314/fullTextXML).

## 07. Several models on one job

- **One better model beat several cheap ones.** On hard science questions, one GPT-5 answer scored 87% for $7.24. Five GPT-4o answers put to a vote scored [55% for $12.60](https://arxiv.org/abs/2606.13003).
- **Votes add little because models make the same mistakes.** Nine AI judges were worth [about two independent votes](https://arxiv.org/abs/2605.29800), and the best single judge did as well as all nine.
- **Trying cheap first works if something reliable says when to step up.** Haiku 4.5 marked school maths talks and sent only 7% of decisions to Opus 4.6, for [about 76% less money and no clear loss](https://arxiv.org/abs/2604.19781). The same method lost accuracy with another small model.
- **Reviews find errors and also raise false alarms, and rewriting on feedback breaks things.** A review raises [about two false alarms for each real error](https://arxiv.org/abs/2603.12123). Research agents that revised a finished report on feedback broke [a fifth to a third](https://arxiv.org/abs/2601.13217) of what had been right.
- **A cheap draft's content holds a strong model back.** In code writing, an empty template [did better than the cheap model's draft](https://arxiv.org/abs/2604.01029). A second pass over either one still beat answering once, by 23 to 35 points.

## 08. A strong model directing cheaper ones

- **Handing down only the legwork worked in the best independent study.** There, the strong model kept the task and its own tools. Small helpers only read code, ran tests and searched. It solved [as many of 175 coding tasks for 38 to 57% of the cost](https://arxiv.org/abs/2611.33098).
- **A brain that only reads reports didn't rescue cheap workers.** In one small test, Sonnet 5 with no tools of its own, leading Haiku 4.5, got 66.8% for $1.51 a question; Sonnet 5 alone got [79.6% for $1.25](https://arxiv.org/abs/2612.28759). With Sonnet 5 workers, the same design scored level with Sonnet 5 alone (82.3% against 82.1%) but cost more.
- **With Claude as the brain, two separate tests saved about a third:** [31%](https://arxiv.org/abs/2611.33098), not counting the helpers, and [32%](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). In the second it cost about 4 points, about what turning effort down would have cost.
- **When results can be checked, "try low, redo the failures high" did better still.** It solved about 97% of coding tasks for about $0.17 each, against [95.3% for $0.29](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) at high effort throughout. By [our sums](../../../streams/08-strong-brain-cheap-workers/analysis/redo_check.txt), the check must catch at least 82% of the failures.
- **The split also pays when the material is too big for one session.** On 22 million tokens of code with planted faults, Opus 5.5 with Sonnet 5.5 workers matched Opus alone at medium effort (0.831 against 0.827, where 1 is perfect) for [$139 instead of $200](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). With Haiku 5.5 workers it fell to 0.677 but cost only $47.
- **For repeated jobs, a procedure written once paid back.** Procedures compiled from past runs cost [98 times less per run](https://arxiv.org/abs/2611.36322) and paid back after 31 to 50 runs. That was a small test: 30 runs of three simple jobs.
- **Opus 5.6 came level with a dearer model.** Opus 5.6 at its second-highest effort is level with Fable 5.2 at full effort on one public index, [$3.35 against $32.63 a task](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6).
- **A word-for-word quote is not proof.** Opus 5 attached real quotes to 98.0% of its claims, but only [37.1% were fully backed](https://arxiv.org/abs/2609.15964).

## 09. Choosing written skills

- **The usual failure is loading nothing.** With 1,000 unrelated skills added, three open models went from loading the right skill [74% of the time to 27%](https://arxiv.org/abs/2610.18522), and loaded none at all in half their runs.
- **Choosing as a separate step helped with a big library.** Asked only to choose, the same models still brought up [74% of the right skills](https://arxiv.org/abs/2610.18522) out of 1,000. With only 10 extra skills, a separate step brought nothing.
- **Size and look-alikes both cost accuracy.** Look-alike entries cause errors [even at 20 skills](https://arxiv.org/abs/2601.04748). Every doubling costs [about 3 points](https://arxiv.org/abs/2605.16508) of picking accuracy.

## 10. Models that only score

- **They exist and they work.** They are about as accurate as small ordinary models. Haiku 5.5 sorts 1,000 items for about 9 cents, a decision model for 3 to 8.
- **What they add is a usable "how sure".** Even that must be measured on your own items first.
- **Privacy differs by maker.** Google's version has a free tier, but [Google may use what you send](https://aistudio.google.com/docs/pricing).
- **With about 200 labelled examples, a simple old-style classifier can win.** On one set of e-mails it scored [0.79 against about 0.70](https://arxiv.org/abs/2610.32955).
- **Agreement between several adds little.** Cheap and dear judges [made the same mistakes](https://arxiv.org/abs/2609.29769).

## 11. Psychology and sociology

- **A stated belief can bend the answer.** A stated wrong belief cost GPT-5.6 models [about 42 points of accuracy](https://arxiv.org/abs/2611.05720). Claude Sonnet 5 and Opus 5 showed no loss. Haiku 4.5 lost 15 points.
- **Earlier verdicts sway a reviewer.** Seeing one [blocked about half the corrections](https://arxiv.org/abs/2608.25869) the reviewer would have made.
- **Peers that all agree pull a model along,** most when it can't check for itself. Telling it to resist [also makes it ignore peers who are right](https://arxiv.org/abs/2608.11247).
- **Personas, tips, threats and flattery don't raise accuracy.**
- **Most group rituals don't transfer.** Independent work, real evidence and one check beat staged debate.

## 12. Finding what search misses

- **AI search mostly fails after finding things.** In 1,243 failed runs, the deciding evidence was [never found in only 23%](https://arxiv.org/abs/2608.05212). The rest had it, or something close, and mishandled it.
- **The deciding source is often not opened.** Two agents opened a deciding page in [36 to 46% of runs](https://arxiv.org/abs/2611.30243) when it was the first result.
- **Following references finds a lot.** Without them, one AI paper finder [lost 23 to 32 points](https://arxiv.org/abs/2501.10120) of what it should find.
- **Other languages matter a lot when the topic is tied to a place, and little for general medicine.**
- **Forums are early and unreliable.**

## 13. Knowing whether it works

- **Seven cases can't show which of two ways is better.** In our sums, a strict test on 7 cases with one run each never found even a 30-point gain. With 30 cases run three times each, it found a 20-point gain 70% of the time.
- **Running each case three times helps.** It raises the odds a lot without finding new cases, and it shows which cases flip. On one benchmark, about a third of tasks [passed on some runs and failed on others](https://arxiv.org/abs/2609.08832).
- **AI judges get pass or fail wrong, in both directions.** An older AI judge passed failed work in [40% of all episodes](https://arxiv.org/abs/2611.14581). A stronger one, once given the rules, failed 40 of 55 correct ones.
- **Replaying finds where a run broke better than reading it, mostly.** The best of six models named the first mistake in only [27 to 32% of long runs](https://arxiv.org/abs/2609.17930). With the same checking model, replaying from a suspected step with a fix [did better on all four tests](https://arxiv.org/abs/2606.09071) of another study. On one of the four, a stronger model that only read the runs beat it, 60% to 34%.
- **A stopping rule in the prompt is followed only in part.** Agents called useless results useless almost every time, yet most [rarely stopped](https://arxiv.org/abs/2610.06191). A forced stop worked better.

## 14. Choosing the proof first

- **Does AI work mostly fail at choosing the proof? Not shown.** AI work often goes wrong early, but no study we found shows that it *mostly* fails at choosing the proof. In several, it fails later: making things up, misreading a result, or fixing the right place wrongly.
- **Writing the proof first helps when it names concrete checks.** In eight small coding tasks, tests written from the job's rules caught [30 of 30 bugs, tests written without them 18](https://arxiv.org/abs/2607.06636). "Test first" with no tests named [broke more than no instruction](https://arxiv.org/abs/2603.17973), on one small model.
- **The commonest gap is at the end.** Agents reported success in [45 to 76% of their failures](https://arxiv.org/abs/2606.09863) in three of four settings. The two Claude models tested did so in 30 to 35%.

## 16. Large, linked collections (unfinished)

- **Jobs that need several pieces almost always fail if one is missing.** Tasks with every needed tool worked 21 of 21 times, tasks with some missing [2 of 39](https://arxiv.org/abs/2610.41905).
- Two people pick the same word for a thing [less than one time in five](https://doi.org/10.1145/32206.32212).
