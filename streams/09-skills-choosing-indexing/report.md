# Skills: choosing, loading, indexing, ordering

## In short

- **The usual failure is loading nothing.** With 1,000 unrelated skills added, three open models went from loading the right skill [74% of the time to 27%](https://arxiv.org/abs/2610.18522), and loaded none at all in half their runs.
- **With a big library, make choosing its own first step.** Asked only to choose, the same models still brought up [74% of the right skills](https://arxiv.org/abs/2610.18522) out of 1,000. With only 10 extra skills, a separate step brought nothing.
- **Keep the library small and the entries distinct.** Look-alike entries cause errors [even at 20 skills](https://arxiv.org/abs/2601.04748). Every doubling costs [about 3 points](https://arxiv.org/abs/2605.16508) of picking accuracy.
- **Show the chooser a short card:** what it does, when to use it, when not to, one example. Not the full text.
- **One good chooser, not a vote.** Up to about 1,000 procedures, it can read the whole list. Beyond that, a search picks 20 and one careful look picks up to three.

## What this means for the plan

| Idea | Does it hold up? | Verdict | Why |
|---|---|---|---|
| **P1** Small index, skills on demand | Yes | `keep` | All 192 skills loaded in full did [no better than none](https://arxiv.org/abs/2609.38822), for 59% more tokens. The right one to three helped. |
| **P3** What the chooser sees | Settled | `change` to a short card | A description plus a structured card [beat the description alone and the full text](https://arxiv.org/abs/2604.24026) (0.73, 0.59 and 0.65 on a ranking score). |
| **P4** Several scorers that agree | No | `drop` as a way to choose | Extra judges [repeat each other's mistakes](https://arxiv.org/abs/2605.29800). Agreement is only useful as a warning light. |
| **P5** Order of steps | Yes | `change` the formula | Sort by cost ÷ chance of failing. Worked example below. |
| **P7** Indexed rulesets | Only as one flat list | `drop` | One level of index helps when a collection is too big to read. A second level [never helped on a single book](https://arxiv.org/abs/2607.17598), and won only in some tests with many books and a weaker set-up. |
| **D2** Decision model as chooser | As good as a large model, and faster | `drop` for now | It only matters with thousands of skills. See below. |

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

## The design

### 12 to 60 procedures

1. **One flat list.** Each entry has one line for what it does, one for when to use it, one for when not to, and one example. *Evidence.*
2. **Merge look-alikes first.** If you can't say in one line how two differ, they are one. *Evidence.*
3. **Choosing is the first line of every real job:** "Name up to three procedures that fit, or say none, and why." *Thin evidence at this size: one 26-skill test, below. The solid evidence starts at about 100 skills. But it costs one line.*
4. **Load only those, in full.** *Evidence.*
5. **"None" is a normal answer.** Strong models [reach for skills they don't need](https://arxiv.org/abs/2608.04828). *Evidence.*
6. **Write down what was chosen.** When a job fails, this shows whether the choice or the procedure was at fault. *Inference.*

### More than that

- **Up to about 1,000:** one separate first step reads the whole list, outside the working session. Load only what it picks.
- **Beyond that:** search the full texts by meaning and by keyword together, keep 20, then one careful pick of up to three.
- Better: don't get there. Remove what hasn't been used.

### In Claude Code

- Descriptions are [always in the context](https://code.claude.com/docs/en/skills), cut at 1,536 characters each. Once the list passes 1% of the context window, the descriptions of the least-used skills are dropped, and only their names stay.
- In a 200,000-token window that is room for about 20 entries of 100 tokens (our sum). Skills beyond that become names only.
- With 26 skills, Claude loaded the right one first in [15% of reworded requests, and 62%](https://towardsdatascience.com/a-session-start-hook-raised-claude-code-skill-firing-from-15-to-62/) once a hook told it at session start to use skills. One author, one set-up.
- A blogger's hook that forces a yes or no per skill got [84%](https://scottspence.com/posts/how-to-make-claude-code-skills-activate-reliably). Take it as a hint only: these were test calls, not Claude Code itself, and the post's own figures for a plain reminder disagree (20% and about 40%).
- **So:** switch off what you don't use, and add a session-start line that makes choosing the first step.

## What the index costs

Own sums at list prices ([code](analysis/choose_skills.py)), 100 tokens an entry, a 40-call session on Opus 5.6:

| Skills | Carrying the list all session | A decision model reads the list once | It reads 20 full texts |
|---|---|---|---|
| 12 | $0.02 | $0.0002 | $0.006 |
| 60 | $0.10 | $0.0007 | $0.006 |
| 200 | $0.32 | $0.002 | $0.006 |

**So:** below 60, cost doesn't matter. At 200, carrying the list costs a third of a dollar a session, and the model also picks worse. Reading it once, in a separate first step, costs a fraction of a cent. *Wrong if* sessions are much shorter than 40 calls.

**Letting it learn from use** (a "bandit") doesn't suit one person. Trying each of 60 procedures 90 times takes 5,400 jobs, nine months at 20 a day. A trained chooser of working methods gained [only 2.8 points over the best fixed one](https://arxiv.org/abs/2604.06753).

## The order of checks

**The rule:** run the check with the lowest cost ÷ chance of failing first. It is the best order when the checks are independent and one failure ends the job. With overlapping checks it stayed [within 1% of the best](../03-repetition-maths-cs/analysis/4_order_checks.py) in our simulation.

**The plan's formula is worded wrongly, but its example is right.** Expected cost is A's cost plus A's *pass* rate times B's cost.

| Check | Cost | Fails | Cost ÷ fails | Place |
|---|---|---|---|---|
| Is the format complete? (code) | 0.1 min | 10% | 1 | 1st |
| Do the numbers add up? | 2 min | 30% | 6.7 | 2nd |
| Does the source say so? | 10 min | 40% | 25 | 3rd |

In this order the expected cost is 0.1 + 0.9 × 2 + 0.63 × 10 = **8.2 minutes**. In reverse it is 11.2.

## Don't build

- A skill router. Claude Code's list plus a first-step rule covers up to 60.
- A voting panel of small models for choosing.
- A z-score agreement rule.
- Nested indexes.
- A chooser that trains itself.
- Your own tool search. [Claude Code has one](https://code.claude.com/docs/en/agent-sdk/tool-search.md), on by default.

## Open and unverified

- Whether forcing the choice helps newer Claude models as much as it helped earlier ones.
- Whether the twelve cards are distinct enough. Report [14](../14-proof-before-work/report.md) finds overlaps.
- Most large-library tests use thousands of public skills, many of them poor. A small hand-made library should do better.
- Ten of the 74 findings could not be matched to their source by script, among them the pushy-wording, 20-skill, 26-skill and hook results. They are marked `reported`.
- The tests on where search should take over used open models, not Claude.
- A second reading judged 33 statements: 91% right, 9% overstated, none wrong. Every fault it found is fixed here. That packet held no planted mistakes, so we can't say how many it would miss.
