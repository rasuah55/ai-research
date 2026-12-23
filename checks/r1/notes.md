# Round r1: what I re-checked by opening the sources

In all 12 the checker had found a real fault. One grade was too harsh.

## Graded wrong (all 6 re-checked)

- **08-cursor-planners-27.** Checker right about the fault, too harsh on the grade: I call it overstated. No planner agent is correct, but the author assigned the roles. Its "Limits" line (a plan, not something done) is also off. Correct: the C-compiler post says the author gave individual agents specialist roles; there was no orchestration agent.
- **01-long-running-25.** Checker right. The source says *nonempty* update rates fell. The stored quote starts mid-word ("mpty"), losing "non", and the quote script passed it. Correct: STR-GRPO, compared with standard GRPO, cut nonempty state-update rates by 13.8 and 14.6 points (AndroidWorld, MobileWorld) with comparable task success.
- **08-aider-architect-28.** Checker right. Correct: the coder drafts, the reasoning model reviews, the coder fixes. The numbers stand.
- **02-ready-tools-03.** Checker right. Correct: the README calls the `gepa[dspy]` extra dependency-free, not the core package. Optional integrations have their own requirements.
- **02-skill-evolution-22.** Checker right. The drift figures (42.2% of 1,137 base rewrites score below parent, 40.0% of 900 expert ones) come from a separate offline pool on a private test set, not the run that showed the gain.
- **05-code-action-21.** Checker right. Correct: native tool calling wins on 2-4 independent small-result tools and on dependent chains; code mode pays when results are too big for the context or the catalogue is large. Code mode with typed stubs also did well on stateful multi-API tasks (20 tasks, 1 trial).

## Graded overstated (6 of 13, picked at random)

- **02-improve-improver-14.** Checker right, a mild case. Correct: a string check flagged *apparently* unsandboxed code in 0.42% (GPT-4) and 0.12% (GPT-3.5) of 10,000 one-step improvements.
- **05-full-record-10.** Checker right. Correct: on cross-session lookup the standing rule made no difference, as the question already says to search. Summary-only scored 0, a Mem0 memory store 12-13%.
- **01-read-everyday-spread-09.** Checker right. The paper traces tool-call failures for Goose, not for Nanobot.
- **01-big-swings-h-14.** Checker right. Harness and reasoning setting changed together.
- **01-lead-09.** Checker right. The 24% is GPT-5.6 Sol only, not all GPT-5.6 runs.
- **01-code-gates-10.** Checker right. The 29-38% violation rates were for policy placed far back or in AGENTS.md; placed just before the task it was 1.7%. I did not re-check its other figure (11 to 2).

## Not re-checked (checker's word only; wording in corrections.jsonl)

01-lead-02, 08-openrouter-vendors-07, 01-fleets-07, 01-big-swings-h-03, 02-reward-hacking-07, 01-read-everyday-spread-04, 08-handoff-15.

## Planted mistakes missed (2 of 8)

- **01-read-everyday-spread-08:** two swapped numbers passed, although the checker's own arithmetic did not fit them.
- **02-read-accept-rules-09:** a reversed direction ("67% to 51%") passed, although the checker quoted the right figures.

## Mistakes and rules

19 findings flagged (my sorting, one kind each):

| Kind | Count |
|---|---|
| Dropped a hedge, condition or contrary case | 8 |
| Claimed more than the source shows (other cases, models or claims) | 6 |
| Mixed up who did what, what caused it, or against what | 5 |

Rules for helpers:

1. Keep the source's hedge and condition next to the number, and mention any case that goes the other way.
2. Claim only the cases your quoted source covers; anything else needs its own finding.
3. Say who did what, compared with what, using the source's own subject and verb; quote whole words and sentences.

These fit the mistakes seen. Nobody has tested that they prevent them.

By writer, flagged: Haiku 14 of 40, Sonnet 3 of 24, Opus 2 of 12. Haiku against Sonnet could still be chance (p about 0.08). Writers also worked on different material, and the checkers were Sonnet.
