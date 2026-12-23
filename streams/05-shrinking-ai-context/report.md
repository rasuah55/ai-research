# Shrinking what AI models carry

A model has no memory between calls. Everything it "knows" about the job (rules, tool descriptions, files, earlier steps) is sent again each time. This report asks how to send less without losing judgment.

One fact drives most of it. Text sent before can be **cached**: the provider keeps it and charges much less to read it again. On the newest Claude models a re-read costs [2.5% (Fable 5.2) or 5% (Opus 5.6, Sonnet 5.6) of the normal price](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). Change anything early in the text, and everything after it is paid for in full again.

## In short

- **Fewer tokens is not the same as less money.** Squeezing tool output in Claude Code removed 38% of its tokens, and [the bill rose 6.8%](https://arxiv.org/abs/2607.12161). (Tokens are the word pieces models are billed by.) Judge every trick by cost per finished task.
- **Cut before the strong model reads, not after.** By [our sums](analysis/context_cost.py), having Haiku cut a 50,000-token document to 5,000 before Fable reads it takes the cost over 30 calls from $0.80 to $0.09. Cutting it once it is cached saves about a cent.
- **For connected work, keep one session and only add to it.** Shorten it rarely: around 100,000 tokens on Opus or Sonnet, 130,000 on Fable, always under 100,000 on Haiku (our sums). Rewriting the history at every step [cost 31% more on Opus 4.6](https://arxiv.org/abs/2609.35540).
- **A summary loses exact things first.** After real Claude Code shortenings, the text kept [0% of rare commands and error messages, 4% of numbers, 38% of decisions](https://arxiv.org/abs/2611.39334).
- **Keep the full record, and make searching it a rule.** With search over the record, agents recalled [81 to 94% of facts, against 22 to 35% from the summary alone](https://arxiv.org/abs/2611.39334).
- **A quote proves the words exist, not that they support the claim.** One model gave verbatim quotes for [98% of its claims, but only 37% were fully supported](https://arxiv.org/abs/2609.15964).
- **Let code hold the state of a job.** In one test success rose from [0.38 with a raw log to 0.55 with a checklist and 0.98 when code enforced the steps](https://arxiv.org/abs/2609.25686).
- **Don't build a memory layer while the record fits.** Whole conversations beat three memory methods by [19 points or more](https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md).

## What this means for the plan

| Idea | Already done elsewhere? | Does it hold up? | Verdict | Why |
|---|---|---|---|---|
| **C1** Prompt compression | Yes, many tools | Partly | `change` | Select whole passages before the first read. Word-deleting tools held at 3x and then [fell from 70 to 62 at 5x and 57 at 7x](https://arxiv.org/abs/2310.05736). |
| **F3** Workers return claim, quote, location | Yes | Yes, but not enough alone | `change` | Return a short passage with its conditions, let code check the text, then check support separately. [7.8% of findings that passed a gate](https://arxiv.org/abs/2612.23195) were still unsupported. |
| **F4** Fresh calls or one long session | Both common | One session, for connected work | `change` | Opus 5.5 did as well or nearly as well [with full history up to 426,000 tokens](https://arxiv.org/abs/2610.34425), though it cost more than shortening. Independent jobs should get fresh calls. |
| **F5** Effort setting or cap | Built in | Yes | `keep`; level: `test` | Use effort, not a tight cap. Caps lose by cutting answers off: [72% to 44% at 1,024 tokens](https://arxiv.org/abs/2507.04023). |
| **F6** Diary as data with small patches, plus prepared plans | Partly | Patches yes; prepared plans untested | `change` | Code should hold and enforce the state. Free rewriting once shrank notes [from 18,282 tokens to 122, and accuracy from 66.7 to 57.1](https://arxiv.org/abs/2510.04618). |
| **F7** Prose first, format after | Yes | Only for some models | `change` | Put a reasoning field before the answer field, use a small form, leave room. A second call [recovered small models' losses at about twice the tokens](https://arxiv.org/abs/2604.03616). DeepSeek Flash is untested. |
| **F8** Rule to search the full record | Yes | Yes | `keep` | The rule added [5 to 47 points](https://arxiv.org/abs/2611.39334), though three of six results could be chance. Trigger it by code, not goodwill. |
| **P1** Small index, skills loaded by rule | Yes | Likely | `keep` | Unused tool descriptions were [9 to 31% of cost on short Claude Code tasks](https://arxiv.org/abs/2612.05657). Nobody has directly tested trimming them. Stream 09 owns the choosing. |
| **Y2** WHISPER endings | One team | Maths only | `drop` | Average cut was [37% on one model and 22% on another](https://arxiv.org/abs/2510.10528), not 2 to 3 times. The effort setting does this job. |

## What works, what doesn't, and when

**Compression and the bill.** The evidence is mixed, so no blanket rule holds.
- For: across 12 ways of trimming a coding agent's context, all came out [cheaper (0.64 to 0.99 times)](https://arxiv.org/abs/2609.32961). Those are estimated bills on three small open models. Clearing old tool results was the good simple choice on one model (0.71 times, success level), but on another, clearing at every step dropped success from 55.7% to 38.7%.
- Against: on actual Claude Code bills, a heavy layer raised cost, and a lighter one [saved 2.7%, which a second set of tasks did not confirm](https://arxiv.org/abs/2607.12161). The same kind of tool cost 48% more on Claude Code and 12.5% less on Codex.
- One developer's log shows where money goes: cache writes were 9% of tokens but [54 to 68% of input spending](https://arxiv.org/abs/2612.25352). Edits to early text, such as the tool list, were a main cause. Planned shortenings were about 1%.

**Long sessions.** Strong recent models cope better than older advice says, but not everywhere. Single facts were found [up to 900,000 tokens, while counting fell from 10 of 15 to 6 of 15 at 80,000](https://openrouter.ai/blog/tutorials/context-rot/). Watching for rare events got [2 to 30 times worse past 800,000](https://arxiv.org/abs/2605.12366).

**Shortening.** One round can break work: agents lost [between 1 and 14 of 22 repairs](https://arxiv.org/abs/2610.31710), depending on the setup. But GPT-5.4 and Opus 4.6 showed [no drop with many rounds](https://arxiv.org/abs/2610.31778). Partial summaries that keep recent turns word for word [lost far less than full ones](https://arxiv.org/abs/2609.32961).

**Rules.** Real Claude Code sessions kept [about 81% of the user's constraints](https://arxiv.org/abs/2610.31778) through shortening; limits on process and scope were dropped most. Where the rule sits matters. In the system message (the fixed instructions at the top) it did not fade; [given in chat, memory or tool output, violations rose 33 to 50 points](https://arxiv.org/abs/2606.22528). Claude Code reloads the main CLAUDE.md after shortening, but [rules in subfolders are not reloaded at once](https://code.claude.com/docs/en/context-window).

**Memory systems.** On a public test, the whole conversation scored [79.9%, plain vector search 60.7%, two memory products 52.1% and 45.8%](https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md) (not peer reviewed). Mem0's own paper also has [full text ahead, 72.9 to 66.9](https://arxiv.org/abs/2504.19413). Plain keyword search [tied with full text and beat three memory systems](https://arxiv.org/abs/2507.05257). Memory does win in two cases: facts that change over time ([0.70 to 1.00 against 0.30 to 0.95](https://arxiv.org/abs/2609.05441)) and [records of 100,000 to 10 million tokens](https://arxiv.org/abs/2510.27246), the latter from the memory system's own authors.

**Workers' reports.** One worker per document made [3.8% errors, against 62% when one summary covered all documents](https://arxiv.org/abs/2608.24306). Most final errors then arose in the lead. Warning: single-sentence quotes [attribute worse than longer passages](https://arxiv.org/abs/2604.01432).

**Shorter answers.** Terse drafts scored [91.4% at 40 tokens against 95.8% at 190](https://arxiv.org/abs/2502.18600) with examples shown, but 65.5% against 90.4% without. Running every step at low effort [cost an open model nearly 20%](https://arxiv.org/abs/2603.07915). Anthropic warns that [Haiku 5.5 at low effort may skip a search or a check](https://platform.claude.com/docs/en/build-with-claude/effort.md).

**Strict forms (JSON).** Haiku 4.5 fell to [52.5 from 80.7 with a heavy form and a 2,048 cap; 49% of answers were cut off. At 8,192 it reached 84.0](https://arxiv.org/abs/2606.09410). Field order matters too: GPT-4o scored [55.3 answer-first, 95.6 reasoning-first](https://arxiv.org/abs/2610.12056). Sonnet 4.5 went the other way.

**Notation.** Over 9,649 runs, file format made [no overall difference to accuracy](https://arxiv.org/abs/2602.05447). TOON, a compact format, made files 25% smaller but used 38% more tokens, because agents searched more. Telegram-style input [raised GPT-5.4's cost 18% and Haiku 4.5's 3%](https://aclanthology.org/2026.emnlp-main.1235.pdf). Don't adopt shorthand by default. Drop unneeded explanation instead.

**Letting the model write code instead of calling tools one by one.** Good for large results or many items, bad for small jobs. A vendor measured [58% lower cost on long tasks and 21 to 38% higher at five items](https://pydantic.dev/articles/why-code-mode-is-the-future). Haiku 4.5 paid [twice as much per solved task](https://arxiv.org/abs/2612.15434).

**Standing instruction files.** Files written by a model [lowered success 2% and raised cost 23%](https://arxiv.org/abs/2602.11988). Files written by developers gained 2.4%, which could be chance. Keep only what the model couldn't guess.

## Decision table

"Safe amount" is our reading of the evidence, not a guarantee.

| Thing carried | Best way to shrink it | Safe amount | What is lost | When not to |
|---|---|---|---|---|
| Long documents | Cheap model or search picks whole passages before the first read | About 3x | Links between passages | Questions that join several sources; short files |
| Tool output | Save to a file, return the needed part and the path | Whatever is not needed next | Details nobody opens later | Output the next steps depend on |
| Old tool results | Clear many at once, rarely | All but recent ones | Evidence for later checks | At every step; near the end of a job |
| Session history | Shorten at a task boundary, keep recent turns and a pointer to the log | See the cost model | Commands, numbers, reasons, qualifiers | Mid-task; if few calls remain |
| Workers' reports | Claim, short passage, location, conditions | One document per worker | Context around the passage | Judgments that need the whole text |
| State of the job | Code-held fields, small patches | Any size, if the log stays | Whatever has no field | Open-ended thinking |
| Tool list, skills | Load by rule; fix the list at the start | All that go unused | A tool the model didn't know of | Mid-session, since it rebuilds the cache |
| Model's answers | Lower effort; ask for less explanation | One level at a time, tested | Skipped checks | Hard or final decisions |
| Past conversations | Nothing, then plain search | Whole, up to the sizes below | Search misses | Facts that change: keep a current value |

## Cost model

Code: [context_cost.py](analysis/context_cost.py) and [carry_or_fetch.py](analysis/carry_or_fetch.py). List prices of 23 December 2026. Assumed: 20,000 fixed tokens, 3,000 added per call, 10,000 left after shortening.

**When does shortening pay?**

| | Fable 5.2 | Opus 5.6, Sonnet 5.6 | Haiku 5.5 |
|---|---|---|---|
| Cheapest size to shorten at | 133,000 | 98,000 | 73,000 |
| Same, if 5% of calls miss the cache | 76,000 | 69,000 | 60,000 |
| Same, if 10,000 tokens must be reopened | 155,000 | 116,000 | 89,000 |
| Calls needed to earn it back, from 50,000 | 64 | 33 | 17 |
| From 150,000 | 19 | 10 | 5 |

Haiku 5.5 charges [five times as much for prompts over 100,000 tokens](https://platform.claude.com/docs/en/about-claude/pricing), so never cross that line.

**How the cached price changes the answer** (Opus prices, only the cached price varied):

| Cached price, % of fresh | 100% | 50% | 25% | 10% | 5% | 2.5% | 1% |
|---|---|---|---|---|---|---|---|
| Shorten at | 34,000 | 40,000 | 51,000 | 73,000 | 98,000 | 133,000 | 204,000 |
| Calls to earn it back from 150,000 | 1.7 | 2.1 | 3.0 | 5.7 | 10 | 19 | 46 |

**When to start fresh.** If the next step needs little from before, start fresh. If a model must write a handoff each time, it rarely pays. For 40 steps, one Opus session costs about $0.63; 40 fresh calls each needing a 3,000-token written handoff cost $3.16. Break-even is a handoff of about 470 tokens on Opus and 230 on Fable. State saved by code, not written by a model, avoids that cost.

**Rebuilding the cache.** One miss at 150,000 tokens costs $1.50 on Fable, as much as 50 cached re-reads, and $0.75 on Opus, as much as 25.

**Carry or look up?** Fetching one fresh token costs as much as carrying 40 cached ones on Fable, 20 on Opus and Sonnet, 10 on Haiku. If a search brings back 3,000 tokens, carrying the whole record is cheaper up to about 120,000, 60,000 and 30,000 tokens. That holds only while the cache is warm. Cold, the limit is about 2,400.

## Keep word for word

1. The person's standing rules, limits and approvals, and any withdrawal of one. Put them in the system message or main CLAUDE.md, not in chat.
2. The current request, with every requirement.
3. Commands, error messages, file paths, names, links and IDs.
4. Numbers with their units, dates and what they were compared with.
5. Qualifiers: "only if", "not tested", "in one study". In one study, [66% of summary distortions were a dropped qualifier](https://aclanthology.org/2026.aacl-long.223.pdf).
6. Decisions, the reason, and what was rejected.
7. Where the job stands: done, not done, next.
8. Quotes that carry a claim, with their location.
9. The path to the full log.

Code should copy these. A model should not retype them. In one study, putting rules back word for word (about 47 tokens) took violations [from 30% to 0%](https://arxiv.org/abs/2608.11242).

## Our analysis

**1. Position beats size.** Our reading: 1,000 tokens cost most as model output, next as fresh text, least as cached text. One output token costs as much as 200 cached re-reads on Fable and 100 on Opus. So the order of work is: fewer output tokens, fewer cache breaks, less fresh text, and only then a shorter history. *Wrong if* bills from real sessions show cached reading as the largest part. In [one set of bills](https://arxiv.org/abs/2607.12161) it was 35%, behind writes at 44%, but above output at 10%. So in long sessions history does matter, and the order needs checking on our own logs.

**2. Cheaper caching weakens the case for compression.** When cached text cost 10% of fresh, shortening paid from about 73,000 tokens. At 2.5% it pays from 133,000. Older advice was right for its prices. *Wrong if* the cache misses often: at 5% misses, Fable's figure falls to 76,000.

**3. A summary may switch off the search.** Agents given a summary [didn't search on 48 to 89% of questions about the gist; the agent without one searched every time](https://arxiv.org/abs/2611.39334). But a bare pointer made Haiku stay on task 13 to 16 points less. Our reading: hand over the current state and a pointer, and let code run the search. *Wrong if* agents given state and pointer still answer from the state alone.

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

- The figures 86.51 and 23.44 for strict formats are Claude 3 Haiku, an old model, and [60% of the failures were unreadable output](https://arxiv.org/abs/2408.02442). JSON without a strict form scored 86.99.
- The Haiku 4.5 gap came from a heavy form together with a tight cap, not from JSON itself.
- "Numbers 4%, commands 0%" comes from [2611.39334](https://arxiv.org/abs/2611.39334), not Compact-Bench. It counts rare strings from one firm's sessions.
- "17% of rules survive" is an average over [24 setups, ranging from 6.7 to 98%](https://arxiv.org/abs/2608.11242). It includes plain cutting-off. Don't use it as a forecast.
- WHISPER's "2 to 3 times shorter" is its best case on easy maths.
- Haiku 5.5 is cheaper than DeepSeek Flash for fresh input and output; DeepSeek is cheaper only for cached reading.
- The coordinator's timing script ignored Haiku's higher price above 100,000 tokens, so its Haiku advice was wrong.

## Open and unverified

- We found no study comparing quote reports with summaries, or one long session with fresh calls plus handoff on the same tasks.
- Anthropic publishes no accuracy by effort level for the Claude 5 models.
- Nothing tests "plans prepared for scenarios" (part of F6).
- Many key studies use older or open models, one benchmark, or a vendor's own product. The record-search study is by a vendor and scored recall, not finished tasks.
- Our cost model uses list prices and even growth. It leaves out quality, and subscription limits may count tokens differently.
