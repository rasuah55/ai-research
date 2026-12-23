# The ideas, with codes

Use these codes in `bears_on` and in the report table. "Now" is where the idea stands in the person's plan, before this research.

## New questions

- **H1 Harnesses.** What have people built around models to make them work (the code, tools, memory, checks and loops around a model)? Which parts earn their place, and what should be reused instead of built?
- **R1 Recursive improvement.** What methods make something improve itself step by step, in AI, maths, computer science and everywhere else? Which conditions make it work, stall or go wrong? How should the person's own processes improve over time?
- **C1 Compression.** What is known about saying the same with less, in AI, computer science, information theory, language and professional practice? What should be used where?

## Many models together

- **M1 Panels, votes, debate, mixtures of agents.** Now: set aside at a 4x price gap.
- **M2 Tiered drafting.** A cheap model drafts, a strong one rewrites only the weak parts. Now: skip.
- **M3 Routing and cascades.** Send each task to the right model up front, or try cheap first and step up. Now: fixed routing by rule.
- **M4 Step up on failed checks, not on the model's own confidence.** Now: kept, unproven.
- **M5 One adversarial review pass** on a finished draft. Now: worth one test.
- **M6 Second model picked by measured disagreement.** Now: waiting.
- **M7 Fixed roles for cheap models**, freer roles for strong ones. Now: open.

## A strong brain directing cheap workers

- **F1 The idea itself.** An expensive model plans and decides on a tight budget; cheap workers (DeepSeek Flash in the plan) read, search and extract. Does this beat one mid-priced model working alone, or cheap workers with checks only?
- **F2 Where the strong model earns most:** as planner, reviewer, or rescuer when stuck. Now: open.
- **F3 Workers return claim, exact quote and location, not summaries.** Now: adopted in the design.
- **F4 Fresh short calls or one long session** that only gets added to. Now: one append-only session, open.
- **F5 How to limit the brain's output without hurting results:** effort setting, output cap, or neither. Now: effort setting, level open.
- **F6 The brain's diary.** Notes as structured data changed by small patches, plus plans prepared for different scenarios (a state machine).
- **F7 Workers think in prose first, format after.** Now: open for DeepSeek Flash.
- **F8 A standing rule to search the full record before finishing, and a check for missed evidence.**
- **F9 Checks in plain code:** format, proof the tool really ran, quote matches source, permissions.
- **F10 The process never tunes itself while running;** changes happen offline behind a held-out test.
- **F11 Strong model as compiler.** It works once, offline, turning its judgment into questions and rules that cheap parts run many times.

## Skills, process library, choosing and indexing

- **P1 A small always-loaded index plus focused skills loaded by rule.**
- **P2 The process library.** Twelve procedure cards (establish scope, trace a claim, check all constraints together, audit a number, compare paired outcomes, look for a disconfirming case, and so on), chosen by the shape of the task and the proof it needs. One small trial: 6 of 7 with the library, 5 of 7 without.
- **P3 What the chooser should see:** title and description, a structured card, or the full text.
- **P4 Choosing by cheap scorers, or several that agree,** against simple rules. A z-score agreement rule was found unstable on paper.
- **P5 Ordering the steps:** work backwards from the result, keep a partial order, run the cheapest check that can rule out the most first.
- **P6 When a card gets promoted:** it catches a real error or saves work without breaking a contrasting case.
- **P7 Indexed rulesets.** Mix parts of different frameworks at the moment each helps, held in a dense index. Look to computer science on indexing, search, retrieval and sorting.
- **P8 How the library improves over time.** Not in the plan yet. This is where R1 meets P2.

## Decision models

Models that return scores or yes/no probabilities and write no text.

- **D1 Do the named ones exist, what do they cost, how good and how well calibrated are they?**
- **D2 Picking skills** by scoring each one for relevance.
- **D3 Checklist grading.** The strong model writes 20 to 30 yes/no questions once; a decision model grades every worker output; unsure ones go back up.
- **D4 "Worth reading?" filter** for regular news and research scans.
- **D5 Tagging** a large set of items against a fixed tag list, offline.
- **D6 Several decision models, kept where they agree most strongly.**
- **D7 Decision models against older cheap tools:** a re-ranker, embeddings, a small classifier, a one-token answer from a normal model.

## Psychology and sociology

- **Y1 Personas, tipping, threats, emotional prompts.** Now: skip.
- **Y2 Prompt endings that shorten reasoning (WHISPER).** Now: test later, unchecked.
- **Y3 Telling the AI the person's intent.** It may help relevance, or bias which evidence is kept. Now: open.
- **Y4 Conformity.** Does a worker shown unanimous but wrong peers go along?
- **Y5 Independent review:** give the reviewer the task and evidence before any earlier verdict.

## Finding what normal search misses

As a method only.

- **N1 Forums and discussions** for fast-moving topics that studies and news are slow to cover.
- **N2 Beyond the English-language internet.** The results should choose the languages. Name no example languages in the method.
- **N3 Paths to obscure primary sources,** and knowing when a search has gone far enough.

## Knowing whether any of it works

- **E1 Comparing two ways of working with few cases.** The trials so far had 7 to 8 cases.
- **E2 Stopping when there is enough to decide.**
- **E3 Tracing a failure to the earliest step that broke.**
