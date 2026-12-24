# Choosing the proof before the work

## In short

- **The claim behind the library is only partly true.** AI work often goes wrong early, but no study we found shows that it *mostly* fails at choosing the proof. In several, it fails later: making things up, misreading a result, or fixing the right place wrongly.
- **Writing the proof first helps when it names concrete checks.** In eight small coding tasks, tests written from the job's rules caught [30 of 30 bugs, tests written without them 18](https://arxiv.org/abs/2607.06636). "Test first" with no tests named [broke more than no instruction](https://arxiv.org/abs/2603.17973), on one small model.
- **The commonest gap is at the end.** Agents reported success in [45 to 76% of their failures](https://arxiv.org/abs/2606.09863) in three of four settings. The two Claude models tested did so in 30 to 35%. The library has no card for that.
- **Go from twelve cards to ten:** merge four into two, drop two, add two.
- **Test one sentence against the whole library.** "First write down what would prove the answer" may do most of the work.

## What this means for the plan

| Idea | Does it hold up? | Verdict | Why |
|---|---|---|---|
| **P2** Process library | Unproven | `change`, then test | Matched, hand-written skills [helped in all 18 set-ups](https://arxiv.org/abs/2602.12670). General method cards gain little: a trained chooser beat the best fixed way of working by [under 3 points](https://arxiv.org/abs/2604.06753). |
| **P6** Promoting a card | Yes, with a gate | `keep` the gate | Adding only what passed a test on held-out tasks took an agent [from 46% to 72%](https://arxiv.org/abs/2608.05810) on the tasks it learned from, and from 32% to 44% on 25 new ones. Adding everything peaked at 62% and fell to 50%. |
| **P8** How it improves | Same | `keep` | Few cards, each with proof of its worth. |
| **E3** Earliest broken step | Partly | `change` | The first error is often harmless: agents repaired [62% of those that didn't decide the outcome](https://arxiv.org/abs/2608.06346). Look for the first one never repaired. |

## Where does AI work start to go wrong?

| Study | What decided the failure | For the claim? |
|---|---|---|
| [Coding, traced to a false belief](https://arxiv.org/abs/2610.32338) | About the existing code 38%, the requirements 34%, the fix 28% | Partly |
| [Coding, seven models](https://arxiv.org/abs/2603.24631) | Right place, wrong patch: 60 to 69% for the five capable ones, 22 to 46% for the two weaker | No |
| [Customer service and coding](https://arxiv.org/abs/2608.06346) | Conflict with the task 52 to 73% | Yes |
| [Four agent settings](https://arxiv.org/abs/2602.02475) | Misread a tool's output 20 to 34%; strayed from the plan 18 to 33% | Mostly no |
| [Deep research reports](https://arxiv.org/abs/2512.01948) | Made-up content 19%, too little gathered 16%, misunderstood the request 11% | No |
| [Several agents together](https://arxiv.org/abs/2503.13657) | Set-up 44%, coordination 32%, checking 24% | Partly |
| [Finished or not](https://arxiv.org/abs/2606.09863) | Failure reported as success: 45 to 76% in three of four settings | No: a fault at the end |

**Our reading:** the plan names a real fault but overrates it. "Chose the wrong standard of proof" is counted in no study, so nobody can say how common it is. *Wrong if* your own last ten failures mostly trace back to the wrong proof. Test 6 starts by checking those.

## Is it true for people?

- **In medicine, half.** Thinking errors played a part in [74% of 100 diagnostic errors](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/486642), mostly in putting facts together and checking the conclusion, not in gathering them. In another set, [81% had no list of alternatives](https://www.ajustnhs.com/wp-content/uploads/2012/10/diag-errors-JAMA-2013.pdf) written down.
- **In business, yes.** Decisions that began with a ready-made idea were fully used [42% of the time](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf). Those that began with an objective, 58%.
- **In design, mixed.** More time on the problem [didn't by itself give better designs](https://chunk.cc.gatech.edu/AY2013/cs7601_spring/papers/Cross-DesignCognition.pdf).
- **"Early errors cost far more to fix later"** [wasn't borne out](https://arxiv.org/abs/1609.04886) over 171 software projects. Don't use it as a reason.

## Does writing the proof first help?

| What | Result | Helps whom |
|---|---|---|
| One fixed 267-word specification for 50 jobs | Breaches of its own rules fell [from 148 to 23](https://arxiv.org/abs/2609.23270). Whether the code worked wasn't measured | All five models |
| Separate step that writes the specification | [3 to 7 points](https://arxiv.org/abs/2607.27167) more tests passed, which is 7 to 21% more than before | Larger models slightly more |
| Tests written from the rules, not from the task | [30 of 30 bugs, against 18 of 30](https://arxiv.org/abs/2607.06636) | Weak and strong alike |
| Checklist made from the request, then revise | [Small gain](https://arxiv.org/abs/2410.03608). Revising without one made it worse | |
| General planning tool | [13.6 to 25.2%](https://arxiv.org/abs/2609.20804) for a small model, at higher cost. The two strongest solved no more, but cost about 30% less | Weak ones on success, strong ones on cost |
| "Work test-first", nothing more | [Broke more tests](https://arxiv.org/abs/2603.17973), fixed no more | Not the one small model tried. Stronger ones untested |

Fixed methods often add only paperwork. Trained intelligence analysts were [no more accurate](https://dlab.sauder.ubc.ca/sjdm/journal/18/18803/jdm18803.html) with a set technique. Compulsory surgical checklists [didn't lower deaths](https://core.ac.uk/download/357609565.pdf) in one large region. What did work was short and about the thinking itself: under an hour of training made forecasters [6 to 11% more accurate](https://dlab.sauder.ubc.ca/sjdm/journal/16/16511/jdm16511.html).

**Do stronger models need it less?** For general "how to work" advice, yes. Claude Code now gives its own to-do list [only to Opus 4.7, Sonnet 4.6, Haiku 4.5 and older](https://code.claude.com/docs/en/interactive-mode) by default. Leave that setting alone. For facts about your job and tests of it, no.

## The twelve cards

The plan gives the cards' names and purpose, not their full text. This review is against those.

| Card | Closest known method | What it lacks | Overlap | Decision |
|---|---|---|---|---|
| 1. Identity and scope | Clinical question format (PICO) | "What would change the answer?" | 9 | **Keep** |
| 2. Trace a claim | Citation chasing | Does the source *support* it? Do the copies share one origin? | | **Keep**, add both |
| 3. All constraints together | Decision matrix | "Unknown" as a cell value, then look it up | 9 | **Keep.** [19% of failed searches](https://arxiv.org/abs/2608.05212) ignored a condition |
| 4. Audit a number | Recompute from the source | Denominator, period, cost *per success* | 5 | **Keep**, add |
| 5. Paired outcomes | Paired trial | Cost per success; three runs a case | 4 | **Change** |
| 6. Disconfirming case | [Walton's critical questions](https://ecampusontario.pressbooks.pub/criticalthinking1234/chapter/__unknown__-29/) | Name the rival answers first, including "do nothing" | | **Change** |
| 7. State transitions | State machine | What happens if it stops halfway | 8 | **Merge** into 8 |
| 8. Regression test and repair | Test-first debugging | Name the tests that must keep passing | 7 | **Keep** |
| 9. Match evidence, keep distinctions | Evidence table | | 1, 3 | **Merge** into 3 |
| 10. Independent branches | Double review | A reason to split at all | | **Drop.** At equal cost, several agents were on average [slightly less accurate than one](https://arxiv.org/abs/2611.17610). They catch up only when [one agent's context gets noisy](https://arxiv.org/abs/2604.02460) |
| 11. Research narrative | Structured abstract | | | **Drop.** Strong models do it unasked (our judgment). Keep a style note |
| 12. Cheapest decisive step | Value of information | Cost ÷ chance of failing ([report 09](../09-skills-choosing-indexing/report.md)) | | **Keep** |

**The one miss (A2).** Both trials left out the cost per pass. Card 5 asks for paired outcomes, not for cost ÷ successes, so the card has a gap. The 100-word limit on each plan may also have squeezed it out. Adding the line fixes the first cause. It would not have shown up as a win unless the limit were also lifted.

## What is missing

1. **Prove it's finished.** Take each requirement, show the evidence that it is met, and look at the real result, not at the message saying "done". Evidence: false success above.
2. **Check what you are standing on.** Before building on a fact about what already exists, open it and state what it says. Evidence: [38% of the deciding false beliefs](https://arxiv.org/abs/2610.32338) in coding were about the existing code, and misread output leads two of four agent settings.

## Kind of question, kind of proof

No ready scheme covers everything, so this joins four: medicine's [evidence levels by question](https://education.asht.org/sites/default/files/CEBM-Levels-of-Evidence-2.1.pdf), a [social-policy table](https://msd.govt.nz/documents/about-msd-and-our-work/publications-resources/journals-and-magazines/social-policy-journal/spj24/24-pages34-54.pdf), [NASA's four ways to verify](https://www.nasa.gov/seh/5-3-product-verification), and the plan's own table. None of these sources reports a test of whether such a mapping improves decisions.

| Question | What settles it | Weaker (say so) |
|---|---|---|
| Does it work? Did X cause Y? | A fair comparison: a trial, or the same cases both ways | Before and after; or a link that survives [eight questions](https://argument.uken.krakow.pl/article/download/8340/7492/25048) on chance, third causes and direction |
| How much, how often? | A full count or random sample, recomputed | Someone's reported figure |
| Who, what, when, which version? | The primary record | Two pages with separate origins |
| Which one meets every condition? | A table of candidates by conditions, one source per cell | "Seems to fit" |
| Does none exist? | A complete register, searched | "Not found in these places" |
| Does this meet the requirement? | [Test, then analysis, then design review, then inspection](https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-10-02C6March2009.pdf), in that order of trust | The maker's word |
| Will people want or accept it? | Asking and watching them | Expert opinion |
| What should we do? | The options, including nothing, and the fact that would flip the choice | A list of pros and cons |
| Just convert or format this | Do it and check | No card needed |

**How sure is sure enough?** Set it by the cost of being wrong, as [courts do](https://www.law.cornell.edu/supremecourt/text/441/418). Write it as a number. Mock jurors changed their verdicts only when the standard was [given as a probability](https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1990.tb00197.x/).

## The smallest test that would settle it

Test 6 in the [test plan](../../results/Test-plan.md), with one arm added. Fifteen real tasks, three runs each:

1. Plain.
2. Plain, with one line: "First write down what would prove the answer. At the end, show that proof."
3. The ten cards.

**Bar:** the cards must beat the one line by 2 net wins or more. If they don't, keep the line and stop building the library.

**What we expect:** the line gets most of the gain. *Wrong if* the wins come from what the cards say in detail, such as cost per success.

## Open and unverified

- No failure study counts "wrong standard of proof".
- The two design studies of experts disagree on whether experts spend more or less time on the problem.
- Twenty of 60 findings are marked `reported`.
- A second reading judged 31 statements: 77% right, 23% overstated, none wrong. Every fault it found is fixed here. That packet held no planted mistakes, so we can't say how many it would miss.
