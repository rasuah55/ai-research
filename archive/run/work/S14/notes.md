# Notes, S14

## How A and B compare

- **G1.** They agree on nearly everything, but from the same documentation and the same kind of trial, so agreement adds little. I opened the pages and reran the trial script. They differ on the first choice: A installs at user level, B starts in `way`. Both work. B's needs no installation and fits the existing rule that every session starts in `way`, so it wins; that is a judgment.
- **G2.** They share four sources (2603.12123, 2604.26106, 2511.07678, 2610.01471). A prefers a separate answer, B prefers a better model or more effort first. `fresh` is both: a separate answer at `high`, while Opus 5.5 and later start at [`medium`](https://code.claude.com/docs/en/model-config) in Claude Code. A says no study compares a separate answer with a review. B's source 2610.15897 does, though B reports only its other result: choosing between independent answers beat review at the same number of calls.
- **G3.** They share three sources (2602.06948, 2604.22750, 2512.24661) and reach the same answer. A's advice to start with the cheapest usual model is weak here: by A's own sum it saves about 4 cents in 72 and needs a perfect check. Nothing supports B's line "Feeling sure is not a check", as B says.

## Attacks on the better answers

- **G1:** it fails if a two-repository cloud session doesn't load `way/CLAUDE.md`. The documentation says such a session starts above the clones. In my trial a session there loaded nothing by itself, and loaded instructions, lessons and helper once both folders were added with the variable set. This cloud container has the variable set. Whether a two-repository session adds the folders is not confirmed.
- **G2:** the selector in 2610.15897 is a trained estimator over two different models, not Claude weighing its own answer against another. The rule therefore says to look up what decides, not to choose. In 2511.07678 only confident updates replaced the average. For three copies of Opus, picking the best was at chance (0.512) in 2603.20324, so a second answer without new evidence may be worth nothing.
- **G3:** newer models may judge better; the success studies stop at Opus 4.5. The rule doesn't depend on that, because it reacts to what happens.

## Changed lines, with reasons

| Line | Change | Reason |
|---|---|---|
| What exists | How to work on files elsewhere | G1 |
| `settings.json` | `env` line | Without it the other folder's `CLAUDE.md` is silently missing (trials 2 and 2c) |
| `look.py` | Finds `way` from its own path; the description is now a comment | With the old line, a start from another repository made the script fetch and merge there, and miss unfinished work |
| Long work | "push `way` to `main`; other repositories keep their own rules" | G1: the old line could be read as pushing to `main` anywhere |
| Long work | What to do where no script runs | G1. `closed` is set directly; a file left on `done` would trigger the look back in a later, unrelated session |
| Long work | "Name a branch only if…" removed | Word limit. The cloud's [proxy doesn't limit which branch is pushed](https://code.claude.com/docs/en/cloud-environments). Where `main` is protected, this guidance is now missing |
| Finishing | "A difference shows where to look" became "Where the answers differ, look up what decides that point" | G2 |
| Learning | Reruns "outside any scratchpad" | Both G1 answers found that a `CLAUDE.md` there isn't loaded. I did not repeat that |

**Shortened only to stay within 700 words, meaning kept:** what the person does; small cuts in Meaning, Knowledge, Judgment, Long work, Going wrong, Finishing and Learning. "Try removing a rule first" now stands before the rerun. No card asked for these, so the gatekeeper may prefer the old wording.

**Looked at and left alone:** Need, Helpers, Going wrong (its substance), `fresh.md`, Opus as the model, no effort setting.

Length: 695 words, not counting the JSON, the Python and bare symbols.

## Conflicts, and what would settle them

1. **The script's look back against G2.** A repeated look in the same session did worse in one small study of planted errors. The look back shows the ask again and allows only faults that can be shown. To settle it: the same finished long tasks with and without it, counting lapses found and good results spoiled.
2. **"Work it out separately" against Anthropic's advice** that [fresh verifiers](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) tend to beat self-critique on long tasks. That compares a review with self-critique, not with a separate answer, so they don't contradict. To settle which is better: Claude reviewing against Claude answering separately, on judgments whose outcome is later known.
3. **Low effort first, failures again at high, against starting at the default.** The saving is real where a dependable check exists. The whole can't assume one, so it stays at the default.

## Tested

- All trials of S9 again, with the same results as in the answers' tables.
- `look.py`, old and new, called directly with a real local remote: start, stop, stop again, closed, offline, project folder set to `way` and to another repository. The new one passes all; the old one fails from another repository.
- `settings.json` and `look.py` as they stand in `whole.md`, in Claude Code 2.1.358 with a fake API: in `way` alone and with another folder added. The hooks ran, the look back came once and reached the request, rules and lessons loaded, and the helper started without the rules.
- **Not tested:** how a real model follows the changed text, a real cloud session with two repositories, project threads, plugins, interactive dialogs, Windows.

I read the decisive passages of the sources, not whole papers. MIRROR, The Riddle Riddle, MarketBench, StopLoss, Timeout Cascades, Evaluating Escalation Signals and the BTF-3 page were not opened, and nothing here rests on them.

## What new evidence could still change an answer

- **G1:** one real cloud session with `way` and a second repository: do instructions, lessons and helper load? And does an account plugin's hook run there? If it does, the plugin could replace the "run no script" line.
- **G2:** none that is likely to be found by reading. Only an own test on Claude would, with judgments whose outcome is known later.
- **G3:** none. A better estimate by newer models would not change the rule.
