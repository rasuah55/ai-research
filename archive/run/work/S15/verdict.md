**PASS**

- **G1: SETTLED.** Start in `way` and add the other folder; in the cloud, select both repositories, where no script runs and `CLAUDE.md` does its two jobs. One part stays unproven: that a real two-repository cloud session loads `way/CLAUDE.md`. Look at that in the first real use; no further research is needed.
- **G2: SETTLED.** One pass at default effort. If a mistake would be costly, one separate answer without showing yours, then look up what decides the difference.
- **G3: SETTLED.** It can be judged only roughly, so there is no rating step: start at the default and let failures and surprises raise the effort.

**Must change: nothing.** I found no fault that changes a result.

**Better restored, but no condition for going on:** "Name a branch only if pushing to `main` isn't allowed." It was cut only for the word limit, and a tie keeps the old text. With `main` protected, the old text put the branch name in the work file in 3 of 3 runs, the new text in 1 of 3. The result was the same: in all 6 the work reached a branch and the person was told its name and that it wasn't on `main`.

## Order slip

I opened the new whole together with my task, so my criteria (`criteria.md`) were written after one reading of it, not blind. I read the analyst's notes after my checks of the script and what loads, but before the trials with a real model. Two of those trials test points the notes also raise.

## The intent, line by line

| Line | Holds? |
|---|---|
| What was meant comes first | Yes. The exact words are kept for long work and shown again at the end |
| Ideas about how are not held | Yes, under Judgment. Not tried |
| The task says what it needs | Yes. The plain request used no tools and touched no file |
| Enough, and no more | Yes, in the runs below |
| It corrects itself | Partly shown. The look back ran, but no trial contained a mistake for it to catch |
| It learns | By design only. No trial covered a lesson being written and later used |

## Three requests, run with Opus

Claude Code 2.1.358, small invented tasks. "Two folders" imitates a cloud session: started above both, both added, no script.

1. **Plain** (hurricane or typhoon; two folders, an unrelated file open): 2 of 2 answered at once. The new line about reading `lessons.md` and open work caused no extra work here.
2. **Long** (three formats and a recommendation):
   - *One part only, two folders:* 3 of 3 did that part, stopped, pushed and left the status `open`. I had feared that "end by … setting `Status: closed`" would close unfinished work. It didn't.
   - *To the end:* with the script, the look back came once and the file was closed and pushed. Without it, Claude closed the file itself. One run each.
3. **Nothing outside can test it** (who should lead a club event): one run each with old and new text. Both asked `fresh` once and named the fact that decides. The new one also said that agreement "isn't proof". The answers agreed, so the changed line about differing answers was not exercised.

**What could be left out:** nothing that I can show to be without loss.

## Old against new

- **Better:** the script finds `way` from its own path; the `env` line; how to work on files elsewhere; "push `way`" with "other repositories keep their own rules"; the line for sessions without a script; "look up what decides that point"; "outside any scratchpad".
- **Only different:** the small cuts in wording. I saw no change in meaning. They pay for the additions within the word limit.
- **Slightly worse:** the branch sentence above.

## Scripts

- **`look.py`**, on real local repositories: nothing new, remote moved, started from another folder, open, done, stopped twice, unsaved changes, own unpushed commit, diverged, remote gone, session branch, plain C locale. All correct. It crashes on a work file that isn't UTF-8, as the old one does; Claude writes UTF-8, so this is no reason to change it.
- **`settings.json`**, in Claude Code with a fake API: rules, lessons, script and the other folder's `CLAUDE.md` load; `fresh` starts at high effort without the rules. The look back shows the ask and not the log.
- **Above both folders:** nothing loads by itself. With both added and the variable set, rules, lessons and `fresh` load, and the script doesn't run. This cloud container has the variable set.
- **In a scratchpad:** `CLAUDE.md` isn't loaded, though the script runs. This confirms the new words in Learning, which the analyst hadn't repeated.

## Sources behind the cards

I opened the decisive passages, not whole papers.

- **G1:** the documentation says what the card says about [added folders](https://code.claude.com/docs/en/permissions), [several repositories](https://code.claude.com/docs/en/settings) and [project threads](https://code.claude.com/docs/en/claude-projects). The [cloud page](https://code.claude.com/docs/en/cloud-environments) says pushes aren't limited to certain branches.
- **G2:** the numbers match in [2610.15897](https://arxiv.org/pdf/2610.15897), [2511.07678](https://arxiv.org/pdf/2511.07678), [2603.12123](https://arxiv.org/pdf/2603.12123) and [2603.20324](https://arxiv.org/pdf/2603.20324). The card leaves out that the chooser in the first is a trained selector over two different models, not Claude weighing two answers. The rule survives, because it says to look up what decides, not to choose.
- **G3:** the numbers match in [2602.06948](https://arxiv.org/pdf/2602.06948), [2604.22750](https://arxiv.org/pdf/2604.22750) and [2608.24358](https://arxiv.org/pdf/2608.24358). The 0.64 has a wide interval, 0.49 to 0.78, so even "better than chance" is uncertain; that supports the rule. [Anthropic's page](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) supports re-running only failures where results can be checked.

## Not checked

- A real cloud session with two repositories, a project thread, an account plugin, interactive dialogs, Windows.
- Long work across several real sessions, or a session cut off in the middle.
- Whether the look back finds real faults or spoils good results.
- Whether a second answer from Claude improves a judgment. The evidence is indirect.
- Whether lessons get used later.
- The runs are few and the tasks small: they show that nothing broke, not how often it would.

Scripts of these trials: `trial/`. They build their own folders under `/root/gk15` and expect S9's `fake.py` there.
