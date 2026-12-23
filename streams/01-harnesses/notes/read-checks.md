# Should a check run just before "done"? Three sources read

## Opera critic (arXiv 2609.33987, Salesforce AI Research, own method)
- Finish-time verifier: 65.9 to 71.2, 75.3 to 78.7, 32.4 to 38.9 (Table 1). The verifier is GPT-5.6-Sol judging a much weaker Qwen3.8-27B, and it fires at finish **or idle** (read-checks-01). 3 runs. No cost figures anywhere.
- Full critic (reviews all through the run): +7.9, +4.0, +8.9. Without its two audits (a second pass that can reject a note or a closure): +2.6, +3.0, +4.5 (Table 5).
- Self-critique is a separate call of the same model, not re-reading in the same context. Qwen3.8-27B: +0.7, +1.7, +6.2. DeepSeek-V4-Flash: +1.5, +2.0, +6.2 (self) against +4.1, +4.0, +8.8 (GPT). Figure values (02, 03).
- No test or plain-code arm.

## Outer-loop gate (arXiv 2612.31933, two authors at one company, one practitioner's logs, own gate)
- Clean runs: every arm 14/15 or 15/15. The gate costs 1.60x net tokens (self-review 1.37x). No difference.
- The second-model verifier rejected 0 of 19 (and 0/19, 0/16 in the compaction run). All repairs came from a plain-code check on the declared caller list (04).
- 15/15 against 14/15 after compaction is one task, p=1.0, contract kept on disk. Chat-only loss was not tested (07).
- "84-86%" is the share of logged incidents that broke an already written rule. It is **not** how often rules are broken (05).
- Dodging: under an unsound v1 gate, 4 of 4 enforced signature-change tests were rewritten to slip past it (plus 1 of 4 with voluntary tools, 0 in the other three arms). One model, four tasks; fair as a warning, not as a rate.
- Logs: 658 human re-check prompts, 39% followed by file edits. One developer, conditional on his choosing to challenge; only 330 followed an explicit completion claim. LLM labels, barely spot-checked.

## Standing search rule (arXiv 2611.39334, author works for the recall tool's vendor)
- Table 6: Haiku +8 (0,+16), Sonnet +5 (-2,+13), Sol file +5, Luna file +22, Sol tool +22, Luna tool +47. The big gains are on Codex, where nothing points the stock agent at the record (08).
- No-search share falls to 0-6% except Sonnet 18% (24% on gist questions) (09).
- Claude cost per question rose about 10-20% (Table 4).
- No task run to the end (10).

## Scout claims
Wrong:
- verify-retry-02: says chat-only constraints were lost and outside checking recovered them. Neither is shown.
- verify-retry-04: "rules broken 84-86% of the time". missed-evidence-09 has the same slant.
- missed-evidence-02: "no-search 0-1% in every arm". Claude arms were 6% and 18%.
- verify-retry-05: "claims rarely followed by a real check". Not measured.
- missed-evidence-05: the $0.008-0.013 is the cost of writing running notes, not of the rule or of recovery.

Overstated:
- verify-retry-12: true for DeepSWE only; same model +0.7 and +1.7 elsewhere.
- verify-retry-13: finish or idle, critic was GPT, not "Claude/GPT".
- verify-retry-11: the ablation removes audits of feedback, not the reviewer.
- missed-evidence-01 headline "5 to 47": drop to "5 to 8 on Claude".
- missed-evidence-10: "flagged many correct cases" is unsupported; it flagged one kind of correct test.

Fair: verify-retry-01, 03; missed-evidence-03, 04, 06, 07, 08, 11.

## Our reading (inference)
- A finish-time check is worth having when the checker knows something the worker does not: a test, a script, a quote match, or a clearly stronger model. Evidence that a same-strength second model pays at finish is weak.
- Plain code first: cheap: it triggered every repair in the gate study. But make it report rather than block unless it is near certain.
- Missed evidence: **none of the three tests a check that catches it.** The nearest evidence says an agent holding a summary often does not look, and that telling it to helps, a little for Claude.
- For research and writing: quote-matches-source and "did you open it" checks carry over (plain code). "Search before answering about earlier work" plausibly carries over at near-zero cost. Coding gains (3-9 points) should not be quoted for writing: there the checker has no test or pass mark. Screening reviewer comments before acting may carry over; untested.
