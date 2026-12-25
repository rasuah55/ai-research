# What was repaired in step 2, round 2

All eight points were real faults. Each has a repair and at least one test in `way/test.py`. `way.py` grew from 389 to 446 lines.

| Fault | What changed | How it was tested |
|---|---|---|
| **1. Headings cut off the words** | The person's words are stored as a quote (`> ` before every line), so none of their lines can pass for a heading of the record | Headings, record-like headings, quotes, odd line ends and a second message come back whole. Real run: the look of the second sitting saw everything under the headings |
| **2. Two records opened together count as none** | Every record opened by name counts, also after `cd`. Each reaches the look under its own name. If a session opened several, all stay in the list of earlier work, because nobody can know which one it went on with | Two in one step, one of them the wrong one. Real looks, two opposite records: the wrong one followed was caught 2 of 2 times, the right one left alone 2 of 2 |
| **3. Lasting wishes come late or get lost** | A record puts new words in `unread/`, which is shared with it. Haiku reads them at once, Sonnet reads again what it finds, code checks the wording. A file goes only when it was read. The weekly reading now looks for lessons only; it notes each record it read, oldest first, and nothing if it failed | Wish without any look; words from a machine and invented ones refused; failed reading, then read at the next start; 20 records in two readings. Real: right 52 of 52 times on 13 messages, and once in a real session |
| **4. Storing again counts as work** | Only what makes the conversation longer counts at the price for new text. The rest counts as reread, whether or not the provider still held it | 25,000 and 100,000 tokens stored again: silent. 30,000 really new ones: a look |
| **5. Doing too much** | The look during the work can report "enough: the answer is there". Code drops that once the answer is given. The page's table names the gap | Real looks: 6 of 6 cases of overwork named. Of 10 where work was still needed, 2 were flagged, both the same case, and there the finding can be defended: both leaflets already gave the answer |
| **6. Deletions unguarded in the cloud** | One list in `.claude/settings.json`, now with plain `rm`; `install` copies it from there | Both lists are the same. In a real session `rm`, `ls && rm`, `rm -r` and `git clean` were held back, `touch` was not |
| **7. One conflict stops all sharing** | Both sides are merged. In `wishes.md`, `lessons.md` and `learned`, added lines stay and deleted ones go. For any other file the repository's version counts, and the person is told the command that shows the other one | Four files changed in both places at once, one of them deleted on the website: records got through, the deleted wish stayed gone |
| **8. Late findings land in the next task** | Each background look belongs to the answer being worked on. After that answer nobody reads it | A slow look that ends after the answer: not handed over |

## Test results

- `way/test.py`: 48 of 48. `checks/edge.py`: all ten cases show the wanted result.
- **Changed in the gatekeeper's cases:** the stand-in answers the reading for wishes separately, and that reading isn't counted as a look. `week` now also sends a wish through a real session, since the weekly reading no longer handles wishes, and runs the reading twice. `learnfail` shows both kinds of reading.
- **Changed in the older tests:** the file of a background look now carries a number. The check of a wish moved from the weekly reading to the new one.
- **False alarms:** the new line in the look's text didn't visibly raise them. Sound answers flagged: 6 of 23 in each of two runs, against 5 of 23 with the old code run beside it. Faulty ones: 23 of 23 caught.
- **Two sittings with real models** (`checks/two_sittings.sh`), limits set low so that looks happen: everything went through, without errors.

## Also changed, because a repair needed it

- News for the person is collected, not overwritten, and up to 900 characters are shown.
- A weekly reading that fails is tried again at a later start, at most once an hour.
- In `version.md`: the points above, the new figures, and the gaps in the gatekeeper's wording with the ideas they added.

## What remains open

- **Enough is only noticed from the first look on,** at $0.25 of work, and nothing forces the session to stop. The cases were invented; on real work a wrong "enough" could end a search too early.
- **Opened by name only.** A session that opens records with a pattern such as `*.md` links none, so that a search through all of them doesn't bring in everything.
- **Every `rm` asks.** That costs the person a click, and a session that runs without them may stop there. Only the listed commands are covered: `git push -f`, for example, isn't.
- **Later wishes don't replace earlier ones.** Both stay in the list, in order, until the person deletes one.
- **Wishes in a chat of one message** are not read, unless the work was large enough for a look. This keeps a plain question free.
- **Rereading a very long conversation still counts as spending,** so many plain questions in a row there can add up to a look.
- Not tried: a real pause of over an hour, a real cloud session in `way`, the weekly reading with a real model since the repair.
