# Worker reports: claim + quote + location (helper worker-reports-2)

Claim IDs are 05-worker-reports-2-NN.

## What exists
I found no study that compares cheap workers' claim+quote+location reports with free summaries and measures the stronger lead's accuracy and tokens. All evidence below is from neighbouring set-ups.

## What works, and when
- Keeping source text beats replacing it with model-written artifacts: 16-22 points in conversational memory QA (07). Adding artifacts beside the text cost nothing detected (08).
- In a sub-agent protocol ablation, removing raw tool evidence hurt most (05; size only in a figure).
- Per-document compression made far fewer errors than summarising many documents at once (02; observational).
- A string-match gate does catch invented quotes: 14 of 269 reports rejected, 12 re-cited correctly (20).
- Gold quotes instead of full context helped small readers a lot (11). This is a ceiling, not what a worker would deliver.

## What does not work
- A genuine quote is not support: 7.8% of accepted findings unsupported (20); claude-opus-5 had 98.0% verbatim quotes but 37.1% fully substantiating (06, a strict test).
- Weak models copy badly: claude-haiku-4.5 reached 24.9% end to end, largely from unfaithful quoting (19). Weak debaters fake more (15).
- Short units lose support: sentence-level citation forfeited a median 40% attribution gain (12).
- A reader with the full article beat a judge fed short verified quotes (13). Poor quote selection was a common error even from the honest side (18).
- A trained abstractive summariser beat a simple extractive selector on answer accuracy at about a tenth of the context (0.29 vs 0.19), though its citations could rarely be traced (22).
- Pointers can go unopened: 42-60% of runs never opened the report (16).
- Checking workers misses the lead's own errors, which were most of the final errors in two of three research systems (03).

## What surprised me
Anthropic's advice to write to files and pass references carries no measurement (01).

## Still open
- Token overhead of quotes in worker reports, and net effect on the lead's cost.
- Whether a lead actually uses quotes to reject wrong claims, and how often.
- Quote length: what is the best size.
- Quote selection bias (worker quotes only what agrees): no direct measurement found.

## Our reading
Require claim+quote+location, check the quote by script, but treat a pass as "the words exist", not "the claim holds". Allow quotes of a few sentences with qualifiers, keep the source file reachable, and have the lead reread the source for decisive claims. The accuracy gain for our setting is untested; a small A/B on our own streams would settle it.

## Not opened, promising
- https://arxiv.org/abs/2203.11147 (GopherCite, verified quotes)
- https://arxiv.org/abs/2305.13252 ("According to" prompting)
- https://arxiv.org/abs/2609.10046 (faithful evidence extraction)
- https://arxiv.org/abs/2607.12161 (token reduction is not cost reduction)
- https://aclanthology.org/2026.emnlp-main.849.pdf (copy-preserving compression)
