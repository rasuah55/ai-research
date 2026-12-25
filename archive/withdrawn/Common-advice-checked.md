# Common advice, checked

Tips that circulate about running AI agents, held against the evidence in this repository. 24 December 2026.

| Advice | Verdict | Why |
|---|---|---|
| Shortlist skills by search, tags or folders, then let a scorer pick | **Right, but only for large libraries** | The best tested order at [10,000 skills](https://arxiv.org/abs/2612.33864). Up to about 1,000, one first step that [reads the whole list](https://arxiv.org/abs/2610.18522) does as well. Use meaning-based search: [keyword filtering hurt](https://arxiv.org/abs/2606.17519). |
| Use many small scorers for speed and agreement | **Skip** | One scores a whole list in under a second. More of them [repeat the same mistakes](https://arxiv.org/abs/2605.29800). |
| Vary the shortlist's length with the request | **No gain shown** | Claude Sonnet 4.6 [picked better when the right tool was listed](https://arxiv.org/abs/2605.24660), 93.1% against 87.1%. But it was listed less often, so a fixed five did slightly better overall: 73.3% against 71.7%. |
| Treat similarity scores as chances of being right | **Wrong** | They need calibrating on your own items first. Cut-offs [break on new kinds of data](https://arxiv.org/abs/2610.36311). |
| Put stable text first, changing text last | **Right** | A change near the start makes everything after it cost full price. |
| Give subtasks to helpers with their own context | **Right on long jobs** | Cheap helpers for legwork save [about a third](../../streams/08-strong-brain-cheap-workers/report.md). On short jobs they add cost. |
| Add a memory manager (MemGPT or Letta style) | **Skip** | In one benchmark, sending the full text scored [42.2, MemGPT 28.3](https://arxiv.org/abs/2507.05257). Plain files with search do the job. |
| Let a cheap model tidy the context every turn | **Wrong on cost and quality** | It breaks the cache each time. On Opus a 60,000-token call doubles from $0.012 to $0.024 ([sums](../../streams/06-compression-elsewhere/analysis/relay.py)). Each rewrite also [loses details](https://arxiv.org/abs/2610.31710). |
| Shorten at 60 to 75% of the window | **Only by accident** | The right point depends on price, not on the window's size. For a 200,000 window it lands close to our cheapest point on Opus. For a million it is far too late on cost. Claude Code's default did [better than an earlier cut](https://arxiv.org/abs/2612.05657). |
| Shorten early, because long contexts rot | **Half right** | Counting and combining facts do get worse with length. But shortening loses rules and details at once. Start a fresh session per job instead. |
| Route like a mixture of experts (top-p, null experts) | **Doesn't apply** | That happens inside a model during training. The useful part is plain: let the number of helpers vary, and allow "none". |
| Let routing learn from use (bandits) | **Not for one person** | [60 options need about 5,400 uses](../../streams/09-skills-choosing-indexing/analysis/choose_skills.py) to learn, and "was that good?" is hard to score. |
| Cheap model first, step up if it fails | **Right with a real check** | The check must catch at least 82% of failures ([report 08](../../streams/08-strong-brain-cheap-workers/report.md)). |
| Drive a chatbot's website from an agent, to use its free quota | **Don't** | Details below. |

## Bridges to a chatbot's website

These tools send an agent's requests through your logged-in browser.

- Of three packages named in such tips, we found one: [gemini-mcp-bridge](https://www.npmjs.com/package/gemini-mcp-bridge), first published on 11 December 2026. Its own page says that it is unofficial, that chats and code go to Google, and that automating the web page may put the account at risk. The other two weren't in the registries we checked, under those names. Be wary of a package with a name someone only remembers.
- We have not read Google's terms on this point.
- **What it would risk:** the account behind your mail and files, for a quota that can be had safely.
- **Instead:** Google's decision models have [a free tier](https://aistudio.google.com/docs/pricing) through the official door. What you send may be used to improve Google's products, so send public material only. For long research, paste the question in by hand and save the report as a file.
