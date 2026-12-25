# Verdict on the whole after round 2, step 5 (S42)

**SEND BACK**, for four corrections. The direction is right and most of the text stands. Three corrections concern places where the page says something the program doesn't do; the fourth is a rule that a tie decides. Nothing else needs to change.

I wrote my own view first (`own-view.md`). It and S41's version agree on the main lines.

## What must change

**1. An answer is held back about twice as often as the page says.**
- *The page:* the look "sent work back" in 11 of 24 cases with an objection and 6 of 24 without one.
- *What the program does:* any finding blocks the answer, "untested" included (`way.py`, at `Stop`: `block = note(...)`). I ran an answer whose only finding was "untested": it came back with `decision: block`.
- *The real rates,* recomputed from `checks/look/results.json`: **20 of 24, and 13 of 24 where nobody objected.** The page has these numbers, but as "it said something".
- *Why it matters:* the criterion fixed beforehand was "sent back in at most 6 of 24 without objection". The program as built fails it with 13. So "that met the criteria" is not true of this version. Five of the ten objections it named were named only through "untested".
- *Change one of two.* **(a)** Let an answer whose only findings are "untested" through, and pass the finding on without blocking. Then 11 and 6 are the right numbers for sending back, but the page must say that only 5 of 24 objections are named by a finding that blocks. **(b)** Keep blocking, give 20 and 13 as the rate, and say that the criterion was missed. I would take (a).
- *Also correct:* `changes.md` ("one call in four"), and `ideas.md`, "Together" 5 ("sends back 6 of 24").

**2. An objection that opens a new sitting isn't read, and the count starts again at each sitting.**
- *Seen, with the stand-in:* "go on with …, WRONG, it still squeaks" as the first message brought no reading, no look and no entry under "Objections". The next objection to the same thing, really the second, didn't bring `fresh`. The cause is `if st["replies"]:` in `way.py`; the `objections` list also lives only in one sitting.
- *Why it matters:* in work over days this is the usual way to object: try it, come back, say it still fails. The page calls this row "Closed … code counts the objections".
- *Change:* once the earlier record is opened, read the first message against that record's last reply and its "Objections", and count those too. If that costs too much, call the row **partly open** and say that the count holds for one sitting only.

**3. Pieces done through `claude -p` aren't counted.**
- *Seen, with the stand-in:* spending through a script of `WAY_OFF=1 claude -p` calls never reached the counter, and no look came. `CLAUDE.md` prescribes exactly this for many separate pieces. The page says "helpers included" and "Closed: code counts money, helpers included".
- *Why it matters:* the largest divided jobs would be the ones nobody looks at. S41's own card for G6 says that helpers' spending must count or the looks come too late.
- *Change:* have the script add up the cost each call reports, somewhere the program reads it. Otherwise write "helpers inside the session" and mark the row partly open.

**4. The new wording for lasting wishes isn't shown to be better, so the old one stays.**
- *Ten messages, five readings each.* Lasting ones rightly kept: 15 of 15 with both wordings, so the old one already catches corrections about the person's world. Rules for one task wrongly kept: old 2 of 35, new 4 of 35. That difference may be chance, but it doesn't favour the new wording.
- *In the real two-sitting run* "The choir must never pay more, whatever happens" was stored as a wish for all work.
- *Change:* put the old wording back; dates and the limit of 30 can stay. Next to "36 of 36", say that a one-task rule worded with "never" sometimes gets in. The person is told at the next start and can delete the line, so this does limited harm.

## The gaps

- **G4, signs of a bad result: PARK.** Simplest answer for now: no single sign is enough. Read the person's next message, hold the claims against the record when they object or when much was spent, and say what was seen, read or assumed. Still open is whether acting on a finding improves the result. Published studies point both ways, and only the paid comparison the page describes (100 results with a finding, judged blind) could settle it. More searching won't.
- **G5, prepared knowledge: SETTLED.** Start with none except what the model can't know, which is the person's own words and world. Add an entry only after a repeated failure and a repeated test, look up what changes, and drop what the bare model no longer needs.
- **G6, dividing work: SETTLED.** Don't divide by default. The exceptions are long reading, many separate pieces that each need full attention, and a clean start after repeated failure. "Ten, not three" is a judgment, and the page says so; it needs no more research.

