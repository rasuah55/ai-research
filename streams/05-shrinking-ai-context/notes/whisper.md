# WHISPER ("Merlin's Whisper") — stream 05, helper whisper

## What exists
- Paper: "Merlin's Whisper: Enabling Efficient Reasoning in LLMs via Black-box Persuasive Prompting", arXiv 2510.10528 (v1 Oct 2025, titled "Black-box Adversarial Prompting", method called AdvPrompt; later versions renamed). ACL 2026 long paper, DOI 10.18653/v1/2026.acl-long.917. Code: github.com/hemingkx/Whisper (raw README returned 404 from our fetch; the v1 link was hemingkx/AdvPrompt).
- Authors: Heming Xia et al. (PolyU and Sea AI Lab). Generator: gpt-4o-2024-05-13.
- No third-party replication or critique found in our searches.

## What works, and how much
- Qwen3-14B GSM8K: 1568 to 440 tokens (28.1%), accuracy 96.1 vs 95.9 (claim 05-whisper-01). This is the "3x" headline; it is the easiest benchmark.
- Qwen3-14B averaged over 4 math benchmarks: 63.0% of original tokens (37% cut), accuracy 89.6 vs 87.9 (claim 05-whisper-07).
- DeepSeek-R1-Distill-Qwen-14B: 78.0% overall, "up to 22%" cut (claim 05-whisper-07).
- Closed APIs, MATH-500 only: 46% cut for Claude-3.7-Sonnet-Thinking, 50% for Gemini-2.5-Pro-Thinking; authors say performance preserved; no accuracy numbers in text (claim 05-whisper-08).
- Out-of-domain, prompts found on math, applied unchanged: GPQA-Diamond 43.8% of tokens for Qwen3-14B, CommonsenseQA 41.2% (claim 05-whisper-09).
- Versus the plain "Be concise." baseline in the same paper: Qwen3-14B overall 88.0% vs Whisper 63.0% (claim 05-whisper-03). Whisper beats it on every model in Table 1.

## What does not work / caveats
- Gains are much smaller on DeepSeek-R1-Distill models (22% on 14B, 20% on 8B).
- The abstract's "~40% overall" is not what the per-model table shows; we could not reconstruct it.
- Search is per model: top endings differ by target (Claude got Emotion-II, Gemini RolePlay-IV). The "transfer" evidence is overlap of per-model top lists, not zero-shot transfer of one ending to an unseen model.
- Dev set is 100 MATH items; no variance reported; GSM8K-heavy; no Qwen3-235B or gpt-oss (stated in Limitations).
- Safety check: 300 outputs, judged by the authors themselves.

## What surprised us
- The best "Evidence" endings cite invented-looking studies ("a 2022 MIT study", "Stanford Mathematics Department study ... 98.7%") (claim 05-whisper-06). v1 called the best ending "false evidence" (claim 05-whisper-19). Our reading: the method works by making fabricated authority persuasive; that is a validity and honesty concern for any reuse.

## Rivals and replications (2025-2026), prompt-only
- PREMISE, arXiv 2506.10716 (2025): prompt-only optimizer with trace diagnostics; up to 87.5% fewer reasoning tokens, 69-82% lower cost; Claude 3.7 GSM8K 1253 to 267 tokens (claims 05-whisper-10/11). Weak spots: o1 got longer; Gemini MATH-500 fell to 82%. Baseline is plain CoT, not "be concise".
- CROP, AACL 2026, aclanthology.org/2026.aacl-long.45: length penalty inside prompt optimization; average 68% token cut (up to 80.6%); forward models Gemini 2.0 Flash and Qwen 2.5 7B, not reasoning models; meta-optimizer Gemini 3.1 Pro (claim 05-whisper-14).
- CONCISON, AACL 2026, arXiv-less, aclanthology.org/2026.aacl-long.268: single training-free system prompt; 24-62% token cut on strong models, 16-44% by family, about -1.1 pp accuracy across 18 models (claim 05-whisper-17).
- Lee et al., "How Well do LLMs Compress Their Own Chain-of-Thought?", arXiv 2503.01141: "Be concise" roughly 29% cut at near-equal accuracy for GPT-4o on MMLU-Pro Math; argues prompt-based compression is far from theoretical limits (claims 05-whisper-15/16).

## Still open
- Whether the Whisper endings hold up on newer reasoning models (gpt-oss, Qwen3-235B) and on the same tasks with more seeds.
- Whether a fair "be concise" baseline on closed APIs gives similar numbers (not reported).
- Repo contents and whether the released prompts match the paper.

## Promising sources not opened
- github.com/hemingkx/Whisper (code and top prompts; raw README 404 via our fetch).
- arXiv 2506.18810 (appeared in search; not checked).
- arXiv 2503.21614, survey of efficient reasoning (for other prompt-only baselines).
