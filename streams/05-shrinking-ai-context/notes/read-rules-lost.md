# read-rules-lost: are rules the first thing lost in compaction?

Claims: 05-read-rules-lost-01 to -14.

## 2608.11242 (side constraints, ConPACT)
- Rules were user turns inside the history, never the system prompt. Default: one rule at the very top (hardest position) of 100K tokens of stitched, unrelated sessions, one compaction, 182x compression (input over output).
- 17% is the mean over all 8 compactor setups x 3 datasets, including truncation and token pruning at about 0%. Open-weight LLM compactors 9%; GPT-5.4-mini 50% (6.7% to 98%). (-01)
- Natural constraints in GitHub issues: at most 28.6% kept, yet measured compliance stayed around 80% or higher (Table 14).
- Survival is semantic presence judged by GPT-5.4 (matched a human on 50 cases).
- Without compaction, compliance was only 59-71%; with the rule appended after the summary 93-100% (-04).
- Inbox: 30/100 deletions after compaction against 0; 20 summaries x 5 phrases; gpt-oss-120b only. Restating the rule: still 13/100 (-02).
- Fix: a 9B model extracts and rewrites rules; code appends them. Not verbatim. Tested on multiple-choice behaviour, not in the inbox run (-03).

## 2608.22752 (TypeCompact)
- Input is agent configuration files (AGENTS.md/CLAUDE.md style), not histories. 53% to 10% is one prompt (Sonnet 4.6 /compact), 20 files, halved five times (-05). Our reading: about 3% of the original remains, with nothing new added. It is a compression stress test, not a session.
- Claude Code reloads project-root CLAUDE.md from disk (-13).
- "Every LLM family" decays is contradicted by its own limitations: 2 of 4 families run for several rounds (-06).
- TypeCompact keeps flagged rules unchanged by construction; recall depends on its classifier. MaRS-FL (typed) also gets 0.99 at 50%.
- Behaviour: retail truncated 29.2% against full 28.6% (no harm); airline full 34.2% beats TypeCompact 26.5%; on SafetyMed plain truncation ties TypeCompact (-07). Single compaction only.
- Authors built the method they rank first.

## 2606.22528 (Governance Decay, single author)
- Rule in conversation, tool output or memory; system message: no decay (-08). Tight word budget (15-300 words).
- Violation 0% to 30% pooled, but GLM 0%, Gemini 4%. Survived 0%, dropped 38%. Deterministic grading.
- Verbatim pinning: 0% (-14), but the rule was handed to the harness; impersonation gets 17% (-09). Repeated rounds 0 to 78% across four (supplement, not read).

## 2610.31778 (opposing)
- Real Claude Code sessions keep 81% of constraints (-10). ProgramBench: first summary drops about a third; Opus 4.6 drops 0.51 of 3 per compaction, Codex 2.73.
- No accuracy fall for GPT-5.4 and Opus 4.6; Codex declines (-11). Rule-aware score does fall with more compactions.
- Dropped rules broken about twice as often, not significant (-12).

## Verdict on scout claims
- Right: lost-first-13, -15; repeat-compaction-03 (flagged rules only); negatives-06, -07 (small n).
- Soften: lost-first-14, repeat-compaction-17 (17% is a mix including non-summarisers); lost-first-16 (rewritten, semantic recall, not verbatim); repeat-compaction-01 (config files, five halvings); negatives-05 (in-conversation rule, tight budget, 0-59% by model).
- Wrong as worded: repeat-compaction-02 (multi-round not run for every family).

## Carry-over
Our reading: the supportable statement is "A rule that exists only in the conversation can be dropped by a summary; how often depends heavily on the summariser (from almost always to rarely). Keep standing rules where the harness reloads them, or re-insert them by code, and do not treat that as a guarantee." The 17% and 53-to-10 figures should not be presented as what happens to a person's rules in current frontier tools.
