# Packet 4

## 1
**Finding:** The CTXAgent 49% and 34% savings are across harnesses, and the 49% is against a Claude Code default that never auto-compacted for Opus 5.5 and grew to 277k tokens.
**Sources:** https://arxiv.org/abs/2610.34425
**Stands under:** 4.2 Harness comparison

## 2
**Finding:** A quote proves the words exist, not that they support the claim.** One model gave verbatim quotes for [98% of its claims, but the quote alone supported every detail for only 37%]. With better quotes from the same sources it was 85%.
**Sources:** https://arxiv.org/abs/2609.15964
**Stands under:** In short

## 3
**Finding:** F3** Workers return claim, quote, location | Yes | Yes, but not enough alone | `change` | Return a short passage with its conditions, let code check the text, then check support separately. [7.8% of findings that passed a gate] were still unsupported.
**Sources:** https://arxiv.org/abs/2612.23195
**Stands under:** What this means for the plan

## 4
**Finding:** F4** Fresh calls or one long session | Both common | One session, for connected work | `change` | Opus 5.5 did as well or nearly as well [with full history up to 426,000 tokens], though it cost more than shortening. Independent jobs should get fresh calls.
**Sources:** https://arxiv.org/abs/2610.34425
**Stands under:** What this means for the plan

## 5
**Finding:** For connected work, keep one session and only add to it.** Rewriting the history at every step cost [about the same on Sonnet 4.6 and an estimated 31% more on Opus 4.6]. Leave automatic shortening at its default. On Haiku, keep every prompt under 100,000 tokens.
**Sources:** https://arxiv.org/abs/2609.35540
**Stands under:** In short

## 6
**Finding:** Y2** WHISPER endings | One team | Partly; older models, not repeated by others | `drop` | Average cut on maths was [37% on one model and 22% on another], not 2 to 3 times. The effort setting does this job.
**Sources:** https://arxiv.org/abs/2510.10528
**Stands under:** What this means for the plan

## 7
**Finding:** Long documents | Cheap model or search picks whole passages before the first read | None proven. 3x was [nearly free on three question sets, but lost 18% on one that joins sources] | Links between passages | Questions that join several sources; short files
**Sources:** https://arxiv.org/abs/2611.02766
**Stands under:** Decision table

## 8
**Finding:** One fact drives most of it. Text sent before can be **cached**: the provider keeps it and charges much less to read it again. On the newest Claude models a re-read costs [2.5% (Fable 5.2) or 5% (Opus 5.6, Sonnet 5.6) of the normal price]. Change anything early in the text, and everything after it is paid for in full again.
**Sources:** https://platform.claude.com/docs/en/build-with-claude/prompt-caching
**Stands under:** Shrinking what AI models carry

## 9
**Finding:** Memory systems.** On a public test, the whole conversation scored [79.9%, plain vector search 60.7%, two memory products 52.1% and 45.8%] (not peer reviewed). Mem0's own paper also has [full text ahead, 72.9 to 66.9]. Plain keyword search [tied with full text and beat three memory systems]. Memory does win in two cases: facts that change over time ([0.70 to 1.00 against 0.30 to 0.95]) and [records of 100,000 to 10 million tokens], the latter from the memory system's own authors.
**Sources:** https://raw.githubusercontent.com/Hagraeso/narva-memory-bench/main/README.md https://arxiv.org/abs/2504.19413 https://arxiv.org/abs/2507.05257 https://arxiv.org/abs/2609.05441 https://arxiv.org/abs/2510.27246
**Stands under:** What works, what doesn't, and when

## 10
**Finding:** 5. Several "format" losses are cut-off losses.** Tight caps and heavy forms both fail when the answer runs out of room. Check the stop reason before blaming the format. *Wrong if* losses remain with a generous cap, as they did for [GPT-4o-mini (28 points)].
**Sources:** https://arxiv.org/abs/2606.09410
**Stands under:** Our analysis

## 11
**Finding:** The curve is flat: on Opus, shortening at 70,000, 100,000 or 150,000 of history changes cost per call by about 8%. So quality should decide, and the Claude Code test above favours the default. Haiku 5.5 is the exception: it charges [five times as much for prompts over 100,000 tokens].
**Sources:** https://platform.claude.com/docs/en/about-claude/pricing
**Stands under:** Cost model