## Better, or only different?

| Change | Verdict |
|---|---|
| Second look by Opus taken out | Better. On the same 12 cases both named 5 objections; Opus cost 6.2 cents a look against 3.6 |
| Weekly lesson, its test, `cards/`, `cases/` taken out | Better. They were empty, and the sources speak against entries a model writes for itself |
| Each later message read for objections | Better. In my own 14 invented messages, none about code, 11 of 13 clear ones were read right in 2 to 4 seconds. Both misses called a new objection a repeated one |
| `fresh` at the second objection | Better. **The last repair, which S41 tried only with a stand-in, also works with real models:** the first objection brought a look, the second `fresh`. That it gives better results isn't shown, and the page says so |
| Fewer kinds of finding | Better to act on, no better at finding (10 against 11 of 24). Accepted once point 1 is settled |
| Looks at $2 and $0.50 | Accepted, see below |
| Words and one question at each dollar | Only different, but nearly free. The source cited found that chosen reminders beat constant ones, so it is weak support. May stay as "untested" |
| Helpers inside the session counted | Better |
| New wording for wishes | A tie: the old text stays (point 4) |
| New lines in `CLAUDE.md` | Better as aims, effect not measured, and the page says so. 1,953 bytes against 1,490 is still short |

## S41's honest doubts

- **The $0.29 job: keep the limit at $0.50.** One case is too little to lower it. The look holds back over half of the answers nobody minded, so looking at more small jobs would mostly add interruptions. A small wrong answer the person doesn't notice stays unseen; the page says that openly, and it should keep doing so.
- **The look finds no more than before:** accepted. It isn't sold as better.
- **"One in four sent back for nothing visible":** wrong as the program stands, see point 1. It is 13 of 24.
- **Everything measured is code:** true and shown. My own few tests outside code cover only the reading of messages, not results.
- **The line on helpers in `CLAUDE.md`:** keep it. It is the only place where the answer to G6 reaches the session.

## The intent, line by line

- **What was meant comes first:** served by exact words, the reading of objections and the record. It fails in point 2.
- **Ideas about how are not held:** served; the parts that didn't earn their place went out.
- **The task says what it needs:** served. Nothing sorts work into kinds; money spent is the sign.
- **Enough, and no more:** better than before. Point 1 works against it.
- **It corrects itself:** half. It rests on the person speaking up or on spending. The page says so, except in points 2 and 3.
- **It learns:** little, on purpose: only the person's own words. G5 supports that.

## Three requests walked through

- **Plain question.** Nothing is set off and nothing is added. A short wrong answer passes silently (seen); the page says so.
- **A plan over several weeks.** The record is found and the limits survive a new sitting (seen with real models). Points 2 and 3 bite here, and a rule for this one plan can end up among the lasting wishes.
- **A personal decision nobody can check.** The look can only compare the answer with the person's words and the record, and a cheap answer gets no look. What helps is the instruction to say what is assumed and to go back over all options after a new clue. Nothing more is possible with related models, and the page says that too.

**What could go without loss:** only the question at each dollar, and it costs next to nothing.

## Ten ideas from the list

