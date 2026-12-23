# 01 thrown-away: which harness parts were removed as models improved

Saved claims 01-thrown-away-01 to -40 in `streams/01-harnesses/claims/thrown-away.jsonl`; all quotes re-checked.

## What exists
- **Anthropic, long-app harness (dated post):** context resets dropped when Opus 4.5 replaced Sonnet 4.5; sprint construct removed for Opus 4.6; evaluator moved to one final pass; planner kept (01-01, 01-02, 01-03).
- **Anthropic, "Unhobbling agent harnesses" (Dec 2026):** Claude Code "removed over 80% of its system prompt" for Opus 5 and Fable 5 with "no measurable loss on coding evaluations" (01-26). Verification rituals, per-call reviewers and forced delegation are reported to add cost with no gain on a toy benchmark (+23%, +89%, +55%; 01-27 to 01-30). The "goldilocks" chart (Fig. 1) is conceptual.
- **Vercel d0 (Dec 2025):** 18 tools cut to bash on Opus 4.5; 4/5 to 5/5 success on 5 queries (01-11, 01-12).
- **LangChain Deep Agents v0.7 (29 Jul 2026):** todo middleware made opt-in and base system prompt removed; 65% fewer base input tokens (01-21).
- **Manus:** "rebuilt our agent framework four times" (01-15); advises masking tools rather than removing them (01-14).

## What works, what doesn't, and when
- Removing a prescriptive prompt or tool set helped on frontier models in Freehand (shell-only, 200-word prompt): it beat first-party harnesses on 11 of 11 settings, but lost on lower-tier models. On Terminal-Bench 4 the first-party harness led by 5.1 to 6.7 pp on lower-tier models, and Freehand led by 2.5 to 7.6 pp on frontier ones (01-16, 01-17). Freehand is from Microsoft and not independently run.
- The same DeepSeek Harness adds +5.1 pp on V4.1 Flash but trails Freehand by 6.0 pp on GPT-6-astra (01-18). This is the clearest "same part, different model" result in the set.
- MLE study (2609.40303): a coding-agent environment is the only large effect; extra search, autonomy and orchestration added nothing significant on GLM 5.2 (01-06, 01-07). But on Gemma 4 31B the best-of-N baseline beat the minimal agent on percentile (-3.97), so the sign depends on the backbone (01-10).
- Tool-surface study (2607.10569): pass rates within 3 pp across surfaces, cost swung 20 to 40% (01-34). Cost, not success, moved.
- 2605.05716 (non-coding, Llama and Claude Haiku 4.5): the all-in scaffold gap shrinks from 32% at 8B to 19% at 70B and about 0 at Haiku 4.5 (01-37).

## What grew
- Codex's Rust tree grew from 621K to about 1.12M lines in one quarter; Mistral Vibe grew 77% (01-22, 01-23).
- Qwen Code over 35 releases with the model fixed: no significant resolve-rate gain, but about twice the tokens and tool calls (01-36). This is the strongest "harness growth without gain" result found.

## Surprises
- The same fixed minimal harness (Terminus 2) went from about 58% (Opus 4.5) to 70% (Opus 4.8) on Terminal-Bench 2.0 (01-39). The model did the work; the harness did not have to change.

## Still open
- No study tests the same removed part on an older and a newer model, in coding, with numbers. The closest are Anthropic's anecdotes and the Freehand tier split.
- Terminus 2 rows give no removal test. No Claude Code or Codex rows appear in that leaderboard.

## Not opened (links only)
- Maarten Grootendorst, "A Visual Guide to Agent Harnesses": https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses
- "Agent Harnesses Need Their eBPF" (Wang and Akella, UT Austin, Dec 2026): summary only at https://ai-tldr.dev/releases/ut-infraai-agent-harnesses-need-ebpf/ ; claims 14 to 22 of 27 tasks, not released
- Traversal, "The Bitter Lesson for Agent Harnesses": https://www.traversal.com/blog/ai-agent-architecture-mistakes (opened; an essay with no numbers, no claim saved)
- SWE-agent to mini-swe-agent: no same-benchmark head-to-head found

Our reading: the field does delete prescriptive parts when a newer model arrives, and the evidence for deletion is strongest on cost. The evidence that deletion always helps success is thin and mostly from vendors or from one author's runs.
