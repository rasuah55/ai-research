# read-skill-loops: what separates skill loops that help from loops that hurt

Sources: 2602.12670 (SkillsBench), 2612.13341 (EvoSkillQA), 2609.33867 (R^2 Flow). Claims 02-read-skill-loops-01 to -11.

## What they show
**SkillsBench, self-generated condition** is not a loop. A creator session writes packs from the task description and environment, is told not to solve the task, and a fresh solver uses them (-01). No outcomes, no revision, no check. It scores 8 to 11.5 points below no skills. In 10 of 12 audited Codex/Gemini trajectories the packs were never read (-02); in Claude Code authoring shared the trial and displaced solving; used packs sometimes locked in wrong facts. So it shows that unchecked authoring from a description is unsafe, not that revising tested procedures is.

**EvoSkillQA** edits are driven by judged failures with references. The gate replays 14 cases per candidate: 1 trigger, 3 unseen same-family, 5 past successes, 5 neighbouring-skill (-03). History-only replay passed 18 of 22 unsafe edits; full replay passed none but rejected 25 of 60 (-04), at a threshold that is the last zero-risk point on those same records (-05). The 400 test queries are the same service and skills, later in time, new families (-06). Static 82.0, constraint writing 91.75, full system 94.0 (-07). Ungated evolution still ended at 88.08, above static, against 93.08 gated; its late slip is 0.75 points (-08). Seeds: 3, one stream, one domain, Qwen-Plus throughout, LLM judge (kappa 0.85 with humans).

**R^2 Flow**: the "25 of 44 harmful" edits come from the ablation that swaps independent verifier labels for reward-derived ones (-09). They are not failures of the verifier gate, which had 33 of 37 improving. The full gate is verifier eligibility plus a paired non-inferiority test on separate validation queries (-10). Validation size is not stated. Five runs; training a 9B supervisor makes it costly.

**The 42.2%** (not one of my three; checked) is single-trajectory ALFWorld rewrites against their parent on a private per-family test set; 50% improved (-11).

## Checks on the scout's claims
- -01 fair in numbers, but "self-written skills with no check" must not be read as "self-improvement loop".
- -07 fair; "regression gate gave 82 to 94" overstates the gate: that is the whole system, and the gate's own share is a few points.
- -08 direction fair; "without a gate accumulates regressions" should add that it still beat static.
- -17 fair.
- -23 misleading if worded "gated edits": they are reward-label edits.

## What separates help from harm (Our reading)
Help: edits start from observed failures with a trustworthy right answer; the check is independent of whatever proposed or rewards the edit; it uses cases other than the trigger, including past successes and neighbouring procedures; rejection is allowed. Harm: authoring with no outcomes; target-only checking (historical regression 10.58% against 5.10%); accepting on the optimised score. No source isolates these cleanly across settings.

## The person's case: 12 procedures, 7 to 30 cases (Our reading)
Can meet: propose edits only from real failures; keep the old version and roll back; label pass/fail by a deterministic check or the person, not the editing model; rerun every past case for the edited procedure plus a few neighbours; reject any lost success; keep edits short and specific.
Cannot meet: a 14-case replay per procedure with its own past successes and neighbours if 7 to 30 is the total (12 x 14 = 168); unseen same-family cases for each failure; a tuned threshold; credible-bound decisions on thin data (R^2 Flow would defer); detecting gains of a few points. With paired pass/fail, at least 6 one-way flips are needed for two-sided p<0.05, so a gate on 7 cases is a smoke test, not evidence. Reusing the same cases over many rounds turns them into training data; hold some back and add fresh ones.
Cost: replaying 14 cases old and new is 28 runs per candidate per seed (our arithmetic).

None of the three tests a general-purpose agent improving a dozen human-written procedures with tens of cases.
