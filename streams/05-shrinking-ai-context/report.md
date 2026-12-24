# Shrinking what AI models carry

A model has no memory between calls. Everything it "knows" about the job (rules, tool descriptions, files, earlier steps) is sent again each time. This report asks how to send less without losing judgment.

One fact drives most of it. Text sent before can be **cached**: the provider keeps it and charges much less to read it again. On the newest Claude models a re-read costs [2.5% (Fable 5.2) or 5% (Opus 5.6, Sonnet 5.6) of the normal price](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). Change anything early in the text, and everything after it is paid for in full again.

## In short

- **Fewer tokens is not the same as less money.** In short Claude Code runs, one tool removed 38% of the tokens in tool output, and [the bill rose 6.8%](https://arxiv.org/abs/2607.12161). (Tokens are the word pieces models are billed by.) Judge every trick by cost per finished task.
- **Cut before the strong model reads, not after.** By [our sums](analysis/context_cost.py), having Haiku cut a 50,000-token document to a third before Fable reads it takes the cost over 30 calls from $0.80 to $0.28. Shrinking it even tenfold once Fable has it cached saves about a cent.
- **For connected work, keep one session and only add to it.** Rewriting the history at every step cost [about the same on Sonnet 4.6 and an estimated 31% more on Opus 4.6](https://arxiv.org/abs/2609.35540). Leave automatic shortening at its default. On Haiku, keep every prompt under 100,000 tokens.
- **A summary loses exact things first.** After real Claude Code shortenings, the text kept [0% of rare commands and error messages, 4% of numbers, 38% of decisions](https://arxiv.org/abs/2611.39334).
- **Keep the full record, and make searching it a rule.** With search over the record, agents recalled [81 to 94% of facts, against 22 to 35% from the summary alone](https://arxiv.org/abs/2611.39334).
- **A quote proves the words exist, not that they support the claim.** One model gave verbatim quotes for [98% of its claims, but the quote alone supported every detail for only 37%](https://arxiv.org/abs/2609.15964). With better quotes from the same sources it was 85%.
- **Let code hold the state of a job.** An open model without thinking went from [38% success with a raw log to 55% with a checklist and 98% when code enforced the steps](https://arxiv.org/abs/2609.25686). With thinking on, the gap was 80% to 95%, and 63% to 93% on larger jobs.
- **Don't build a memory layer while the record fits.** On conversations of about 27,000 tokens, sending everything beat plain search by [19 points, and two memory products by 28 and 34](https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md).

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| **C1** Prompt compression | Yes, many tools | Partly | `change` | Pick whole passages before the first read. A word-deleting tool held at 3x [in its authors' test](https://arxiv.org/abs/2310.05736) but [lost about a third on maths at 2.7x](https://arxiv.org/abs/2503.19114) in another. |
| **F3** Workers return claim, quote, location | Yes | Yes, but not enough alone | `change` | Return a short passage with its conditions, let code check the text, then check support separately. [7.8% of findings that passed a gate](https://arxiv.org/abs/2612.23195) were still unsupported. |
| **F4** Fresh calls or one long session | Both common | One session, for connected work | `change` | Opus 5.5 did as well or nearly as well [with full history up to 426,000 tokens](https://arxiv.org/abs/2610.34425), though it cost more than shortening. Independent jobs should get fresh calls. |
| **F5** Effort setting or cap | Built in | Yes | `keep`; level: `test` | Use effort, not a tight cap. Caps lose by cutting answers off: [one open model fell from 70% to 44% at 1,024 tokens](https://arxiv.org/abs/2507.04023). |
| **F6** Diary as data with small patches, plus prepared plans | Partly | Code-held state yes; patches likely; prepared plans untested | `change` | Code should hold and enforce the state. In one case, free rewriting shrank notes [from 18,282 tokens to 122, and accuracy from 66.7 to 57.1](https://arxiv.org/abs/2510.04618). |
| **F7** Prose first, format after | Yes | Only for some models | `change` | Put a reasoning field before the answer field, use a small form, leave room. A second call [recovered most of small models' losses at about twice the tokens](https://arxiv.org/abs/2604.03616). DeepSeek Flash is untested. |
| **F8** Rule to search the full record | Yes | Yes | `keep` | The rule added [5 to 47 points](https://arxiv.org/abs/2611.39334), though three of six results could be chance. Our reading: trigger it by code, not goodwill. |
| **P1** Small index, skills loaded by rule | Yes | Likely | `keep` | Unused tool descriptions were [9 to 31% of cost on short Claude Code tasks](https://arxiv.org/abs/2612.05657). Nobody has directly tested trimming them. Stream 09 owns the choosing. |
| **Y2** WHISPER endings | One team | Partly; older models, not repeated by others | `drop` | Over four maths sets the average cut was [37% and 22% on two open models](https://arxiv.org/abs/2510.10528); on one set, about half on Claude 3.7 and Gemini 2.5 Pro. The effort setting does this job. |

## What works, what doesn't, and when

**Compression and the bill.** The evidence is mixed, so no blanket rule holds.
- For: on one coding test, all 12 ways of trimming an agent's context came out [cheaper (0.64 to 0.99 times)](https://arxiv.org/abs/2609.32961); on a second test, 9 of 12 did. Those are estimated bills on small open models. Clearing old tool results was the good simple choice on one model (0.71 times, success level), but on another, clearing at every step dropped success from 55.7% to 38.7%.
- Against: on actual Claude Code bills, a heavy layer raised cost, and a lighter one [saved 2.7%, which a second set of tasks did not confirm](https://arxiv.org/abs/2607.12161). A rival tool cost 48% more.
- One developer's log shows where money goes: cache writes were 9% of tokens but [54 to 68% of input spending](https://arxiv.org/abs/2612.25352). Edits to early text, such as the tool list, were a main cause. Planned shortenings were about 1%.

**Long sessions.** Strong recent models cope better than older advice says, but not everywhere. Single facts were found [up to 900,000 tokens, while counting fell from 10 of 15 to 6 of 15 at 80,000](https://openrouter.ai/blog/tutorials/context-rot/). Watching for rare events got [2 to 30 times worse past 800,000](https://arxiv.org/abs/2605.12366).

**Shortening.** In Claude Code with Opus 5.5, shortening at 100,800 tokens instead of the default 167,000 [cost 1.7 times as much](https://arxiv.org/abs/2612.05657) on 15 tasks. Shortening at 64,800 also lowered success. Never shortening made no detectable difference. One round can break work: agents lost [between 1 and 14 of 22 repairs](https://arxiv.org/abs/2610.31710), depending on the setup. But GPT-5.4 and Opus 4.6 showed [no drop with many rounds](https://arxiv.org/abs/2610.31778). Partial summaries that keep recent turns word for word [lost far less than full ones](https://arxiv.org/abs/2609.32961).

**Rules.** Summaries in real Claude Code sessions kept [76 to 81% of the user's constraints](https://arxiv.org/abs/2610.31778); limits on process and scope were dropped most. Where the rule sits matters. In the system prompt (the fixed instructions at the top) it did not fade; [given in chat, memory or tool output, violations rose 33 to 50 points](https://arxiv.org/abs/2606.22528). Claude Code [reloads the main CLAUDE.md after shortening](https://code.claude.com/docs/en/context-window), but [sends it as a user message](https://code.claude.com/docs/en/memory), not as system prompt.

**Memory systems.** On a public test, the whole conversation scored [79.9%, plain vector search 60.7%, two memory products 52.1% and 45.8%](https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md) (not peer reviewed). Mem0's own paper also has [full text ahead, 72.9 to 66.9](https://arxiv.org/abs/2504.19413). Plain keyword search [tied with full text and beat three memory systems](https://arxiv.org/abs/2507.05257). Memory does win on [records of 100,000 to 10 million tokens](https://arxiv.org/abs/2510.27246), by its own authors' test. For facts that change, stores that overwrite old values beat vector search ([0.70 to 1.00 against 0.30 to 0.95](https://arxiv.org/abs/2609.05441)), but sending the whole history still scored 1.00.

**Workers' reports.** In two research systems, page summaries written by a model had [0.9 to 15% mistakes; a search service's single answer over all documents had 62%](https://arxiv.org/abs/2608.24306). These are different systems, so it only hints that one document per worker is safer. In all three systems, most errors in the final report arose in the lead (53 to 100%). Citing single sentences by number [worked worse than citing paragraphs](https://arxiv.org/abs/2604.01432) in open models.

**Shorter answers.** Terse drafts scored [91.4% at 40 tokens against 95.8% at 190](https://arxiv.org/abs/2502.18600) with examples shown, but 65.5% against 90.4% without. Running every step at low effort [cost an open model nearly 20%](https://arxiv.org/abs/2603.07915). On questions with fixed answers, asking for terse replies [cut cost 1.4 to 2.4 times on most paid models](https://arxiv.org/abs/2606.24083) and accuracy held. Anthropic warns that [Haiku 5.5 at low effort may skip a search or a check](https://platform.claude.com/docs/en/build-with-claude/effort.md).

**Strict forms (JSON).** On hard maths, Haiku 4.5 fell to [52.5 from 80.7 with a heavy form and a 2,048 cap; 49% of answers were cut off. At 8,192 it reached 84.0](https://arxiv.org/abs/2606.09410). On easy maths it lost nothing. Field order matters too: on easy maths, GPT-4o scored [55.3 answer-first, 95.6 reasoning-first](https://arxiv.org/abs/2610.12056), while Sonnet 4.5 did the opposite there, in JSON only.

**Notation.** Over 9,649 runs, file format made [no overall difference to accuracy](https://arxiv.org/abs/2602.05447). TOON, a compact format, made files 25% smaller than YAML but used 38% more tokens, because each search hit brought back more text and agents searched more. On short questions, telegram-style input [raised GPT-5.4's cost 18% and Haiku 4.5's 3%](https://aclanthology.org/2026.emnlp-main.1235.pdf). Don't adopt shorthand by default. Drop unneeded explanation instead.

**Deleting text by score.** Six tools that drop words, sentences or chunks one by one all [left references pointing at nothing, in up to 60% of cases](https://arxiv.org/abs/2608.04569). Whole passages are safer.

**Letting the model write code instead of calling tools one by one.** Good for large results or many items, bad for small jobs. A vendor measured [58% lower cost on long tasks, but 21 to 38% higher at five items on three of five tasks](https://pydantic.dev/articles/why-code-mode-is-the-future). Haiku 4.5 paid [twice as much per solved task](https://arxiv.org/abs/2612.15434).

**Standing instruction files.** Files written by a model [raised cost by 20 to 23% and changed success by -0.5 to -2%](https://arxiv.org/abs/2602.11988). Files written by developers gained 2.4%. Neither change in success could be told from chance. Keep only what the model couldn't guess.

## Decision table

"Safe amount" is our reading of the evidence, not a guarantee.

| Thing carried | Best way to shrink it | Safe amount | What is lost | When not to |
|---|---|---|---|---|
| Long documents | Cheap model or search picks whole passages before the first read | None proven. 3x was [nearly free on three question sets, but lost 18% on one that joins sources](https://arxiv.org/abs/2611.02766) | Links between passages | Questions that join several sources; short files |
| Tool output | Save to a file, return the needed part and the path | Whatever is not needed next | Details nobody opens later | Output the next steps depend on |
| Old tool results | Clear many at once, rarely | All but recent ones | Evidence for later checks | At every step; near the end of a job |
| Session history | Shorten at a task boundary, keep recent turns and a pointer to the log | The default, except on Haiku | Commands, numbers, reasons, qualifiers | Mid-task; if few calls remain |
| Workers' reports | Claim, short passage, location, conditions | One document per worker | Context around the passage | Judgments that need the whole text |
| State of the job | Code-held fields, small patches | Any size, if the log stays | Whatever has no field | Open-ended thinking |
| Tool list, skills | Load by rule; fix the list at the start | All that go unused | A tool the model didn't know of | Mid-session, since it rebuilds the cache |
| Model's answers | Lower effort; ask for less explanation | One level at a time, tested | Skipped checks | Hard or final decisions; mid-session, as it can rebuild the cache |
| Past conversations | Send all, then plain search | Whole, up to the sizes below | Search misses | Facts that change: keep a current value |

## Cost model

Code: [context_cost.py](analysis/context_cost.py) and [carry_or_fetch.py](analysis/carry_or_fetch.py). List prices of 23 December 2026. Assumed: 20,000 fixed tokens, 3,000 added per call, 10,000 left after shortening.

**When does shortening pay?** Sizes are the whole prompt.

| | Fable 5.2 | Opus 5.6, Sonnet 5.6 | Haiku 5.5 |
|---|---|---|---|
| Cheapest size to shorten at | 153,000 | 118,000 | 93,000 |
| Same, if a call adds 1,000 tokens | 101,000 | 81,000 | 66,000 |
| Same, if a call adds 10,000 | 255,000 | 190,000 | 100,000 (price jump) |
| Same, if 5% of calls miss the cache | 96,000 | 89,000 | 80,000 |
| Calls to earn it back, from 50,000 of history | 64 | 33 | 17 |
| From 150,000 of history | 19 | 10 | 5 |

The curve is flat: on Opus, shortening at 70,000, 100,000 or 150,000 of history changes cost per call by about 8%. So quality should decide, and the Claude Code test above favours the default. Haiku 5.5 is the exception: it charges [five times as much for prompts over 100,000 tokens](https://platform.claude.com/docs/en/about-claude/pricing).

**How the cached price changes the answer** (Opus prices, only the cached price varied):

| Cached price, % of fresh | 100% | 50% | 25% | 10% | 5% | 2.5% | 1% |
|---|---|---|---|---|---|---|---|
| Shorten at | 54,000 | 60,000 | 71,000 | 93,000 | 118,000 | 153,000 | 224,000 |
| Calls to earn it back from 150,000 | 1.7 | 2.1 | 3.0 | 5.7 | 10 | 19 | 46 |

**When to start fresh.** If the next step needs little from before, start fresh. If a model must write a handoff each time, it rarely pays. Over 40 requests on Opus, carrying the history costs about $0.63. Restarting at every request with a 3,000-token written handoff costs $3.16 instead. (New text and answers, paid either way, are left out.) Break-even is a handoff of about 470 tokens on Opus and 230 on Fable. State saved by code avoids the writing cost.

**Rebuilding the cache.** One miss at 150,000 tokens costs $1.50 on Fable, as much as 50 cached re-reads, and $0.75 on Opus, as much as 25.

**Carry or look up?** Fetching one fresh token costs as much as carrying 40 cached ones on Fable, 20 on Opus and Sonnet, 10 on Haiku. If a search brings back 3,000 tokens, carrying the whole record for ten questions is cheaper up to about 20,000 tokens on Fable, 18,000 on Opus and 14,000 on Haiku. If the record is already cached, the limits are 120,000, 60,000 and 30,000. If the cache is always cold, 2,400. An extra request per search, left out here, favours carrying.

## Keep word for word

1. The person's standing rules, limits and approvals, and any withdrawal of one. Put them in the system prompt if you can, else the main CLAUDE.md. Block what must never happen with a hook (code that runs before an action).
2. The current request, with every requirement.
3. Commands, error messages, file paths, names, links and IDs.
4. Numbers with their units, dates and what they were compared with.
5. Qualifiers: "only if", "not tested", "in one study". In one study, [66% of summary distortions were a qualified claim left out altogether](https://aclanthology.org/2026.aacl-long.223.pdf); those that stayed tended to sound more certain.
6. Decisions, the reason, and what was rejected.
7. Where the job stands: done, not done, next.
8. Quotes that carry a claim, with their location.
9. The path to the full log.

Code should copy these. A model should not retype them. In one study, putting rules back word for word (about 47 tokens) took violations [from 30% to 0%](https://arxiv.org/abs/2606.22528).

## Our analysis

**1. Position beats size.** Our reading: 1,000 tokens cost most as model output, next as fresh text, least as cached text. One output token costs as much as 200 cached re-reads on Fable and 100 on Opus. So the order of work is: fewer output tokens, fewer cache breaks, less fresh text, and only then a shorter history. *Wrong if* bills from real sessions show cached reading as the largest part. In [one set of bills](https://arxiv.org/abs/2607.12161) it was 35%, behind writes at 44%, but above output at 10%. So in long sessions history does matter, and the order needs checking on our own logs.

**2. Cheaper caching weakens the case for compression.** When cached text cost 10% of fresh, the cheapest size was about 93,000 tokens. At 2.5% it is 153,000. *Wrong if* the cache misses often: at 5% misses, Fable's figure falls to 96,000.

**3. A summary may switch off the search.** Without a rule to search, agents given a summary [didn't search on 48 to 89% of questions about the gist](https://arxiv.org/abs/2611.39334). A one-line rule cut that to 0 to 24%. But a bare pointer in place of the summary made Haiku stay on task 16 points less. Our reading, untested: hand over the current state and a pointer, and let code run the search. *Wrong if* agents given both still do worse than with a summary.

**4. Quotes are cheap insurance for finding, not for truth.** A 60-token quote carried for 30 calls costs about a tenth of a cent on Fable. Reopening a 10,000-token source costs about 16 cents. The quote pays if it saves one reopening in 160. *Wrong if* leads stop opening sources because a quote looks convincing.

**5. Several "format" losses are cut-off losses.** Tight caps and heavy forms both fail when the answer runs out of room. Check the stop reason before blaming the format. *Wrong if* losses remain with a generous cap, as they did for [GPT-4o-mini (28 points)](https://arxiv.org/abs/2606.09410).

## Tests worth running later

All can run in Claude cloud sessions.

1. **Where does our money go?** Split existing session logs into output, writes and re-reads. About 20 sessions, no new runs. If re-reads exceed half, shorten earlier; if writes do, fix cache breaks first.
2. **Pointer or summary?** Hand over (a) a summary, (b) state plus pointer, (c) the same with a search run by code. 30 finished sessions, 5 questions each. If (c) isn't at least 10 points better than (a), keep the built-in summary.
3. **Quote report or summary report?** Same 40 claims, half subtly wrong. Compare the lead's errors and total cost. If quotes don't cut errors, drop the longer passage.
4. **Effort level for workers.** Haiku 5.5 at low, medium and high on 50 search tasks with known answers, 10 of them with no answer. Take the lowest level that doesn't raise false "not found".
5. **One session or fresh calls?** 20 connected jobs, one session against fresh calls with code-saved state. If fresh calls match on quality and cost less, reverse F4.

## Corrections to the plan

- The figures 86.51 and 23.44 for strict formats are Claude 3 Haiku, an old model, and [60% of its JSON answers could not be read at all](https://arxiv.org/abs/2408.02442). JSON without a strict form scored 86.99.
- The Haiku 4.5 gap came mostly from a heavy form together with a tight cap, not from JSON itself.
- "Numbers 4%, commands 0%" comes from [2611.39334](https://arxiv.org/abs/2611.39334), not Compact-Bench. It counts rare strings from one firm's sessions.
- "17% of rules survive" is an average over [24 setups, ranging from 0 to 98%](https://arxiv.org/abs/2608.11242). It includes plain cutting-off. Don't use it as a forecast.
- WHISPER's "2 to 3 times shorter" is its best case: 3 times on easy maths with one open model, about 2 on one harder set with two commercial ones.
- Haiku 5.5 is cheaper than DeepSeek Flash for fresh input and output; DeepSeek is cheaper only for cached reading.
- The shared timing script ignored Haiku's price jump at 100,000 tokens, so its Haiku advice was wrong.

## Open and unverified

- We found no study comparing quote reports with summaries, or one long session with fresh calls plus handoff on the same tasks.
- Anthropic publishes no accuracy by effort level for the Claude 5 models.
- Nothing tests "plans prepared for scenarios" (part of F6).
- Many key studies use older or open models, one benchmark, or a vendor's own product. The record-search study is by a vendor and scored recall, not finished tasks.
- Our cost model uses list prices and even growth. It leaves out quality, and subscription limits may count tokens differently.
