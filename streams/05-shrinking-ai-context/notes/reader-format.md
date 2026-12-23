# reader-format: does a strict format hurt cheap workers?

**What 2606.09410 is.** One author, v1, instruction-prompted schemas, four closed models, mostly 100 problems per cell. Its title says capacity; its conclusion says "premature serialization", meaning schema-bound output produced before reasoning is finished. JSON as such is not what it blames.

**The 80.7 / 52.5 pair** is Haiku 4.5 on MATH Level 5 (claims 01-03). The JSON arm used a 1,774-character nested schema, "every field must be filled in", and a 2,048-token cap; 49% of answers hit it. At 8,192 the same schema scores 84.0 against 88.7 for chain-of-thought. A light schema with a reasoning field first scores 90.3 against 86.0. So for Haiku 4.5 the large number is mostly cut-off output caused by an over-long schema.

**The 86.51 / 23.44 pair** is not from this paper. It is Tam et al. 2408.02442 Table 1: Claude 3 Haiku (2024), GSM8K, format-requesting prompt (claims 07-08). The same model asked for JSON with no schema shown scored 86.99; XML with schema 79.76. The JSON cell has sd 22.9 across prompt wordings and 60% parsing errors. 2604.03616 contains neither number.

**The disagreement.** 2604.03616 ran the same Haiku 4.5 and found JSON +1.1 points on MATH-500 (claims 09-10). Differences: 8,192 cap, simpler schemas, all difficulty levels, an LLM judge. Our reading: cap and schema size explain most of the gap, and Level-5 difficulty may explain the remaining few points. It does find a real tax on 3B-32B open models that a second call removes (claim 11).

**Cause, sorted.**
- Format syntax alone: little evidence (light schema, loose JSON).
- Prompt asking for a heavy schema: real for weaker models.
- Room for reasoning (cap, key order): the main lever. Tam et al. also report JSON-mode putting "answer" before "reason".
- Cut-off output: dominant for Haiku 4.5; absent for GPT-4o-mini, which still lost 28 points (claim 04).

**Weaknesses in 2606.** The "delayed structure" fix also shortens the schema to three fields (claim 05), so order and size are confounded. It reports 0% parse failures although half of one arm was truncated. A Sonnet cell fell from 93 to 60-63 on replication and was set aside as drift. "Frontier models are not immune" rests on p=0.092 and p=0.169 (claim 06). No held-out tuning problem arises, but many comparisons are uncorrected.

**For the plan (our reading).** "Prose first, format after" is a safe default for weak open models and heavy schemas, but is stronger than the evidence for current cheap closed workers. A narrower rule fits: keep the schema small, put the reasoning field before the answer, set a generous output cap, check the stop reason for truncation, and use a second formatting call only when a large schema is unavoidable on a hard task with a weak model. None of this tests Haiku 5.5, DeepSeek Flash, or agent tool use with long reports; transfer is by analogy from maths benchmarks. Forced tool calls with no text are a separate hazard (10% against 60% for GPT-4o-mini, Table 3).
