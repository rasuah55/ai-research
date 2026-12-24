# G1: where `way` reaches

## 1. Answer
**Computer:** start in `way` and add the other folder (`claude --add-dir ../other`). Nothing to set up; all four work. To start anywhere, install once per machine: `~/.claude/CLAUDE.md` holding `@/path/way/CLAUDE.md`, a link to `fresh.md` in `~/.claude/agents/`, and the hooks in `~/.claude/settings.json`.

**Cloud:** pick `way` and the other repository when starting. Expect no script; put its two jobs in one `CLAUDE.md` line, and write "Read lessons.md" beside `@lessons.md`.

**Fix `look.py`:** outside `way`, `$CLAUDE_PROJECT_DIR` is the wrong repository. It must find `way` from its own path.

Computer, tried (Rules, Lessons, Helper, Script):

| Setup | R L H S | Cost to set up and keep |
|---|---|---|
| Start in `way`, add other | y y y y | none; other's `CLAUDE.md` needs one `env` line |
| Start in other, `--add-dir way` | n n y n | flag every time |
| …plus `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` | y **n** y n | lessons load only after approving the import |
| …plus `--settings file` with hooks | y n y y | one more file and flag |
| User level | y y y y | three entries per machine; pull |
| Plugin whose start hook prints the rules | y y y y | build and update a plugin; 10,000-character cap |

Cloud, read only:

| Setup | What arrives | Cost |
|---|---|---|
| `way` + other at start | no script; rules and helper probably | none |
| Copy into each repository | all four (one-repository session) | sync every copy; public if the repository is |
| Setup script fetches `way` | needs `way` attached anyway; cached, so goes stale | a script |
| Plugin on the claude.ai account | helper, script, rules via script | build, upload or connect a marketplace |

## 2. Evidence
Opened or run 2026-12-24; docs undated. Trials: Claude Code 2.1.358, `-p`, fake API, so **no model ran**.

1. `--add-dir` loads agents, but `CLAUDE.md` only with the variable, and no hooks [D1]; tried.
2. `@lessons.md` was silently dropped when `way` lay outside the working folder, and loaded once approval was recorded (tried; approval is documented [D2]).
3. Anthropic-hosted sessions with several repositories run no repository hooks [D3, D4].
4. `~/.claude` and user-scope plugins don't reach the cloud [D4].
5. Synced account plugins download into cloud sessions [D5].
6. Project threads load every repository's `CLAUDE.md` and agents, not hooks [D6].

## 3. Against
A plugin is one package for both places, and the only route I found that may carry the script into a two-repository cloud session. Docs say synced hooks load in terminals, but for cloud only that plugins download. If a trial shows the hooks run, it beats the `CLAUDE.md` line.

## 4. Doubts
- No multi-repository cloud session was tried. Whether ordinary (non-project) ones load each `CLAUDE.md` or follow imports is unread.
- This one-repository cloud session did load `CLAUDE.md` and agents (one observation).
- Interactive dialogs were not tried.
- Recommendations are my judgment. User level puts `way` into every session.

## 5. Elsewhere
- Claude Code 2.1.358 refuses to load a `CLAUDE.md` in a scratchpad-like folder, and says so only in the debug log: old-against-new instruction reruns there test nothing (tried).
- A fake API endpoint shows what a setup loads, free.

## Sources
- D1 https://code.claude.com/docs/en/permissions
- D2 https://code.claude.com/docs/en/memory
- D3 https://code.claude.com/docs/en/settings
- D4 https://code.claude.com/docs/en/cloud-environments
- D5 https://code.claude.com/docs/en/plugins/loading
- D6 https://code.claude.com/docs/en/claude-projects
- Hook cap: https://code.claude.com/docs/en/hooks
- Account plugins: https://claude.com/docs/plugins/overview
- Trial scripts: `trial/run.py`, `trial/fake.py` (run outside any scratchpad)
