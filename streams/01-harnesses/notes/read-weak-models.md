# Do cheap models need a richer, thinner or fitted harness? Reading of three papers

## Every DeepSeek result

| Model | Source, task | Harness: score | Interval, runs | Cost |
|---|---|---|---|---|
| V4.1 Flash | 2612.02442, Terminal-Bench 4 (63) | DeepSeek Harness 28.9; Freehand (shell only) 23.8 | round SD 7.3 and 6.3; 5 runs; no CI or test on the gap | no dollars; 24.72M against 18.46M input tokens per task |
| V4-Flash | 2609.24974, USPTO chemistry (100) | bare 33.0; fitted 58.0; review without guidance 32.3; review with guidance 57.0 | none; 1 run | none |
| V4-Pro | 2609.24974 | Spreadsheet 76/77/78/86; AppWorld 75/91.1/76.8/89.3; USPTO 31/56/30/60 (same order) | none; 1 run | none |
| V4-Pro | 2609.32459, SWE-bench Pro (300) | mini-SWE 33.7; OpenCode 34.3 | none; 1 run | tokens only |
| V4-Pro | 2609.32459, ProgramBench (200) | mini-SWE 45.14; NanoHarness 51.35; OpenCode 52.48; Claude Code 52.76 | none; 1 run | tokens only; full NanoHarness +7% prompt tokens |
| R1, V3, V3.1, V3.2 | 2609.32459 | mini-SWE against OpenCode | figures only; 1 run | tokens only |

## The weak-against-strong reversal (2612.02442)
Solid for Claude: +13.7 points, CI +4.1 to +23.5. Not for GPT-6: +8.3, CI -1.6 to +18.1. Pooled (+11.0) covers those two only. DeepSeek is untested; our rough test on round means gives t about 1.2. "First-party" for DeepSeek is DeepSeek Harness 0.2.2rc2 (34 tools, about 6.5K-token prefix). Our reading: its Flash-against-frontier swing mixes capability with fit to its own model. Freehand also asks the model to manage its own memory, so this is prescription against autonomy, not rich against thin.

## Single parts
ProgramBench (Qwen3.7-Max / DeepSeek-V4-Pro): tool registry +4.57 / +3.54; task-specific subagents +5.91 / +4.46; compression -4.86 / -3.85; planning and skills small gains; general subagents a loss. No noise estimate, so none is shown to exceed noise. Claim s-23 lists the pairs in Qwen/DeepSeek order although it names DeepSeek first. On GPT-6-astra only, removing self-managed memory changed score by 0.3 and raised cost 6 to 18%.

## Tuning on test
Harness-Zero evolved on training tasks and tested on held-out ones: clean. Freehand claims no tuning and does not describe how its prompt was developed. NanoHarness reports no held-out split; its winning subagents match ProgramBench's job (our reading).

## Do they agree?
Not on "weaker gains more". It holds on issue repair (2609.32459) and Terminal-Bench (2612.02442), and reverses on repository generation. A generic rich harness hurt a 9B model (2609.24974) but a vendor's own helped Flash. Our reading: size of model, fit of harness to model, and task type explain this better than richness alone. All are consistent with "fitted", none tests it head to head for Flash.

## For a Flash worker on short, well-specified jobs
Our reading: start with a thin loop and add only parts that answer observed failures of this worker on this kind of job (checks before finishing, a domain tool), written by the planner and measured on held-out jobs. Keep a vendor harness as a comparison arm. Do not assume Claude Code or a generic rich harness helps.

Limits on carry-over: none of the three measures short jobs (Flash on Terminal-Bench took about three hours a task). Beyond coding, Flash has one chemistry benchmark, where the gain may be added domain knowledge. V4-Pro results in 2609.32459 are in non-thinking mode. Nobody reports dollar cost for any DeepSeek run.
