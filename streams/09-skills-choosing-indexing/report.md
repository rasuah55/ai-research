# Skills: choosing, loading, indexing, ordering

> **Evidence only.** What this report used to recommend was judged against a narrower aim, so it has been [withdrawn](../../withdrawn/09.md). The findings and their sources stand.

## In short

- **The usual failure is loading nothing.** With 1,000 unrelated skills added, three open models went from loading the right skill [74% of the time to 27%](https://arxiv.org/abs/2610.18522), and loaded none at all in half their runs.
- **Choosing as a separate step helped with a big library.** Asked only to choose, the same models still brought up [74% of the right skills](https://arxiv.org/abs/2610.18522) out of 1,000. With only 10 extra skills, a separate step brought nothing.
- **Size and look-alikes both cost accuracy.** Look-alike entries cause errors [even at 20 skills](https://arxiv.org/abs/2601.04748). Every doubling costs [about 3 points](https://arxiv.org/abs/2605.16508) of picking accuracy.

## Do skills help at all?

- Hand-written skills matched to the task raised success by [18 points with one skill, 19 with two or three, 10 with four or more](https://arxiv.org/abs/2602.12670). 13 of 87 tasks got worse.
- Skills a model wrote for itself [did worse than none](https://arxiv.org/abs/2602.12670).
- Harm rarely comes from an off-topic skill. It comes from [advice that sounds right and is wrong](https://arxiv.org/abs/2608.11888), or from extra steps.
- Instruction files that are always loaded [added about a fifth to the cost](https://arxiv.org/abs/2602.11988) and didn't raise success in general.

## How big can the list get?

- Fifteen models picking from 10 to 500 skills all lost accuracy steadily, [about 3 points per doubling](https://arxiv.org/abs/2605.16508). There was no cliff.
- In Claude Code, most of the drop came [between 1 and 10 skills](https://arxiv.org/abs/2608.04828), as no skill being called.
- With 202 skills, the share of tasks solved fell by [26 points for Haiku 4.5 and 15 for Sonnet 4.6](https://arxiv.org/abs/2605.24050). The main cause was a wrong pick or no pick. That the longer text also hurt could not be shown.
- A strong model copes better. Claude Opus 4.6 loaded the right skill far less often (81% to 31%), yet solved [almost as many tasks](https://arxiv.org/abs/2610.18522) (64.9% to 62.2%).

## What should the chooser see?

The studies disagree because they ask different questions.

| Situation | What worked | Source |
|---|---|---|
| A search engine over 80,000 skills | The full text. Hiding it cost 37 to 44 points | [2603.22455](https://arxiv.org/abs/2603.22455) |
| A search engine, better written entries | Description plus card, ahead of full text | [2604.24026](https://arxiv.org/abs/2604.24026) |
| An agent searching in several steps | Full text changed little, 1 to 2 points | [2604.04323](https://arxiv.org/abs/2604.04323) |
| A model reading a list | Names with limits and examples: 71 to 90%. Names only: 11 to 72% | [2605.16508](https://arxiv.org/abs/2605.16508) |

**So:** if code searches, index the full text. If a model reads, show a card. *Wrong if* cards for your own procedures hide the detail that tells two of them apart.

**A trap:** wording sells. A pushy sentence in one of two identical tools got it [picked many times more often](https://aclanthology.org/2025.emnlp-main.1060.pdf). Keep entries plain.

## How should it choose?

With [10,000 skills](https://arxiv.org/abs/2612.33864), how often a right skill came first:

| Way | Right first | Time |
|---|---|---|
| Search makes a shortlist, a decision model answers four yes/no questions per skill | 74.7% | 0.43 s |
| Same, with a large model as judge | 74.7% | 13.4 s |
| Same shortlist, large model reorders it | 72.4% | 2.7 s |
| Keyword and meaning search mixed | 63.2% | |
| The agent searches by itself | 61.8% | |
| Keyword search | 59.8% | 6 ms |

That is the authors' own system. [Another test](https://arxiv.org/abs/2610.18522) agrees for big libraries and shows where the change comes. Share of tasks solved (our averages over three open models):

| Unrelated skills added | No separate step | A first step reads the whole list | Search first, then one pick |
|---|---|---|---|
| 10 | 54.3% | 52.4% | 53.7% |
| 100 | 49.4% | 54.9% | 50.0% |
| 1,000 | 38.6% | 51.6% | 52.8% |
| 10,000 | too long to fit | too long to fit | 50.4% |

With 82 tasks, gaps under about 5 points can be chance (our estimate). So at 10 skills no extra step helped, and up to about 1,000 reading the whole list first did as well as searching.

- **The filter matters.** Over 584 tools, a meaning-based filter beat the whole list, and [keyword filtering was worse than no filter](https://arxiv.org/abs/2606.17519).
- **One by one or side by side?** No clear difference. In the first table, yes/no questions about each skill did slightly better than a large model reordering the list.
- **How many to show?** One study let the length [vary with the request](https://arxiv.org/abs/2605.24660). When the right tool was on the list, Claude Sonnet 4.6 picked it 93.1% of the time from these shorter lists, against 87.1% from a fixed five. But it was on them less often, so overall the fixed five did slightly better: 73.3% against 71.7%.
- **Raw similarity scores are not probabilities.** A cut-off that works for one kind of request fails for the next.

### Do several choosers that agree do better?

- Five strong judges voting were [less accurate than the best one](https://arxiv.org/abs/2612.11523). Nine judges were worth [about two](https://arxiv.org/abs/2605.29800).
- Nobody we found has tested several cheap scorers voting on skills.
- Our own [simulation](analysis/choose_skills.py) shows when it could work. Three choosers, 12 cards, the best one right 61% of the time:

| Share of error they have in common | Best one alone | Majority vote | Average of z-scores | "All z-scores above 1.5" names one card | and is right |
|---|---|---|---|---|---|
| none | 61% | 88% | 87% | 14% of the time | 100% |
| 40% | 61% | 75% | 70% | 25% | 94% |
| 80% | 61% | 62% | 59% | 46% | 76% |

**So:** the more alike the choosers, the less a vote adds. The plan's z-rule mostly gives no answer, and with alike choosers it is wrong a quarter of the time when it does. If two lists must be merged, add their scaled scores with a tuned weight. That beat rank fusion in [four skill pools](https://arxiv.org/abs/2610.32336) and [nine search sets](https://arxiv.org/abs/2210.11934), and lost in [one set of filings](https://arxiv.org/abs/2608.00183). *Wrong if* a test shows your scorers' mistakes are mostly unrelated.

## What the index costs

Own sums at list prices ([code](analysis/choose_skills.py)), 100 tokens an entry, a 40-call session on Opus 5.6:

| Skills | Carrying the list all session | A decision model reads the list once | It reads 20 full texts |
|---|---|---|---|
| 12 | $0.02 | $0.0002 | $0.006 |
| 60 | $0.10 | $0.0007 | $0.006 |
| 200 | $0.32 | $0.002 | $0.006 |

**So:** below 60, cost doesn't matter. At 200, carrying the list costs a third of a dollar a session, and the model also picks worse. Reading it once, in a separate first step, costs a fraction of a cent. *Wrong if* sessions are much shorter than 40 calls.

**Letting it learn from use** (a "bandit") doesn't suit one person. Trying each of 60 procedures 90 times takes 5,400 jobs, nine months at 20 a day. A trained chooser of working methods gained [only 2.8 points over the best fixed one](https://arxiv.org/abs/2604.06753).

## Open and unverified

- Whether forcing the choice helps newer Claude models as much as it helped earlier ones.
- Whether the twelve cards are distinct enough. Report [14](../14-proof-before-work/report.md) finds overlaps.
- Most large-library tests use thousands of public skills, many of them poor. A small hand-made library should do better.
- Ten of the 74 findings could not be matched to their source by script, among them the pushy-wording, 20-skill, 26-skill and hook results. They are marked `reported`.
- The tests on where search should take over used open models, not Claude.
- A second reading judged 33 statements: 91% right, 9% overstated, none wrong. Every fault it found is fixed here. That packet held no planted mistakes, so we can't say how many it would miss.
