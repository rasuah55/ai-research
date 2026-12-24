# Comparison of drafts A and B

## Pick: draft A

A is the better whole. It costs next to nothing on small and middling requests, holds several pieces of work at once, and has no machinery that can go wrong. B has the better parts for long work and hard judgments, but its script charges every job that isn't plain, and has faults.

| Request | Draft A | Draft B |
| :- | :- | :- |
| One line | One step, then stop. Could fail by taking a hard request for an easy one. | The same, with the same risk. But anything beyond one step needs a job file, a commit and an extra turn. |
| Long, over several sessions | Keeps the exact words, and names each piece of work. Fails if the session forgets to reread or compare: only text asks for it. | Best at bringing the ask back. But its script interrupts at almost every pause in unfinished work and asks for the whole reply again. It holds one job at a time, so a second request meets the first one's file. |
| Nothing outside can show whether it is right | A checker reads the finished result and looks for faults. It sees the answer first, so it can be pulled along, or find faults for the sake of it. | A helper answers without seeing the first answer. Better, but only the main session weighs the difference. |

**What I tested.** I ran B's script on sample inputs. It does what B says, but it moves the finished job file *after* the last turn, so nobody commits the move. By my reading, a new cloud copy would then show a finished job as unfinished. The documentation confirms the events and fields it uses ([hooks](https://code.claude.com/docs/en/hooks)).

**What the sources carry.** I opened the abstracts of eight of B's papers and one of these is also A's; for seven I read the full abstract. B quotes their numbers correctly, but three support less than they seem to:

- Rules shown just before the task were broken in 1.7% of runs, against 38.1% from an instruction file ([2612.09551](https://arxiv.org/abs/2612.09551)). This is one open model, and B reminds at the end, not before. It supports a reminder, not B's version of it.
- Fresh review was not clearly better than one look in the same session ([2603.12123](https://arxiv.org/abs/2603.12123)). So neither a checker nor a look back is proven.
- Enforcement hurt when its judgment was wrong ([2609.25686](https://arxiv.org/abs/2609.25686)). A script should therefore show, not judge.

## Taken over from B

- **The script's idea, rebuilt.** It now acts only when long work is called done, and once. It works with several pieces of work, names unfinished ones at the start, and doesn't ask for the whole reply twice. The session closes the file itself, so that is pushed too.
- **"Done when"**, with what outside the session's opinion would show it. This makes a false "done" harder.
- **An independent answer instead of a review.** Seeing an earlier score blocked 48% of corrections in one data set ([2608.25869](https://arxiv.org/abs/2608.25869)). That it also helps here is my inference.
- **Open or run every indispensable piece before building.** A had nothing against the one missing piece that sinks the whole.
- **When to ask:** only if a wrong guess costs more than the question.
- **Later corrections are kept word for word**, next to the first ask.
- **Changing the rules:** try removing one first, and let the session judge the reruns. A had the person choose between unlabelled results, which costs attention.

One helper, `fresh`, now does what A's checker and both drafts' stronger helper did.

## Left out

- **From B:** the job file for every job that isn't plain; the search through old session records, which are lost with the cloud machine; four reruns per change, because neither two nor four can show a small effect.
- **From A:** searching in an opponent's words, the choice between unlabelled results, and the *person / tested / guess* marks, which "Decided" and "open ideas" replace.
- **From both:** the effort setting. Medium is already the default for Opus 5.5 and later ([model configuration](https://code.claude.com/docs/en/model-config)).

## Gaps

**1. Work that lives elsewhere.** A names this as a weakness; neither draft solves it.
- *Question:* When a request concerns files in another repository or folder, which setups make the instructions, lessons, helper and script available, on a computer and in the cloud, and what does each cost to set up and keep?
- *Could change:* where the files live, and whether the script can be relied on. In the cloud, a repository's hooks run only if the session started with that one repository and none was added; some cloud threads skip them ([cloud environments](https://code.claude.com/docs/en/cloud-environments)).
- *Would settle it:* the documentation, and one trial of each setup.

**2. Judgments nothing outside can test.** The drafts disagree here.
- *Question:* For such a judgment, how do one pass, more effort, a second look in the same session, a review by a fresh reader and a separate second answer compare, in the quality of the final answer and in cost?
- *Could change:* what `fresh` is given and when, or whether it is used for this at all.
- *Would settle it:* studies comparing at least two of these on current models at known cost, scored by experts or by answers revealed later.

**3. Seeing what a request needs.** Both rest on the session noticing this, and both call it weak.
- *Question:* How accurately do current models judge, before or during work, how much a request needs, and what changes that accuracy?
- *Could change:* the wording of "Need", when the work file starts, and the starting effort.
- *Would settle it:* studies that compare a model's own estimate with what the task turned out to need, including tasks that look easy and aren't.

## Only use can show

- Whether the look back catches anything or only costs a turn.
- Whether the text is followed, and which lines do nothing.
- Whether lessons get used, and whether 20 is a sensible limit.
- Whether questions come too often or too rarely.
- Whether pushing to `main` works from the cloud sessions the person uses.

## Not verified

I ran the new script by hand: no work, open work, work called done, a second stop, and a new session. Each behaved as intended. I haven't run it inside a live session, nor tried the way of working as a whole.
