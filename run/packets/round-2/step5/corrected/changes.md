# What changed against `run/board/whole.md`, and why

`whole.md` is built from `whole.txt` and the files in `way/` by `assemble.py`; `python3 assemble.py check` says whether they still match.

## Taken out

| What | Why |
|---|---|
| **The second look, by Opus, after a finding** | On 12 objected cases Opus named 5 objections, Sonnet 5, for nearly twice the price (my test). A second round by the same model lost quality and raised false alarms by 62% (an earlier report, cited in [2610.01471](https://arxiv.org/abs/2610.01471)). A and B both say one round |
| **The weekly lesson by Opus, its test, `lessons.md`, `learned`** | Entries a model writes for itself: −8.1 points; constant rewriting harms; four of nine failures were chance (G5). No lesson ever came out of real use. B would have kept `lessons.md` untested. I didn't: it stood empty, and nothing would have filled it with something shown to help |
| **Cards picked by the look, `cards/`** | Always empty. Both answers: start with nothing. An entry that earns its place can be an ordinary skill; the rule for it is one paragraph in `whole.md` |
| **`cases/`** | Only the weekly lesson read them |
| **A look after the first $0.25, and before any answer from $0.15** | A look costs 1 to 4 cents, so up to a quarter of such work. A's sum: at 16% faults, 100 looks repair about 5 answers and spoil 2 to 8; only where faults are likelier does looking pay |
| **Finding kinds "unproven", "lost", "trifles" and the like** | 28 of 39 findings before objections were "unproven", and said nothing about what to do. Now: contradicted, missing, added go back for repair; untested means run it or say so |

## New or changed

| What | Why | State |
|---|---|---|
| Haiku reads each later message: do they object, and again to the same? | Best sign there is, by both answers; 91% of visible repairs need it | Right on 33 invented and 48 clear real messages |
| An objection brings a look, however small the work | Faults are likelier there | Seen in a real session |
| The second objection: `fresh`, with a file written by code | Both answers; own files kept, since a cold restart does worse than going on ([2610.35971](https://arxiv.org/abs/2610.35971)) | Seen in a real session. It fired one objection too early; repaired, and that repair tested with the stand-in only |
| Limits: a look every $2 and at answers from $0.50 of new work | A look should cost at most about a tenth of what it looks at | Judgment |
| At each dollar: the person's words, and "what could the next step show that would change the result?" | Too much work can't be forecast (AUC 0.50 within a task), but the question is free. Reminders at set points helped a little ([2607.08716](https://arxiv.org/abs/2607.08716)) | Its own effect untested |
| Helpers' spending counts | G6. With helpers uncounted, looks come too late | Checked with a stand-in |
| `wishes.md`: dated, at most 30. The wording of the reading stays as it was | The old wording already catches corrections about the person's world, and a new one was no better | 15 of 15 kept rightly, 2 of 35 wrongly |
| One line to the person when a long conversation goes on after a pause | Carrying it on costs several times a fresh start (both sums in G6) | Checked with a stand-in |
| `CLAUDE.md`: say whether seen working, read or assumed; run the cheap test | Overclaiming in 37% of reports; "untested" was the commonest finding | Effect not measured |
| `CLAUDE.md`: get the trouble to show itself first | Both G4 answers | As above |
| `CLAUDE.md`: look up now what others can change | Old notes mislead (G5) | As above |
| `CLAUDE.md`: which helper for what | Haiku as reader missed 11 of 20; Sonnet by piece found all 20 for less. The bar of ten is mine, higher than A's three | Judgment |

`CLAUDE.md` grew from about 1,490 to 2,000 characters. That goes against G5's "keep it short"; each new line names something particular to do, but if one should go, it is the longest, on helpers.

## Left as it was

One session, Opus at medium effort; words copied by code; the look that doesn't see the reasoning, by Sonnet; wishes word for word; the record and how sittings are linked; code that drops findings quoting what nobody wrote; the rules that ask before deleting; no Haiku as judge of results.

## Honest doubts about this version

- **The one real gain ever seen came from a $0.29 job.** Today it would get no look unless the person objected. I raised the limit all the same: one case against two separate tests. If the gatekeeper weighs it otherwise, it is one number in `way.py` (`"answer"`).
- **The new look isn't better at finding faults than the old one,** 10 against 11 of 24 on the same cases. It is only clearer about what to do.
- **"In 6 of 24" is one answer in four sent back for nothing visible,** and in 7 more the person gets a line that something is untested. Some of those will be right, others cost time.
- **Everything measured is code.** For writing, planning, buying and deciding I have only invented cases.
- **My tests cost about $5** at list prices, within the limit as far as I can add it up.
- The checks marked `checks/look/new_look.py` and `hits.py` need the public logs rebuilt by answer A's scripts; the conversations themselves aren't stored here.

## Corrected after the gatekeeper's check

1. **"Untested" alone no longer holds an answer back.** The person gets one line, the session gets the finding with the next message. The page now gives both rates.
2. **An objection that opens a new sitting is read,** against the last replies of the records the session opens, and objections of earlier sittings count. One message counts once, however many records are opened, and a record opened by a shortened name is recognised.
3. **Separate pieces go through `way.py each <folder>`,** which runs one Sonnet call for each file and counts the cost.
4. **The old wording for lasting wishes is back.**

Ten new checks in `way/test.py` cover the first three.
