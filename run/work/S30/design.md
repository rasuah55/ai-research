# The design

**In short:** the person talks to one good session, as usual. A script keeps their exact words and what the tools really did. It decides by counting when somebody else has a look: a fresh session that never sees the worker's reasoning.

A plain question sets off nothing and costs nothing extra.

The scripts are in `kit/`. They ran in small live tests; whether they improve real work is not shown. *(J)* marks my own judgment.

## What exists

| | |
|---|---|
| `standing.md` | Seven lines every session reads. The only text a plain question carries. |
| `way.py` | Runs at set moments of a session (as [hooks](https://code.claude.com/docs/en/hooks.md)). Keeps the record, counts, calls the outside reader. |
| `reader.txt`, `points.txt`, `proof.txt`, `learn.txt` | Instructions for fresh sessions with one small job each. |
| `run.py` | Carries on work that lasts longer than one session. |
| `learn.py` | Once a week: finds where work fell short. Also tests whether a new card helps. |
| `settings.json` | Connects the scripts, and asks before deleting or publishing. |
| `cards/` | Procedures that passed a test. Starts empty. |
| `kept.md` | Lasting wishes, in the person's own words. |
| `jobs/<name>/` | The record: words, tool results, points, looks, spending. |

Everything lives in one private folder, `.way/`, because it holds the person's words.

## What happens

**1. Something is asked.** The script copies the message word for word. One strong model at modest effort answers. Opus at low effort costs about the same as Sonnet at high effort and [scores better](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6). No sorting, no plan, no announcement. Without tools, it ends here.

**2. The work turns out not to be plain.** The sign is the third round of tool use. A fresh session then reads only the person's words and writes down what they are after, at most seven things that must be true, and what would show each one. It names cards that fit, and says if the words allow two readings. The worker sees all this just before the main work. Rules given right before the task were broken [1.7% of the time, against 38.1%](https://arxiv.org/abs/2612.09551). Cost in my tests: half a cent.

**3. Every ten rounds, and before a longer answer goes out,** an outside reader (Sonnet) gets three things: the words, the tool results and the answer. It answers seven small questions. Was something missed? Does the answer serve something else? Is a claim unbacked? Did a hope become a fact? Was there unasked work? Was a good earlier candidate dropped? And does it matter? Trifles are written down and disturb nobody. A conversation without tools gets the same look from the third message on. Cost: about half a cent to two cents.

**4. The reader finds something.** Each step needs the one before:

1. The worker gets the finding, with the words that show it, and repairs only that.
2. If the next answer still falls short, a stronger reader (Opus) looks. It counts only if it finds the same kind of fault.
3. Then a fresh helper starts over, from the person's words and the tool results. The old draft is left out on purpose. A model given a request in pieces scored 59, and [91 when the pieces came as one fresh message](https://arxiv.org/abs/2505.06120).
4. The person gets one line saying what is still open.

**5. The work outlasts a session.** `run.py` takes the next open point, gives it to a fresh session with the words, the points and the record, and goes on. A point closes only when a command's output shows it and a fresh reader agrees. A schedule can start it again after a stop. It stops when nothing is open, the agreed money is used, or one point failed twice. Where code held the state, success went [from 38 to 98%](https://arxiv.org/abs/2609.25686). Work whose steps build on each other stays in one session; after the conversation is shortened, the script puts the exact words and points back.

**6. Heavy legwork** (bulk reading, searching, running) goes to cheap helpers who return quotes. Only on long work: handing it down cut the strong model's bill to [38–57%](https://arxiv.org/abs/2611.33098), and short jobs gained nothing.

**7. Acts that can't be undone** are stopped by permission rules before they happen. Advice afterwards can't help: in [the study closest to this design](https://arxiv.org/abs/2612.06122), 13 of 16 sessions with a deletion still ended badly.

**8. Once a week** one cheap call reads what the person wrote and finds where they had to correct something. A session started by the same schedule sorts them:

- **What they mean** is theirs to say. It is kept at once, word for word.
- **How to work** must be earned. A lapse that comes back may become a card. It is replayed on at least 14 saved cases, three times with the card and three without, and joins only if it rescues one and harms none. In [our simulation](../../../streams/02-self-improving-agents/report.md) that rule let 6% of harmful changes through; testing on just two cases let 30% through. After three months it must pass again or go.

One unflagged job in ten gets a second look, so misses can be counted.

**9. Other AI sites** come in only when a result matters, Claude's own reader could share the mistake, and the person is willing to paste. They get the words and the evidence, never our verdict. *(J)*

## What the person does

Talks. Answers at most one question at a time, with a recommendation attached, when meaning, permission, money or taste decides. Agrees on a limit before long work. Reads one weekly line. Can delete any line in `kept.md`.

**To start:** copy `kit/` into a private `.way/` folder, add `settings.json` to the Claude settings, and include `standing.md` and `kept.md` in `CLAUDE.md`. Cloud sessions need `.way/` in the private repository they open. Steps 1–4 first, the runner and the weekly reading two weeks later, so that not everything changes at once.

## Why this and not more

- **One reader, not several.** Nine AI judges were worth [about two](https://arxiv.org/abs/2605.29800).
- **Sonnet, not Haiku, as reader.** In my 24 invented cases Sonnet caught 36 of 36 faulty tries, with 2 false alarms in 36. Haiku, tried with an earlier wording, caught 30 and missed the same cases every time, so asking again doesn't help.
- **Every ten rounds.** In my [simulation](when_to_look.py), with 1% drift per step over 150 steps, 77% of jobs ended with an unnoticed fault if nobody looked, 25% with a look only at the end, and 2% with a look every ten. The inputs are guesses. It also assumes that looks miss independently; my reader test says they don't, so the real gain is smaller.
- **What comes closest.** In that same study, an outside monitor took unrequested files from 2.48 to 0 per session and passed checks from 84 to 99%. The tasks were small and the drift was planted.
- **Limits.** The outside calls also [draw on the subscription](https://support.claude.com/en/articles/15036540). On a job of a few dollars they add one or two percent *(J, from my bills)*.

## What it doesn't rest on

| Where a session would have to notice its own mistake | Closed? |
|---|---|
| Is this still a plain task? | **Closed.** Code counts. |
| Has it drifted? Is it really done? | **Mostly.** Outside reader, never the worker. |
| Does the proof prove anything? | **Closed in part.** A command that always succeeds isn't enough; a fresh reader judges the output. In a live run it refused a faulty proof. |
| The check itself fails | **Closed.** The person is told nobody checked. Silence never means "fine". |
| The worker ignores the note | **Mostly.** The next answer is checked again, then a fresh start. But the worker passes that on, and could fail to. See G. |
| It guesses a fact in a plain answer | **Open.** Checking every plain answer would break "no extra cost". The person's next message and the weekly reading catch some. |
| It drifts inside a file it was asked to make | **Open.** The reader sees the ends of long results, not whole files. The same study found this kind hardest to see. |
| The points misread the person | **Partly.** Points carry the person's words, and the reader works from the words, not the points. |
| Reader and worker share a mistake | **Can't be closed** with one family of models. Real tests, opened sources and step 9 reduce it. |
| The person's first wording was wrong | **Can't be closed** by any reader of words. A question about two readings helps when the words show it. |

## Still to be found out

| | Question | What settles it | What would change |
|---|---|---|---|
| A | Does the whole thing beat plain Claude on long work with corrections and stops? | Test: about ten long jobs, each done both ways, judged blind by the person or against conditions written first | If not, keep only the record and step 7 |
| B | How often does the reader catch real, unplanted faults? | Test: old sessions in which the person had to correct something. Run it on the answer before the correction | Below about half, use a stronger or different reader |
| C | Does a note repair, or does only a fresh start? | Test: the cases from B, each both ways | Drop one rung |
| D | Is three rounds the right sign, and ten the right gap? | Count in B's sessions where the trouble began | Two settings |
| E | Do cards help on the person's work at all? | Only use shows it: do lapses come back? | Drop cards, keep the words |
| F | Can a cheap sign show that a plain answer contains a guess? | Research first, then a test on questions with known answers | Would close the largest open hole |
| G | Can the worker run inside a program, so that no hand-over depends on it? | A day of building, then A again | Closes "the worker ignores the note" |

**At the same time:** B, F and G don't depend on each other. C and D use B's sessions. A comes after them. E runs by itself during use. B is the cheapest and could overturn the most, so start there.

## My three weakest points

1. **The reader was tested on my own cases, and they are blatant.** Real drift is quieter. In the closest study, an untrained Sonnet found only 58% when held to 10% false alarms. Step 3 hangs on B.
2. **I showed that the machinery runs, not that results get better.** Round 1's page also looked sensible, and cost 2.5 times as much for about equal answers.
3. **Plain answers are nearly unprotected.** Most requests are plain, so most guesses may pass there. I chose no extra cost over catching them.
