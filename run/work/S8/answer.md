## Answer

**On a computer, install at user level, once.** It covers every folder with no flags:
- `~/.claude/CLAUDE.md` containing `@/path/to/private/CLAUDE.md`
- the helper linked into `~/.claude/agents/`
- a hook entry in `~/.claude/settings.json` pointing at the script

To keep it, run `git pull`.

**In the cloud, add the private repo to the session.** It costs one selection each time, but the hook won't run. If the hook matters, or you want one install for both places, package a plugin, add its private marketplace at claude.ai, and have a SessionStart hook print the instructions and lessons. Cloud behaviour here is **read, not tried**.

**Tried** (version 2.1.358, headless, one run each, in a cloud container):

| Setup | CLAUDE.md | Lessons | Helper | Hook |
|---|---|---|---|---|
| User level | ✓ | ✓ | ✓ | ✓ |
| Start inside private repo | ✓ | ✓ | ✓ | ✓ |
| `--add-dir` | ✗ | ✗ | ✓ | ✗ |
| + `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` | ✓ | **✗** | ✓ | ✗ |
| Same, import approved | ✓ | ✓ | ✓ | ✗ |
| `additionalDirectories` + variable, in `settings.local.json` | ✗ | ✗ | ✓ | ✗ |
| `@import` from work repo's CLAUDE.md, unapproved | ✗ | ✗ | ✗ | ✗ |
| Plugin | ✗ | ✗ | ✓ | ✓ |
| Plugin + printing hook | ✓ | ✓ | ✓ | ✓ |
| Folder above both repos | ✗* | ✗* | ✗ | ✗ |

\*Both loaded after Claude read a file inside the private repo.

For Claude's instructions: if the private repo sits below the working folder but its rules are missing, read a file in it. That doesn't bring the helper or hook.

## Evidence

1. **Tried:** user level loaded 4 of 4 with Haiku 5.5, Sonnet 5.6 and Opus 5.6. All other rows used Haiku only. 2026-12-24.
2. **Read:** added folders load CLAUDE.md only with the variable. [Permissions][p]
3. **Read:** an Anthropic-hosted cloud session with several repositories runs no repo hooks. [Settings][s]
4. **Read:** project threads load each repo's CLAUDE.md and helpers, but no hooks. [Projects][j]
5. **Read:** plugins enabled on your claude.ai account load in cloud sessions. [Plugin loading][l] Private GitHub marketplaces are supported. [Plugins][c]
6. **Read:** hook output over 10,000 characters is replaced by a file path and a preview of up to 2,000. [Hooks][h]

## Against it

A plugin is one package for both places and updates from its repository. It's the better choice if you use the cloud often. It costs restructuring the repo, and growing lessons can hit the 10,000 cap.

## Doubts

- I did not try a real cloud session with two repos, a synced plugin or a setup script. That an ordinary two-repo session loads CLAUDE.md is my inference. This container sets the variable above, and the docs don't say this plainly for non-project sessions. Check with `/memory` the first time.
- A [setup script][e] can write `~/.claude/CLAUDE.md`. Whether a helper or hook written that way works is untested.
- Interactive mode may prompt where headless mode silently skipped.
- The text loaded costs the same context however it arrives, and `@import` saves none. Keep the lessons short.
- Ranking user level first is my judgment.

## Elsewhere

- CLAUDE.md files in a session's scratchpad folder are silently not loaded (tried), so trials there falsely show nothing.
- Explore and Plan helpers [skip CLAUDE.md][a], so repeat essential rules when delegating.

## Sources

I read the relevant sections, not every page in full.

[p]: https://code.claude.com/docs/en/permissions
[s]: https://code.claude.com/docs/en/settings
[j]: https://code.claude.com/docs/en/claude-projects
[l]: https://code.claude.com/docs/en/plugins/loading
[c]: https://claude.com/docs/plugins/overview
[h]: https://code.claude.com/docs/en/hooks
[e]: https://code.claude.com/docs/en/cloud-environments
[a]: https://code.claude.com/docs/en/sub-agents

- [Permissions](https://code.claude.com/docs/en/permissions)
- [Settings](https://code.claude.com/docs/en/settings)
- [Projects](https://code.claude.com/docs/en/claude-projects)
- [Plugin loading](https://code.claude.com/docs/en/plugins/loading)
- [Plugins](https://claude.com/docs/plugins/overview)
- [Hooks](https://code.claude.com/docs/en/hooks)
- [Cloud environments](https://code.claude.com/docs/en/cloud-environments)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Memory](https://code.claude.com/docs/en/memory)
