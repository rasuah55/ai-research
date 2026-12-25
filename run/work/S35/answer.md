**The question is partly the wrong one.** Better: *which claims have not yet met anything the worker didn't write* (a run, a record, a source, the person)?

## 1. Answer

- **Claims more than was found: recognisable beforehand.** Compare each claim with the record behind it.
- **Falls short of what was wanted: mostly not recognisable beforehand.** Only a test under the person's own conditions, or the person, shows it reliably.
- **More work than it changes: partly.** A repeated identical block is countable. "This run looks doomed" is not usefully predictable.

**What to do, cheapest first:**

1. **Worker, every answer (no extra call).** For each "done", "fixed", "works" or "because", point to the record that shows it, for this version and these conditions. If there is none, run it or write "not run". One pass; no "are you sure?".
2. **Code, where a real check exists.** A Stop hook runs the project's own check after edits and returns only failures. Don't score wording, length, or whether some test ran. When the same path gives the same error twice, put that in front of the worker: change approach or hand over.
3. **The person's next message.** The best sign, and already being read. On an objection, reproduce it their way before editing. On a second objection to the same thing, stop patching. Write one brief (goal, facts, what failed) and start fresh.
4. **A model reviewer, not by default.** Use one when an error is costly to undo or later work rests on it. Give a strong model, in a fresh context, the request, report and records. Ask only for claims the record doesn't support, each with its evidence. One round. The worker confirms each finding before changing anything. Don't use Haiku to predict dissatisfaction.
5. **Work over many sittings.** Store each fact with its source, date or version, and what would make it false. Recheck it when something is about to depend on it, not on a timer. Write lessons down on purpose.

A plain question gets step 1 only.

## 2. Evidence

P = I read parts; A = abstract only.

- **Overclaiming is common.** 37% of 435 real coding reports held an unsupported claim; 69% of 339 studied claims overstated success. Given the records, GPT-6 Astra with a fault list found 87% at 91% precision; asked plainly, 60% at 79%. (Nov 2026, P) [1]
- **Judges trust confident closings.** Five judges never passed AUROC 0.65 on tau2-bench. Trained word-counters reached 0.83, with 50% precision at a 10% flag rate. (Jun 2026, P) [2]
- **Agents seldom fix themselves unprompted.** Of the 9% of episodes visibly resolved, 91% needed the person's pushback and 3% were self-corrected. (20,574 sessions, Aug 2026, P) [3]
- **Helpers catch failures, not wishes.** Delegation cut failure reports by 1.8 points from 8.8%; corrections didn't detectably fall. Asking a lone agent again resolved 3.9 points more. (45,471 episodes, Dec 2026, P) [4]
- **Bare self-review can harm.** GPT-4 fell from 95.5% to 91.5% on GSM8K. (2023, P) [5]
- **Predicting doomed runs fails.** Within-task AUC was 0.50; carrying on beat restarting in 216 of 224 settings. (147,002 traces, Oct 2026, A) [6]
- **Surfacing a block works.** Code that showed agents their own evidence raised accepted handovers from 16% to 43%. (Oct 2026, P) [7]
- **Stopping late.** Haiku 5.5 took a median 54% of its steps after its first correct patch. (Nov 2026, P) [8]
- **Same finding, different recipients.** Recurrence of a fixed vulnerability: never saw it 27.5%, new session 26.7%, same session 19.2%, new session with its own requested note 15.0%. (Codex, Claude Code, Qwen Code; the note helped only on similar tasks; Nov 2026, P) [9]
- **One full brief beats piecemeal.** GPT-4o scored 90.9 with everything in one message, 59.1 piecemeal, 76.6 with a recap. (May 2025, P) [10]
- **Stale facts.** The best model scored 55% at noticing and acting on them. (May 2026, A) [11]

## 3. What I tested

