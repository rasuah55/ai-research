# Stream 08 notes: where errors enter in orchestrator-worker systems (helper: handoff)

## What exists
- MAST (2503.13657): 1,642 traces, 7 frameworks, 14 modes. Shares are per mode across traces (e.g. FM-1.1 11.8%, FM-1.3 15.7%, FM-2.2 6.80%, FM-2.6 13.2%, FM-3.3 9.10%). It does not split errors by origin (brief, worker, report, merge), so it cannot give the origin shares asked for.
- Failure attribution: Who&When (2505.00212) reports best 53.5% agent and 14.2% step accuracy; Who&When Pro (2607.09996) best text step accuracy 73.9% but error-mode F1 22.2%. BLADE (2610.18780) adds handoff audits (+2.4 to +3.4 step points). "Same Question, Different Fault" (2612.30344) shows position sensitivity.
- Handoff and relay loss: "Lost Between Agents" (2612.21020), "Faithful, Not Corrective" (2607.09678), "Signed but Not Safe" (2611.07483), LaunderBench (2611.38579), compaction (2608.11242), verification-status laundering (2609.20211).

## What works, what does not, when
- Brief content: Anthropic's post gives four brief fields (objective, output format, tools/sources, boundaries). This is guidance only, with no ablation. The only controlled brief-content result is 2510.13935: a teacher-written instruction (background, procedure, common mistakes) raised MedQA by 10.6 points against 3.9 for retrieved passages, and same-teacher few-shot examples lowered accuracy. Error analysis says background knowledge fixes questions the small model always gets wrong; procedure and mistakes fix questions it wavers on.
- Structure vs summary: 2612.04274 (preregistered, 8,000+ workflows) found no interface effect that held across task sets. Once summaries were genuine, summaries beat structured handoffs by 7.6 points, reversing the earlier result. Single-agent reading the full request was cheapest.
- Provenance: 2611.38579 shows GPT-4o detects 97/100 weak-origin claims when asked directly, but after a prose briefing 76/100 answers launder them; a typed provenance field cut that to 3/100. This is the strongest evidence that bad reports lose the reason for trust.
- Relay chains: most loss occurs in the first two or three hops (2612.21020). A strong relay is nearly lossless; a weak 1.5B relay makes format matter 8.7 times more (2607.09678).

## Surprises
- COPE (2506.11578) is not a step-by-step vs goal-only study. Its plan ablation on Llama-1B: none 25.2%, guideline 23.2%, goal 30.2%. This is one small math test and runs against detailed instructions.
- Within 2612.04274, the summary-vs-structure sign flipped when summary workers returned real content. Measurement artifacts drove early effects.

## Open
- No paper gives origin shares (brief vs worker vs report vs merge) for orchestrator-worker systems.
- Step-by-step vs goal-only for weak workers in LLM delegation is not settled. Mini-BEHAVIOR-Gran (2604.17019) is embodied, U-shaped, not LLM.
- "Governance at the Boundary" (2608.16055, authors not confirmed) attenuation: 0% single loop, 56% pipeline, 85% orchestrator-subagent on a 32B model; 3-6% on gpt-4.1-mini. Verified; strong capability dependence.

## Promising sources not opened
- Shawn 2026 (verified via 2607.09678 links); Wang et al. 2026b on compaction; "Summarized Away" (Zenodo, not opened); HTN-Orchestrate (https://arxiv.org/pdf/2610.22195); Orchestra-o1 (https://arxiv.org/pdf/2606.13707).
