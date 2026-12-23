# Stream 01, helper memory-files: always-loaded instruction and memory files

Claims are in streams/01-harnesses/claims/memory-files.jsonl (IDs 01-memory-files-01 to -23).

## What exists
- Controlled study of context files (2602.11988, Gloaguen et al., v3): developer-written and LLM-written AGENTS.md on SWE-bench Lite and CTXbench, four models (-01, -02, -03, -06, -07).
- Rule-violation study (2612.09551, v4): one model (gpt-oss-120b in OpenClaw), 1,138 runs; owner rules placed in system prompt, in chat, or just before the task (-08, -09, -10).
- Instruction-file conflicts (2612.00485) and wording/compliance (2611.04367) (-11, -12, -18, -19).
- Efficiency on Codex (2601.20404) and a two-agent ablation (REALM) (-14, -15, -16).
- Stale instructions (2611.09802) and real-commit adherence (2611.13709) (-20, -21, -22).
- Vendor guidance: Claude Code docs say keep CLAUDE.md under about 200 lines (-13).
- Memory systems that are not always-loaded files: ACE (-17); ReasoningBank (2509.25140), which we did not save as a claim.

## What works, what does not, and when
- Success: in 2602.11988 LLM-written files lower resolution by 0.5 points (SWE-bench) and 2 points (CTXbench), not significant (-07). Developer-written files add 2.4 points, p=0.21 against no file, and beat LLM files (p=0.038) (-06). Our reading: the honest summary is that files do not reliably raise success.
- Cost: every file condition raised steps and cost, LLM files by about 20% to 23% (-01, -02). The Codex study shows the opposite direction on time and output tokens (-14). The two disagree and measure different things.
- Placement beats file type: in 2612.09551 violations were 38.1% with the rule in AGENTS.md in the system prompt, 32.8% with it earlier in chat, and 1.7% when it sat just before the task (-08). Compaction raised violations to 49.4% after one compaction and 84.4% after two (-09). Our reading: a short rule near the task is the best-supported lever here.
- Wording: prescriptive rules were followed most (Claude opus-5 78.0%, conditional 64.2%); a Qwen harness followed the same rule 0.4% to 20.4% (-18, -19).
- Stale lines were followed and cost about two extra tool calls, without changing success (-20, -21).

## Surprises
- Developer-written files, the kind people are told to write, did not clearly help either.
- Compaction, not file size, was the largest violation driver in the one study that tested it.
- The REALM ablation found no measurable correctness effect, but its power was low (-16).

## Still open
- No controlled memory-on versus memory-off study for file-based memory in Claude Code or Codex. ACE and ReasoningBank are not file-based and not coding-agent studies.
- Short versus long was not tested directly. The 2602.11988 ablation found length had no strong effect (-05); the 200-line rule is vendor guidance (-13).
- Success effects conflict across studies (-07 against -14 and -16).
- Our reading: a small index with a few checkable rules placed where the agent acts is consistent with the evidence, but no study measured an index against a full file.

## Sources read in passing, not saved as claims
- ReasoningBank (2509.25140), WebArena Table 1, memory-free baseline versus ReasoningBank: Gemini-2.5-flash overall success 40.5 (No Memory, 9.7 steps) against 48.8 (ReasoningBank, 8.3 steps); Claude-3.7-sonnet 41.7 (8.0 steps) against 46.3 (7.3 steps). Not a coding benchmark; memory is a retrieved item store, not an always-loaded file.

## Unopened, promising
- 2602.08316 (SWE Context Bench) https://arxiv.org/abs/2602.08316
- 2510.01003 (Repository memory for code localization) https://arxiv.org/abs/2510.01003
- 2612.30697 and 2612.33355 (canaries; stale context carriers), IDs from search only
- 2510.21413 (AGENTS.md descriptive study, MSR 2026) https://arxiv.org/abs/2510.21413