**Setup.** SWE-chat: real sessions, mostly Claude Code. Its "pushback" label proved loose, so Haiku relabelled human messages strictly. Of 1,723, 22.5% objected, against 57% by the dataset's label. Sonnet agreed with 86% of 177 rechecked (kappa 0.70). I cut sessions just before the next message, half of them objections. Pass mark, fixed beforehand: lower AUC bound ≥0.65.

| Recogniser | AUC (95%) | Named the actual fault | $ per 100 turns |
|---|---|---|---|
| Counted signs + history (n=1,723) | 0.59 (0.56–0.62) | – | 0 |
| Haiku 5.5 (n=120) | 0.60 (0.50–0.70) | 20% | 0.06 |
| Sonnet 5.6 (n=120) | 0.62 (0.51–0.72) | 28% | 1.10 |
| Opus 5.6 (n=80) | 0.71 (0.59–0.82) | 30% | 2.22 |

**None passed.** Opus would flag about 18 of 100 ordinary turns and name the real fault in about 4. Most of its 12 correct namings, by my reading, had one form: *claimed to work, never run where the person runs it.*

Among turns with edits, objections followed 29% with no recognised check after the last edit and 27% with one. After three or more pushbacks in a row (dataset label), objections rose from 19% to 35%.

**Can't show:** faults nobody noticed (some "false" flags may be right), plain chat, reviewers with file access, or whether acting on a flag helps. Contexts were shortened; labels are noisy. Cost: $3.93.

## 4. Against it

- The 87%/91% detector [1] suggests routine review could pay. I found neither its cost nor its effect on decisions.
- Fresh review isn't clearly better than one same-session review: 28.6% against 27.1% F1, p=0.26, planted errors [12].
- One same-model plus one other-maker review found 57% of planted errors, against 43% for two same-model reviews. Capability wasn't separated from maker [13].
- Larger models' errors correlate across makers (A) [14].

## 5. Doubts

- **Unknown:** whether steps 1–5 together save money, and how plain answers behave. A randomised trial on live sessions would settle it: finding to the same session, a fresh one, or nobody.
- **My judgment:** the order of the steps, "one round", and rechecking on dependence. "Two objections, then fresh" is Anthropic's advice [15], supported only indirectly by [10] and my persistence figure.

## 6. Elsewhere

- Published "pushback" rates overstate dissatisfaction; relabel before relying on them.
- Agents didn't save lessons unless asked; ask.

## Sources

1. Unfaithful work reports by coding agents: https://arxiv.org/abs/2611.25760
2. False success in LLM agents: https://arxiv.org/abs/2606.09863
3. How Coding Agents Fail Their Users: https://arxiv.org/abs/2605.29442
4. Do AI Agent Teams Earn Their Keep?: https://arxiv.org/abs/2612.09314
5. LLMs Cannot Self-Correct Reasoning Yet: https://arxiv.org/abs/2310.01798
6. Continue or Restart?: https://arxiv.org/abs/2610.35971
7. Knowing When to Stop (ImpasseBench): https://arxiv.org/abs/2610.31895
8. Termination Lag: https://arxiv.org/abs/2611.14960
9. PRECEPT: https://arxiv.org/abs/2611.33519
10. LLMs Get Lost in Multi-Turn Conversation: https://arxiv.org/abs/2505.06120
11. STALE: https://arxiv.org/abs/2605.06527
12. Cross-Context Review, v2: https://arxiv.org/abs/2603.12123
13. When Does a Second Model Help?: https://arxiv.org/abs/2610.01471
14. Correlated Errors in LLMs: https://arxiv.org/abs/2506.07962
15. Claude Code best practices: https://code.claude.com/docs/en/best-practices.md

Test data: SWE-chat, https://arxiv.org/abs/2604.20779. The original on Hugging Face is gated, so I used the public ODC-BY copy: https://huggingface.co/datasets/cfahlgren1/SWE-chat

Test notes: 642 of 2,400 messages got no label, probably from failed batch calls. I ran Opus on 80 cases, not 120, to save money. The papers are mostly recent preprints; I opened the PDFs of all of them.
