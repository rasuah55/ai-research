SEND BACK

The pick, the structure and the script can stay. Two faults would change results and one small one is worth fixing with them. All three are short edits. By my count the page has 649 words without the two scripts, so there is room under 700.

## What must change

**1. Work and lessons go out, but nothing brings them in.**
The text says to push to `main` after each part. Nowhere does it say to get the newest version first.
- *Evidence:* I made two copies of one repository, as a computer and a cloud session would have. After the cloud copy did part 2, added a lesson and started a second piece of work, the computer copy still said "part 1 done", had only the old lesson, and its start script didn't name the second piece. Redoing part 2 there led to a rejected push.
- *Effect:* "continue *name*" on the computer can start from old notes, repeat finished work or miss the work altogether. For a rejected push the page says only "name the branch in your reply", which hands a git chore to the person.
- *Needed:* the copy is brought up to date before work or lessons are read. If a push is rejected because `main` has moved on, the session combines the two versions itself and pushes again. It names a branch only when pushing to `main` is not allowed. Mind that `lessons.md` is loaded at launch, so a later update must be read again to count in that session.

**2. "Too much changes at once" has been dropped.**
Both drafts dealt with this. A: "Where they must follow along, change one thing at a time." B: "Make one change at a time and tell the person in a sentence." The first version has neither, and the comparison doesn't list either as left out. "Say so" now covers a new lesson, but not a change to `CLAUDE.md`.
- *Effect:* the task says the person loses track when too much changes at once. As written, a session may change several rules of the way of working in one go without telling them. Bundled changes also can't be told apart in the rerun.
- *Needed:* one change at a time where the person must follow, and in `CLAUDE.md` itself, with one sentence to the person about it.

**3. A capital letter switches off the look back (small).**
- *Evidence:* with `Status: Done`, the script did nothing at the stop, and it would go on naming the work as unfinished in every later session. No message says so.
- *Needed:* the script accepts either case, both when it reads the status and when it replaces it.

## What I checked and found sound

**The pick.** Before opening the analysis I picked B, narrowly, for its script and its "done when" list (`before.md`). The reasons for A hold up all the same, and the first version takes over both of those parts. I ran B's script: it interrupts again at a later stop while the work is still open, it holds only one job, and it moves the finished file only at the very last stop, after which nobody commits the move.

**The intent.** Apart from fault 2 I found nothing lost or swapped for something easier. A one-step request still gets one step. Additions that are in neither draft, such as the status line and `fresh` as a single helper, are explained or harmless.

**The script.** The settings are valid JSON. The script behaved as described with no `work` folder, with open, done, checking and closed work, with several files at once, and at a second stop. It asks once per piece of work.

**The sources the choice hangs on.**
- [2612.09551](https://arxiv.org/abs/2612.09551), [2603.12123](https://arxiv.org/abs/2603.12123), [2609.25686](https://arxiv.org/abs/2609.25686) and [2608.25869](https://arxiv.org/abs/2608.25869): the abstracts say what the comparison says, limits included.
- [Hooks](https://code.claude.com/docs/en/hooks): the start and stop events work as used, also after a conversation is shortened.
- [Subagents](https://code.claude.com/docs/en/sub-agents): `effort` and `omitClaudeMd` exist and do what is claimed.
- [Model configuration](https://code.claude.com/docs/en/model-config): medium is the default for Opus 5.5 and later.
- [Cloud environments](https://code.claude.com/docs/en/cloud-environments): the limits on hooks are as stated. The page also says the cloud doesn't restrict which branches a push can update.

## The gaps

All three would change results, none hints at its answer, and I see no more important one missing. Final wording, unchanged:

1. When a request concerns files in another repository or folder, which setups make the instructions, lessons, helper and script available, on a computer and in the cloud, and what does each cost to set up and keep?
2. For a judgment that nothing outside can test, how do one pass, more effort, a second look in the same session, a review by a fresh reader and a separate second answer compare, in the quality of the final answer and in cost?
3. How accurately do current models judge, before or during work, how much a request needs, and what changes that accuracy?

## What I couldn't check

- The way of working inside a live session: whether the text is followed, and whether the look back helps.
- Whether a cloud session really pushes to `main` when the text asks it to. The documentation describes each session as working on its own branch.
- Whether the command `python3` exists on the person's computer. Without it the script won't run there.
- The papers beyond their abstracts.
