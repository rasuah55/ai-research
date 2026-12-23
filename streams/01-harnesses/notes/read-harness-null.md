# read-harness-null: HarnessTax (2612.05657) and 2610.04433

## Second opinion on the lead's claims
- Fair: 01-lead-01 (harness SD interval is 0.0-3.8), -06, -09 (the 24% is Sol only; observational), -10.
- -02 overstated: 0.16 is TB4 only, TB-Science is 0.13, and the harness SD intervals include zero.
- -03 overstates power: 8-14 points is a normal approximation; the exact test needs about 12.5-16.
- -04 wrong on "only delegation instructions changed" for the 10x-24x tests (several settings were patched in).
- -05: Pi4 and Native4 change tools and the calling mode together, so not all are single-component. The 5-point bound becomes 5.02-5.47 without the two variants that rarely fired.
- -07 overstated: 94% is Fable 5 on SWE-bench Lite only.
- -08 mostly fair: the 1.47x cost rise at 64.8K is not detectable.
- big-swings s-23 and s-25 fair; s-24 needs "uncorrected, and over mini-SWE-agent only".

## What can be ruled out
HarnessTax: per model pair, about 12.5-16 points (80% power). Averaged over models, Table 14 intervals reach at most about 7 points. Component changes: average over seven variants within 5; one variant could be 15.5.
2610.04433: 45 tasks cannot reach 80% power at any gap (12.9 detected half the time). 445 tasks detect about 5.2 (3.7 for DeepSeek-V4.1-Flash). Spreadsheet 90% intervals exclude over 2, DABstep about 5.4.

## Exceptions
HarnessTax: Opus 4.8 +6.7 [2.2, 12.2] and +17.5 [7.9, 28.6]; Sol on TB-Science +12.9 [2.9, 22.9], gone when fetched answers count as failed.
2610.04433: Qwen3.8-27B OpenCode behind by 7.9 [4.8, 10.9] and 9.2 [6.1, 12.3] (90%, pool447, output cap); DeepSeek-V4.1-Flash OpenCode over mini 14.4 [4.4, 25.6].

## Weak models
Success, Claude Code/Codex/Pi:
- Haiku 4.5: SWE 52.2/57.8/60.0; TB2 41.1/37.8/47.8; TB4 0/0/0.
- Luna: SWE 55.6/55.6/53.3; TB2 74.4/72.2/76.7; TB4 12.7/9.5/7.9; TB-Sci 4.3 each.
- Sol (strong): 77.8/73.3/74.4; 76.7/78.9/83.3; 31.7/38.1/41.3; 30.0/17.1/20.0.
2610.04433 hard45, largest paired gap: Qwen3.6 7.8, Qwen3.8 8.9, DeepSeek-V4 6.7, V4.1 14.4, GLM 5.6, HY4 5.6, Opus 5.5 3.7.
Our reading: weak models were not clearly more sensitive. Haiku and Qwen lean that way on some sets; Luna does not; floor effects hide differences.

## Parts changed one at a time
- Subagents on (Codex, Sol): cost 3-24x, success -15.6 to +4.4, not detectable.
- Four tools, direct calls: cheaper in 10 of 12; no detectable success change (Native4 on TB2 Sol: -7.6 [-15.2, -1.0], not after correction).
- Short tool descriptions: cost +2%, success +5.0, neither detectable.
- Output cap 2,000 tokens: cost -26% Luna, -14% Sol; success -1.1, -5.6. Filters and previews rarely fired.
- Earlier compaction (Opus 5.5): cost 1.47-1.70x, success -13 to -24.
- 2610.04433: removing edit tools or shell, or an old release (Opus 5): within one task. Thinking off (a model setting): mini-SWE -11 on Qwen, others +2 to +3. OpenCode without ripgrep: 11 points lower on Qwen3.6, below detectability.

## Limits
Coding and terminal tasks mostly; public benchmarks, possible training contamination; pinned late-2026 versions; no user sessions. HarnessTax: Berkeley and Arena authors, no harness vendor among them; AWS, Arena and Anthropic API credits. 2610.04433: Shandong University; we saw no funding statement. Its web-enabled runs leaked fixes (312 of 439) and were discarded.

## Carry-over (our reading)
Good evidence that swapping mature coding harnesses rarely moves success by more than about 10 points on coding tasks, and that cost moves a lot. It does not test purpose-built verification or memory, weak or bare harnesses, or cheap subagents under a strong model. A setup-specific failure (output cap, killed background server, image size) can still matter, so check your own pairing.
