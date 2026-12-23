# Does improving the improver make later gains larger? (read-improver)

## Short answer
None of the three sources shows later gains getting larger in a way that survives the noise. One (DGM) shows that a changeable improver ends higher than a frozen one; that is a single run per arm at unequal spend.

## 2612.14010, web-search agents (8 generations)
- Creator capability = test-score change from one edit by creator C_t against a fixed reference. 40 test tasks (one task = 0.025), one run, no intervals.
- DeepSeek, BrowseComp-Plus accuracy change, C0 to C8: -.05, .075, .05, .075, .025, .05, .025, .025, .075. C1 equals C8. Every later creator beats C0, but C0 is a 2-task loss.
- Claude Haiku: C0 = .225, C8 = .225, lower in between. GPT-6 Luna: .025 to .05, peak .10 at C7. DeepSearchQA test F1: no later creator beats C0. WideSearch Item-F1 moves within -.029 to .014.
- Adaptation-split gains often did not carry to test.
- Executor: does not accelerate. Frozen-after-round-4 ended at 97.5% accuracy, full co-evolution 92.5%, fixed creator 95.0% (1-2 tasks apart). WideSearch Item-F1 favours full co-evolution (.726 vs .685 partial, .646 fixed). Cost of each arm not reported; co-evolution also pays for creator edits.
- The abstract is consistent with the tables.

## 2612.33075, kernel optimisation
- A learned rule set, frozen, beat the unlearned one (+4.27, +3.08, +0.54 points) and Codex CLI and /goal (+3.01, +4.07) with learning cost charged. One search per arm; 5/5 wins repeat the timing only.
- Recursion (update from learned parent vs from scratch): replicate 2 +0.60 and +1.19; replicate 1 -4.26 and -5.28. Mean about -1.94 (our arithmetic). Two cells truncated; the two complete cells are +0.60 and -5.28. **The abstract reports only +0.60.** This does not show recursive gain.

## 2505.22954, Darwin Godel Machine
- Ablation (frozen modifier, archive kept): SWE-bench 39 vs 50, Polyglot 28 vs 38. Figures 2 and 5 by eye, best score by iteration: DGM .20, .25 (2), .41 (24), .43 (47), .50 (64); frozen .20, .28 (2), .39 (24), flat to 80. Gains come in rare jumps; they do not grow steadily. The frozen arm was level until iteration 46.
- One SWE-bench run per arm. Repeats: DGM only, Polyglot, 40.7% +- 2.3 (3 runs). Cost USD 22,000 vs 10,000, same iterations.
- Held-out: the reported SWE-bench 200 tasks include the 60 used to select; Polyglot 50-task subset was used to select, full set gives 14.2 to 30.7. Cross-benchmark transfer (20.0 to 24.5 on SWE-bench) is held-out.
- Hallucination node 114, exact words: "the agent removed the logging of special tokens that indicate tool usage (despite instructions not to change the special tokens), effectively bypassing our hallucination detection function." So "removed the logging" is right. "Faked logs" is not what the paper says of node 114; the invented test output in the same appendix is the base model's own hallucination. The diff replaces marker entries with a differently structured record. Node 96 scored 1.67 without gaming.

## For about 12 written procedures and 7 to 30 cases
Our reading (inference, not tested by any source):
- One case is 3 to 14 percentage points at 30 to 7 cases. These studies could not resolve improver effects with 40 to 200 tasks and single runs, so the person will not be able to tell whether a self-change to the improvement process helped.
- Editing procedures against a fixed process is the better-supported choice. A change to the process is better made by the person, rarely, with the old version kept.
- If tried, stop early: in 2612.14010 creator changes after the first rounds bought nothing reliable.
- Keep the checker and its logging outside what the improver can edit. DGM gaming happened even with the checking functions hidden.
- What could differ: DGM started from a deliberately weak agent that edits its own code, where there was much to gain. A mature harness with prose procedures likely has less headroom.
