# Packet 2

## 1
**Finding:** 3. A summary may switch off the search.** Agents given a summary [didn't search on 48 to 89% of questions about the gist; an agent without one, told to retrieve, always searched]. But a bare pointer made Haiku stay on task 16 points less. Our reading, untested: hand over the current state and a pointer, and let code run the search. *Wrong if* agents given both still do worse than with a summary.
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** Our analysis

## 2
**Finding:** Notation.** Over 9,649 runs, file format made [no overall difference to accuracy]. TOON, a compact format, made files 25% smaller but used 38% more tokens, because agents searched more. On short questions, telegram-style input [raised GPT-5.4's cost 18% and Haiku 4.5's 3%]. Don't adopt shorthand by default. Drop unneeded explanation instead.
**Sources:** https://arxiv.org/abs/2602.05447 https://aclanthology.org/2026.emnlp-main.1235.pdf
**Stands under:** What works, what doesn't, and when

## 3
**Finding:** Against: on actual Claude Code bills, a heavy layer raised cost, and a lighter one [saved 2.7%, which a second set of tasks did not confirm]. A rival tool cost 48% more.
**Sources:** https://arxiv.org/abs/2607.12161
**Stands under:** What works, what doesn't, and when

## 4
**Finding:** On open-domain QA with Gemma-2-9B-IT, a plain BGE reranker that keeps whole passages at about 5.4x matched or beat the raw documents on HotpotQA and TriviaQA, while LLMLingua-2 at about 3x lost accuracy on every dataset; but the reranker lost on 2WikiQA (23.8 vs 29.1 raw), so selection is not safe everywhere.
**Sources:** https://arxiv.org/abs/2611.02766
**Stands under:** Table 1 (QA benchmarks, Gemma-2-9B-IT target); reranker-only rows and LLMLingua2 row

## 5
**Finding:** A summary loses exact things first.** After real Claude Code shortenings, the text kept [0% of rare commands and error messages, 4% of numbers, 38% of decisions].
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** In short

## 6
**Finding:** Standing instruction files.** Files written by a model [lowered success 2% and raised cost 23%]. Files written by developers gained 2.4%, which could be chance. Keep only what the model couldn't guess.
**Sources:** https://arxiv.org/abs/2602.11988
**Stands under:** What works, what doesn't, and when

## 7
**Finding:** Rules.** Summaries in real Claude Code sessions kept [76 to 81% of the user's constraints]; limits on process and scope were dropped most. Where the rule sits matters. In the system prompt (the fixed instructions at the top) it did not fade; [given in chat, memory or tool output, violations rose 33 to 50 points]. Claude Code [reloads the main CLAUDE.md after shortening], but sends it as a user message, not as system prompt.
**Sources:** https://arxiv.org/abs/2610.31778 https://arxiv.org/abs/2606.22528 https://code.claude.com/docs/en/context-window
**Stands under:** What works, what doesn't, and when

## 8
**Finding:** "Numbers 4%, commands 0%" comes from [2611.39334], not Compact-Bench. It counts rare strings from one firm's sessions.
**Sources:** https://arxiv.org/abs/2611.39334
**Stands under:** Corrections to the plan

## 9
**Finding:** F6** Diary as data with small patches, plus prepared plans | Partly | Code-held state yes; patches likely; prepared plans untested | `change` | Code should hold and enforce the state. In one case, free rewriting shrank notes [from 18,282 tokens to 122, and accuracy from 66.7 to 57.1].
**Sources:** https://arxiv.org/abs/2510.04618
**Stands under:** What this means for the plan

## 10
**Finding:** Fewer tokens is not the same as less money.** In short Claude Code runs, one tool removed 38% of the tokens in tool output, and [the bill rose 6.8%]. (Tokens are the word pieces models are billed by.) Judge every trick by cost per finished task.
**Sources:** https://arxiv.org/abs/2607.12161
**Stands under:** In short

## 11
**Finding:** Long sessions.** Strong recent models cope better than older advice says, but not everywhere. Single facts were found [up to 900,000 tokens, while counting fell from 10 of 15 to 6 of 15 at 80,000]. Watching for rare events got [2 to 30 times worse past 800,000].
**Sources:** https://openrouter.ai/blog/tutorials/context-rot/ https://arxiv.org/abs/2605.12366
**Stands under:** What works, what doesn't, and when
