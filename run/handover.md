# Handover: where this stands and what comes next

Updated on 25 December 2026. This page is also the tracker: now, next, parked.

## Now, next, parked

| | What |
|---|---|
| **Done** | What lies ahead has been explained. The person gave a hypothesis: a kitchen, with a strong leader, cheap helpers and recipe books. It is written down in [hypothesis.md](hypothesis.md), with a mark for who said what |
| **Now** | The person looks at that page. Lines marked 🟣 are not confirmed yet |
| **Next** | 1. Sort the 199 ideas: the part each one serves, "speaks against it", or "parked". 2. Find the strongest case against each part, with "one strong AI, little else" heard fairly. 3. Stop and show the conflicts |
| **After that** | Fill the gaps, one at a time: what goes in the library, then finding and picking, then effort. This includes a proper look at what others have built, and at the fields listed on that page. Then see what is left |
| **Parked** | The case study, until the first recipes exist. Tests, until the person asks. A system that improves itself, until there is something to improve |

Write to the person in normal replies, laid out like the pictures in `run/explained/`: short blocks, tables, plain words. New pictures are not needed.

## What the person has decided

- **No tests for now.** A case study comes much later, after the ideas and the research.
- **Go over the research and the ideas.** Find which ideas conflict. See what remains: several distinct strategies to choose from, or a process.
- **No helpers yet, here or in other AI tools.** "Don't start cooking. We haven't set up the kitchen yet." First decide how and when the lists of ideas and problems are used.
- **Go by the intent.** The gaps in the list of ideas matter, but filling the list isn't the aim.
- **The last trial is over.** The project moves on from it.

So the earlier plan rests: `tools/plan.py` still names a next step of that trial, and it no longer applies. Its limits, such as three questions in a round, were set by the coordinator for that plan, not by the person.

## Three lessons, which are also things the system has to solve

They are numbers 20 to 22 in [the problems](problems.md).

1. **When a request is vague, settle first what the result should look like.** One plain sentence is often enough: "you'd get a list of X to choose from, depending on Y". Build only after that.
2. **Never write words in the person's name.** Not in a test, not as a follow-up, not as "they probably mean". Quote them, or ask.
3. **Ask "is this what they meant?" before "which is better?"** A ranking always has a winner, even when everything in it misses the point.

All three went wrong in the last trial. The coordinator wrote follow-up messages in the person's name, and these steered the answers away from the question. The judges could only rank. The outside check, made to catch exactly this, didn't notice. **So the trial shows nothing about which way of working is better.** Its cost figures are real, but they are the cost of answering the wrong question.

## What went wrong before that

- The aim shrank twice: first to a small library for research, then to one page of rules.
- Three questions were the most a round allowed, a limit against endless loops. 119 of 175 ideas belonged to one of them, and 56 got no research of their own.
- Everything had to become one design, so in a conflict one side was mostly dropped.
- 142 of the 175 ideas were never tested. That is fine for now, but no verdict should sound as if they were.
- The person noticed the drift each time. The AI didn't.

## What there is

| What | Where | How to treat it |
|---|---|---|
| The intent | [intent.md](intent.md) | The measure for everything. Only the person changes it |
| The working hypothesis | [hypothesis.md](hypothesis.md) | A draft to attack and improve. Not the aim |
| The problems | [problems.md](problems.md) | What the system has to solve |
| All 199 ideas, with what supports them | [ideas/list.md](ideas/list.md) | The starting point. No verdicts in it |
| Research on 16 topics | [streams](../streams/), each with a `report.md` where one is finished | The findings stand. Topic 15 and 16 have no full report |
| Two small tests | [Tests 1 and 2](../results/Tests-1-and-2.md) | Evidence, small |
| Our own sums | [analysis](../analysis/) | Evidence, with its assumptions |
| The old verdicts on 175 ideas | [ideas/old-verdicts.md](ideas/old-verdicts.md) | A record. Look only after forming a view of your own |
| The old design | [board](board/) | A record. Not accepted |
| Recommendations from the first, narrower aim | [withdrawn](../withdrawn/) | Don't use |

## Working with the person

- Plain words, short sentences, one thing at a time. A picture where it explains better. Say the conclusion first.
- They shouldn't have to steer, check or manage the work. They do want to be asked when what they mean is unclear.
- Ideas, models and numbers they mention are ideas, not requirements. Disagree when the evidence does.
- What to save, in order: money, the Claude limits, their attention, the limits of other AI tools. For simple reading use a few simple helpers, or none.
- This repository is public. The person's own tasks, and anything that could identify them, never go in here. In a new container, first put their name, email, username, places and other project names into `.git/private_words.txt`, one per line; `tools/save.sh` then holds back any file that contains them. That file is never saved.
