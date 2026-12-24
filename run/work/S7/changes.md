# What changed

All three are real faults and all three are fixed. The rest of the page is as it was, apart from one stray space at the end of a line. Without the two scripts it has 699 words by the gatekeeper's way of counting (the first version had 649). Counting every separate mark, such as `>` and `##`, it is 750, against 700 before.

## 1. Work and lessons are now brought in

**In `look.py`:** when a session starts, resumes or is shortened, the script fetches `main` and moves this copy forward to it. It then names unfinished work, so work started elsewhere is listed too. If `CLAUDE.md` or `lessons.md` changed on the way, it tells the session to read that file again. It doesn't rely on the script running before those files are loaded, because I found no stated order in the documentation.

It only moves forward. If this copy has other commits, or unsaved changes in the way, git refuses and leaves the files alone. The script then tells the session that the copy may be behind, and the session merges. The same line appears without a network, a remote or git. The fetch gets 20 seconds at most.

**In `CLAUDE.md`, "Long work":** the session merges the newest `main` before continuing work, and also when a push is rejected because `main` moved on. It keeps both sides' additions and rereads what changed. This covers sessions that have been open for a while, and those where hooks don't run. A branch is named only if pushing to `main` isn't allowed.

## 2. One change at a time

- "Answering": where the person must follow changes, one is made at a time.
- "Learning": `CLAUDE.md` is changed one rule at a time, and the person is told in a sentence.

## 3. Either case

`look.py` ignores case when it reads the status and when it replaces it.

# How it was tested

I took the files out of the corrected page itself and put them in a repository with two copies: "computer" on `main`, "cloud" on its own branch and pushing to `main`. I ran the script with the input a hook gets.

| Case | Result |
|---|---|
| Cloud does part 2, adds a lesson, starts a second work; computer starts | Computer has all three, names both works, says to reread `lessons.md` |
| Nothing new | Only the unfinished work is named |
| Unsaved change to a file that `main` didn't change | Newest version comes in, the change stays |
| Unsaved change to a file that `main` changed too | Nothing touched, warning shown |
| New unsaved file with the same name as one on `main` | Nothing touched, warning shown |
| Commits not yet pushed, `main` not moved | Commits stay, no false warning |
| Push rejected, changes in different files | Warning at start; merging as the text says, then pushing, works and keeps both |
| Push rejected, both added a lesson in the same place | Git reports a conflict; keeping both sides and pushing works |
| Start in the middle of that conflict | File untouched, warning shown |
| No network; no remote; no repository; no git | Warning shown, work still named, no error |
| Server that accepts and never answers | Gives up after 20 seconds, no lock files left |
| `done`, `Done`, `DONE`, `status: DONE` | Look back shown, status becomes `checking`; for the first three I also tried a second stop, which stays silent |
| `Closed` | No longer named |

# What this doesn't show

- I did the merges by hand, following the text. Whether a live session follows it wasn't tested.
- All tests ran on Linux, none on Windows or a Mac.
- When pushing to `main` isn't allowed, work stays on its branch and other copies don't get it by themselves.

# Sources

- [Hooks](https://code.claude.com/docs/en/hooks): `SessionStart` also runs on resume, clear and shortening, and in a terminal session the first prompt waits for it.
- [Cloud environments](https://code.claude.com/docs/en/cloud-environments): a cloud session starts from a fresh clone, some cloud threads run without the repository's hooks, and the cloud doesn't limit which branches a push can update.
