# Stream 02, helper ai-rnd-speedup: measured AI speedup of AI research and software work

Claims are saved under helper `ai-rnd-speedup` (02-ai-rnd-speedup-01 to -21; `python3 tools/claim.py list 02 --helper ai-rnd-speedup`). Claims 01 and 05, and 09 and 11, duplicate each other.

## What exists, by kind

**Controlled trials**
- METR RCT (2507.09089, July 2025): 16 experienced open-source developers, 246 tasks, early-2025 tools. AI made tasks 19% longer (CI +2% to +39%). Developers forecast a 24% speedup and afterwards believed 20%. (claims 01, 05)
- METR follow-up (Feb 2026 update, 57 developers, 800+ tasks): returning developers show -18% (CI -38% to +9%), new developers -4% (CI -15% to +9%). METR calls the central estimate "likely a bad proxy" because developers refused to work without AI (selection bias). It is not a clean 2026 productivity number. (claim 02)
- Anthropic RCT on social scientists (March 2026, not ML): free Claude Code gave +14% projects started at six months, and finished papers +3.5% (CI -6.4% to +14.5%). Null on quality. (claim 21)

**Benchmarks**
- RE-Bench (2411.15114): best agents 4x humans at a 2h budget; humans 2x the agents at 32 total hours. (claim 03)
- PaperBench (2504.01848): best agent 21.0%; PhD baseline 41.4% on a 3-paper subset. (claim 04)
- ParetoRSI-Gym (2610.34386, Oct 2026): agent curates data over five rounds; best system (Claude Code with Opus-5) gives +9.2% relative (+2.3 points) on held-out generalisation. (claim 13)
- BoLeBench (2612.35887): best judge picks the better of ten attempts 36% of the time vs 10% chance; a "pick the bolder" heuristic beats all full-description judges on clear-gap pairs. (claim 14)
- METR time horizons (Q4 2026 update): doubling about 3.6 months on combined suite; 1.65 months on verifiable TH2 subset, with METR unsure why. (claim 10)

**Self-reports and internal reports (weakest, but most of the numbers)**
- Anthropic survey (Dec 2025, n=132): 59% of work, +50% productivity; authors warn of selection bias and say "should be taken with a grain of salt". (claim 16)
- METR survey (May 2026, n=349): median self-reported speed 3x; METR says "not necessarily grounded in reality". (claims 09, 11)
- OpenAI (Sept 2026): 3.1 agent-workdays per human workday; no time-saved estimate; authors say pace "likely won't keep pace". (claims 07, 08)
- METR review of Anthropic (Nov 2026, 2.5 FTE over 11 weeks): AI R&D capability growth about 2x the pre-Oct-2025 rate (plausible 1.3x to 3x); about 80% of acceleration attributed to AI. METR says Anthropic redacted most of the most informative evidence. (claim 15)

**Models and estimates of feedback**
- Epoch (returns to software R&D, Stockfish): r about 0.83 (SE 0.15), just below the threshold of 1. (claim 12)
- Anthropic RSI working paper (Dec 2026): AECI slope rose from about 15 to 32 points per year after Oct 2025. Takeoff vs steady rate depends on a feedback ratio the authors cannot measure precisely. (claims 17, 18)
- Tadepalli (2610.33447): software intelligence explosion in 49% of Monte Carlo draws; efficiency progress is the knife-edge. (claim 20)
- Epoch (April 2026): three of four capability metrics accelerate, but gains are concentrated where correctness is easy to verify. (claim 19)

## What works, what doesn't
- Verifiable, automatically scored work (kernels, data curation, time horizons) shows gains. The AlphaEvolve Gemini kernel result is 23% kernel speedup and 1% cut in Gemini training time. (claim 06)
- Judging research quality is weak. (claim 14)
- Human-led trials show slowdowns or nulls on finished output, and the 2026 numbers depend on who agreed to be measured.

## Surprises
- The only controlled trial of experienced devs is negative; the self-reports are large (3x, 2x, 50%). The gap is the central problem.
- Sign conventions in the METR 2026 update are ambiguous; check before quoting.

## Open
- Whether any 2026 study measures ML research output (not survey or coding) under randomisation. Not found.
- Not opened: Forethought 2025 "Will AI R&D Automation Cause a Software Intelligence Explosion?" (https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion); Anthropic PaperBench-type replication updates; OpenAI "research acceleration jagged frontier" (https://openai.com/index/research-acceleration-jagged-frontier/); Anthropic Dec 2026 RSI paper (figures only); METR AI usage survey full PDF; METR Anthropic assessment PDF (https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf).
- Our reading: no source measures the loop itself (AI speeds AI research, which speeds AI). Estimates of the loop's strength come from models with unmeasured parameters.
