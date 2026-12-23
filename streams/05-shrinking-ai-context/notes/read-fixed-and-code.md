# read-fixed-and-code: HarnessTax, code-mode cost study, AGENTS.md study

Claim IDs are 05-read-fixed-and-code-NN.

## HarnessTax (2612.05657)
Shows: eight models, three harnesses, four benchmarks (30, 30, 63, 70 tasks), cost priced with cache reads and writes. On SWE-bench Lite, never-called definitions take 9-31% of Claude Code's cost by model; on TB4 3-12%; for Codex on TB4 0.2-4% (04). The 31% is Fable 5, the top of the range. The 94% figure is a share of Claude Code's extra cost over Pi, not of the bill. "Never called" means never in these headless runs.

Does not show: that removing unused tools saves that amount or keeps success. No harness had unused tools removed. The Codex four-tool variants also drop code mode (01); they were cheaper in 10 of 12 cells, one point estimate was +67%, and success intervals are wide (02). Trimming descriptions (492 tokens) changed neither cost nor success detectably (03). Harness comparisons are non-detections: about half power for a 10-point gap, similarity shown in 36 of 72 (05).

## Code mode (2612.15434)
+54% per task and +101% per solved task: Claude Haiku 4.5 only, code mode against native calling in DeepSeek Harness, first suite, 31 tasks x 2 seeds, 46 against 60 solved (06). A counterbalanced re-run gave +78% and +131%, +107% on commonly solved cells (07). On the second suite Haiku is +6% per task, interval including zero.

The failed pre-registered replication concerned the first suite's per-provider pattern, 0 of 4. DeepSeek and gpt-6-luna savings on the 40-task suite did survive a re-run (08). GLM's first-suite saving reversed (09). The first reading already used billed cost; what qualified it was order, solve rate, noise and replication, not cache accounting. Noise at 31 tasks is about 10% (10). Unpriced caching flips the sign for three models (11). One harness only.

## AGENTS.md (2602.11988)
SWE-bench Lite (300) and CTXbench (138 instances, 12 niche Python repositories), four agents, one sample each. LLM-written files: success -0.5 and -2 points (not significant), cost +20% and +23%. Developer files: +2.4 points (p=21%), more steps and cost. The text's "at most 19%" conflicts with Table 2: GPT-5.2 is +42%; 19% matches the average (12). Claude Code did worse with the developer file (15). File length showed no relation to success or cost (13). With other documentation removed, LLM files helped by 2.7% (14). We found no mention of caching, so how cost treats it is unclear.

## Verdict on the planned statement (Our reading)
- "Trim unused tools: large part of the bill on short tasks": soften to "up to about a third for one harness with its priciest model; often much less". 
- "Trimming does not hurt success": not tested directly here; say "smaller or different tool sets showed no detectable loss, with too few tasks to rule out 10 points".
- "Short human-written project files at most": "short" rests on cost caution and the authors' advice for minimal content, not on a length effect. Better: "only non-obvious, repository-specific instructions; expect more cost and no reliable success gain".
- "Code mode is not a general money saver": supported.

## Scout claims
fixed-load-01, -03, -05: right. -02: right for Fable 5 on SWE-bench Lite; call it the top of the range. -04: right, "no detectable gap" is not equality. -06: right (CTXbench; SWE-bench -0.5, +20%). -07: "at most 19%" wrong against Table 2. code-action-12: right, name batch 1 and one harness. -13: numbers right; "qualified by cache accounting" wrong; GLM later reversed. -14: needs wording: replication was of the batch-1 pattern, and the two suite-2 savings held on re-run.

Carry-over (Our reading): benchmark runs, mostly coding, no interactive sessions. Measure one's own prefix share before trimming.