| Idea | Does the reason hold? |
|---|---|
| 7, no model sees everything | Yes. The effect on bias is shown as open |
| 23, fresh helper with one skill | Yes, open |
| 47, research ends in a decision | Yes, as a method |
| 63, short advice calls | Yes for the tool on offer, which does end in January 2027 for subscriptions (vendor's page opened). `fresh` keeps the wider idea alive |
| 82, break up big skills | Yes, "not now"; there are no skills to break up |
| 96, disagreement decides | Yes. The "no" is limited to one maker's models, the rest open |
| 108, search the record before finishing | Yes. Whether old ones get found is open |
| 124, check unflagged work | Yes, and rightly called important: it is the only way to see silent faults |
| 142, keep failures as tests | Yes |
| 165, person and AI together | Yes |

Outside these ten, "Together" 5 carries the wrong 6 of 24 from point 1.

## Small, no reason to send back

- The "62% more false alarms in a second round" is reported in 2610.01471 as an earlier report's result, not its own. Say "cited in".

## What I ran and opened

- **Ran:** `way/test.py`, 55 of 55. `assemble.py check`: the page matches the files. `edge.py`, all eight cases right. `same_again.sh` and `two_sittings.sh` with real models. My own cases with a stand-in: points 1 to 3, a silent short answer, a quick reply to an objection.
- **Opened, and the numbers stand:** 2611.25760, 2605.29442, 2602.03338, 2602.17037, 2610.35971, 2610.01471 (except as above), 2602.12670, 2605.12978, 2607.08716, 2612.09314, 2603.15401, 2608.14036, 2610.06191, and the vendor's pages on cost, prices, hooks, cloud sessions, the advisor and best practices, and its post on removing over 80% of its standing instructions ("no measurable loss", on its own coding tests).

## What I couldn't check

- Whether any of this gives better results in real use. Nobody has shown it.
- Installing it on the person's own computer, and running it there over weeks.
- The tests by answers A and B; I read their reports but didn't repeat them.
- The 48 real conversations behind the look's test aren't stored. I could recompute the counts, not judge the cases again.
- My model tests are small: 14 messages, ten wishes, one run of each real session.

# After the corrections

I checked `run/packets/round-2/step5/corrected/`: only the four points and whether they broke anything.

**STILL OPEN: one point of four, with two small faults in the same place in `way.py`.** Points 1, 3 and 4 are settled.

| Point | Result | What I saw |
|---|---|---|
| 1. "Untested" alone | **Settled** | The answer goes out, the person gets one line, the session gets the finding with the next message, and it is in the record. That also holds after an objection. The rates on the page are the real ones |
| 2. Objection opening a new sitting | **Not yet** | My old case now works: a look at the first objection, `fresh` at the second, a sitting later. Two faults below |
| 3. Separate pieces | **Settled** | In a real session `way.py each` ran in the background, gave three answers, and its cost reached the counter. With a stand-in: odd file names, a used-up limit, garbage answers and 30 pieces all handled |
| 4. Wording for wishes | **Settled** | Identical to the one in `run/board`; the page gives the right numbers |

**Nothing else broke:** `test.py` 63 of 63, `assemble.py check` matches, all eight cases of `edge.py` right.

## What is still wrong in point 2

**a. One objection can count twice and call `fresh` at once.** This is new, brought in by the correction.
- *How:* until the first answer, every newly opened record has the first message read again. If the first reading has already been taken in, the objection from that same message counts as an "earlier" one.
- *Seen with the stand-in:* one message, two records opened one after the other, and the record says `turn 1: …` and `turn 1: … (again)`; `fresh` was called.
- *Seen with the real cheap model:* given its own first reading as "earlier", it said "again" 6 times out of 6, on two messages.
- *How likely:* in seven real sessions, all seven opened the two records in separate steps. The program recognised both openings in three of them. None called `fresh` wrongly, but only because the second opening came before the first reading was taken in. In one of them the two readings collided and left an error in the log.
- *Change:* read the first message once, against the first record opened. Or let a second reading of the same turn replace the first, and never count an objection from the current turn as earlier.

**b. A record opened with a shortened name isn't recognised.** The program looks for the whole file name in the command.
- *Seen in a real session with Opus:* it opened the record with `cat …/2026-12-25-060938*`. The objection was not read, no look came, and the sitting wasn't linked to the one before. That is one of seven sessions, one of three with Opus.
- The matching itself is older than the correction, but point 2 now depends on it, and the page says such objections count "once their record is opened".
- *Change:* look for the date and time at the start of the name (`2026-12-25-060938`) instead of the whole name.

Once both are changed, a check in `way/test.py` for each is enough: one objection with two records opened a step apart, the first reading taken in between, must count once; and a record opened with `*` must be recognised. **If both pass and the other checks stay right, the whole is a PASS from my side**; nothing else needs to come back to me.

*Small, no reason to hold it:* `each` with a folder that doesn't exist says "0 of 0 answered", which hides a typing error.

*Not checked:* a real session in which (a) actually calls `fresh`; long runs of `each` with many real pieces.
