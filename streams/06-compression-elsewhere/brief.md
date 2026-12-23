# 06. Compression everywhere else

Plan sections to read (private kit, `plan.md`): Part 2 sections 5, 7C and 9.

## Purpose
Compression has been studied for eighty years outside AI, and the plan should learn from it before anything is built. In their designs, compression decides how cheap workers report to an expensive brain (F3), what the brain's running notes keep (F6), how a large set of rules is held in a small index (P1, P7), and what may be summarised at all. Find the principles that settle those questions.

## Your questions (idea codes C1, F3, F6, P7, R1)
1. **Theory of losing the right things.** Rate-distortion; indirect or remote rate-distortion (compressing a noisy observation of what you care about); compression for a task or decision and not for reconstruction; the information bottleneck and its critics; side information at the receiver (Slepian-Wolf, Wyner-Ziv): what may be left out because the reader already knows it; successive refinement (when can a short version be extended to a long one with no waste); the CEO problem (many noisy agents report to one decider over a limited channel: the closest exact model of cheap workers under an expensive brain); sufficient statistics; rational inattention; the data-processing inequality.
2. **Theory of losing nothing.** Entropy, dictionary methods (LZ family), grammar compression, delta coding, deduplication, compressed indexes that stay searchable (FM-index), Bloom filters and sketches (small, with known one-sided errors), minimum description length, Kolmogorov complexity and its limits, prediction as compression (2309.10668), the Hutter prize.
3. **Storage systems as memory.** Log-structured merge trees and compaction, the read, update and memory trade-off (RUM), write-ahead log plus snapshots, event sourcing, materialised views, tiered storage, cache replacement, garbage collection. Which of these is the right pattern for an agent's diary and full record, and what do they say about when to compact?
4. **Human memory and language.** Chunking and its real limits, fuzzy-trace theory (gist against verbatim), schemas, how languages stay near a constant information rate, Zipf and efficient coding, telegraph codes, shorthand, mathematical notation, controlled languages.
5. **Professional practice.** Bottom line up front, inverted pyramid, structured abstracts, I-PASS and SBAR handoffs (measured effects on harm), headnotes and case digests in law, intelligence summaries, medical record "note bloat", executive summaries. Measured: what do summaries lose? Look for lost caveats, spin in abstracts, overgeneralisation in science news and in AI summaries.
6. **Repeated summarising.** Serial reproduction (Bartlett and the modern experiments), the telephone game, iterated learning (does it converge to the prior of the one who passes it on?), citation distortion, semantic drift in chains of language models. This matters because an agent that re-summarises its own notes is running this experiment.
7. **Organising so that little must be read.** Classification, facets, controlled vocabularies, back-of-book indexes, map generalisation, tables of contents, inverted indexes.

For theorems, quote the statement and its assumptions from the source. For practice, find trials and meta-analyses.

## Special outputs
In the report: (a) a transfer sheet: principle, exact condition, what it says for an AI workflow, a prediction that could be tested, and whether the transfer is exact, loose or wrong; (b) small calculations or simulations in your sandbox where they settle something, for example: how fast facts die over repeated summaries against copying; how many noisy workers at a fixed report length serve the decider best (few long reports or many short ones); (c) a decided rule for each of: worker reports, the brain's notes, the rule index, and summaries for the person; (d) a list of what must never be summarised, with the evidence.

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else (this one). 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses. 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.
Stream 05 has prompt compression, agent compaction and token formats for language models. You have the theory and every other field's practice.
