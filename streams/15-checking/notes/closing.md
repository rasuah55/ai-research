# Stream 15, round r1: closing message

Second readers judged 76 findings plus 8 with planted mistakes, against the sources.

| Written by | Checked | Right | Overstated | Wrong or not there |
|---|---|---|---|---|
| haiku | 40 | 65% (50 to 78) | 22% (12 to 38) | 12% (5 to 26) |
| sonnet | 24 | 88% (69 to 96) | 8% (2 to 26) | 4% (1 to 20) |
| opus | 12 | 83% (55 to 95) | 17% (5 to 45) | 0% (0 to 24) |

(Brackets: 95% range.)

- **Planted mistakes caught:** 6 of 8. So some findings marked "right" are probably wrong too.
- **Checkers wrong themselves:** I re-checked 12 flagged findings (all 6 "wrong", 6 random "overstated"). The fault was real in all 12. One grade was too harsh (08-cursor-planners-27 should be overstated). The table is as the script scored it.
- **Haiku against Sonnet:** could still be chance (p about 0.08). Different writers also worked on different material, and the checkers were Sonnet. For F1: on this evidence, do not let Haiku findings carry a verdict without a second reading.

**Kinds of mistake (19 flagged, my sorting):** dropped hedge or condition 8; claimed more than the source shows 6; mixed up who, cause or comparison 5.

**Rules (untested):**
1. Keep the source's hedge and condition next to the number, and mention any case that goes the other way.
2. Claim only the cases your quoted source covers.
3. Say who did what, compared with what, in the source's own terms; quote whole words and sentences.

**A gap in the quote script:** it accepted a quote starting mid-word ("mpty" for "nonempty"), which reversed a finding. Requiring quotes to start and end at word boundaries would stop this.

**Do not use as they stand**
- Wrong: 01-long-running-25, 08-aider-architect-28, 02-ready-tools-03, 02-skill-evolution-22, 05-code-action-21, 08-cursor-planners-27 (regraded overstated).
- Overstated, confirmed: 02-improve-improver-14, 05-full-record-10, 01-read-everyday-spread-09, 01-big-swings-h-14, 01-lead-09, 01-code-gates-10.
- Overstated, checker's word only: 01-lead-02, 08-openrouter-vendors-07, 01-fleets-07, 01-big-swings-h-03, 02-reward-hacking-07, 01-read-everyday-spread-04, 08-handoff-15.

Correct wording: `checks/r1/notes.md` and `checks/r1/corrections.jsonl`. I did not search the reports thoroughly for places that rely on these.

**Departures:** the history on the remote had been rewritten, so I moved local main onto it (one git checkout; nothing pushed by that step). Checkers ran as general-purpose Sonnet helpers following the checker instructions, as the checker type was not available at launch.
