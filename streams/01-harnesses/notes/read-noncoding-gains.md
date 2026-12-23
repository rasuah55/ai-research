# Do purpose-built harnesses beat Claude Code or Codex outside coding? (three sources)

Claim IDs below are `01-read-noncoding-gains-NN`.

## Short answer
Two papers show large gains from an added layer. Both tuned that layer on material they then scored, so the sizes are upper bounds, not what to expect on new work. The third paper does not test a purpose-built harness at all.

## Parthenon (legal, 2606.04602)
Shows: same model and same base CLI, plus the Parthenon layer. Criteria passed rise 68.2 to 82.0, 79.8 to 89.9, 71.6 to 77.8, 82.8 to 90.2, over 1,251 matters. One run each, a model as judge.
Does not show: a general legal harness. There are 1,251 skill files, one per scored matter, picked by task ID (01, 02). The authors say a rubric-blind audit strips matter-specific content. One file I opened still carries framing that fits its matter (05). The files also list "failure modes the skill is correcting". There is no held-out matter without its own skill. No ablation splits skills from tools from knowledge (14).
Strict pass (every criterion) for Claude Code with Sonnet 4.6: 148 to 150 matters (03). With GPT-5.5 on Codex: 47 to 137.
Cost: $1.29 against $1.51 (GPT-5.5, one side is a logged estimate), $0.81 for Sonnet with the layer. Writing and tuning the files is not counted (04).
Makers: two authors with tapntell.ai addresses. I could not open the site, so whether they sell it is unknown.

## Beaver (curation, 2606.21005)
Shows: 81.0 against 57.4 for the same base (Copilot CLI, GPT-5.4), three runs, small spread. Largest ablation loss: the written staged workflow (60.5), then figure and table tools (66.1), then provenance traces (70.7) (08).
Weakens it: 8 of the 23 scored papers were the development set, and no score for the other 15 is reported (06). 34 tuning iterations, 743M tokens; baselines ran off the shelf without tuning or these tools. The score ignores extra rows, so emitting more rows cannot hurt (07). One disease area, one schema.
Makers: Microsoft Research and Merck (09). Not shown to be sold. Scoring is by code and string or number matching, not a model judge.

## EvoCowork (office, 2610.14828)
Shows: four general harnesses on 240 tasks. With GLM 5.3, Claude Code 42.25, mini-SWE-agent 39.40, OpenCode 25.04, OpenHands 22.21. With Sonnet 5: mini-SWE-agent 38.08, OpenHands 36.73, Claude Code 33.85, OpenCode 32.47 (10). So the ranking flips with the model.
What broke: with GLM 5.3, OpenCode failed to deliver files on 55% of tasks against 12% for Claude Code, 87% on cross-office (11). One run per task, unequal step limits (12).
Judges: code checks, plus a Codex vision model for slides and PDFs (30% weight). Human audit of 60 outputs per type.
Makers: universities; no product.

## Scout claims
- scout01-11: numbers right. "Purpose-built legal harness" overstates it; it is per-task files plus tools. The "model upgrade" comparison is the authors'.
- scout01-12: fair.
- scout01-13: numbers right; "harness and model are the same size" does not stand, given per-task files.
- scout01-23: GLM numbers right; "harness choice moves office scores by about 20 points" is overstated. It holds for GLM 5.3 and mostly reflects missing files. With Sonnet 5 the spread is under 6 points.
- scout01-24: numbers right; "harness design adds about 23.6 points" needs "after tuning on 8 of the 23 test papers".

## For the person (research and writing)
Our reading:
- Do not switch harness to get better research or writing. Nothing here compares two finished products built for that and finds a clean gain.
- What plausibly helps can be added as files and scripts to Claude Code: a written staged workflow for a repeated task, a check before finishing (numbers, dates, sources), and tools that let the model read tables and figures. Beaver's ablation supports this; Parthenon is consistent with it but cannot size it.
- The gain seen is for repeated tasks of one known type with feedback to tune on. One-off essays have neither.
- Test that would settle it: write the skill on some cases, score on cases it never saw, same Claude Code with and without.
