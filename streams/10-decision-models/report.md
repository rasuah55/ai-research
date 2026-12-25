# Decision models and cheap scoring

> **Evidence only.** What this report used to recommend was judged against a narrower aim, so it has been [withdrawn](../../archive/withdrawn/10.md). The findings and their sources stand.

## In short

- **They exist and they work.** They are about as accurate as small ordinary models. Haiku 5.5 sorts 1,000 items for about 9 cents, a decision model for 3 to 8.
- **What they add is a usable "how sure".** Even that must be measured on your own items first.
- **Privacy differs by maker.** Google's version has a free tier, but [Google may use what you send](https://aistudio.google.com/docs/pricing).
- **With about 200 labelled examples, a simple old-style classifier can win.** On one set of e-mails it scored [0.79 against about 0.70](https://arxiv.org/abs/2610.32955).
- **Agreement between several adds little.** Cheap and dear judges [made the same mistakes](https://arxiv.org/abs/2609.29769).

## The models, checked on their makers' pages, 24 December 2026

Prices are per million tokens read. Most charge nothing for the answer.

| Model | Maker | Price | Your data | Notes |
|---|---|---|---|---|
| [GPT-6 Luna, Decisions API](https://developers.openai.com/api/docs/guides/decisions.md) | OpenAI | $0.10 | Not used for training by default; logs up to 30 days | 1 to 400 questions a request |
| [Gemini Decision 1](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) and [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | Google | $0.10, or free tier | Free tier: used to improve products | 1,000 questions; reads images, sound, video. 2 is still a preview in Google's business version |
| [Jev 1.16](https://typesafe.ai/pricing) | TypeSafe AI | $0.042, half price to 31 Dec | Not used for training; how long it is kept isn't stated | |
| [d1.2 and d1.2-ultra](https://www.liquid.ai/blog/d1-2) | Liquid AI | $0.02 and $0.042 | [May be used, except on paid endpoints](https://docs.liquid.ai/api/guides/your-data) | d1.3 is already listed |
| [pplx-decider-v1.3](https://docs.perplexity.ai/docs/decisions/decisions) and Flash | Perplexity | $0.02 and $0.01 | Not used to train text models; zero retention isn't the default | Open weights |
| [Nemotron 3.5 Decision 8B](https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b/modelcard) | NVIDIA | Free on OpenRouter | [Logged there](https://openrouter.ai/nvidia/nemotron-3.5-decision-8b:free) | Open. Its own card says the confidence isn't calibrated |
| [Microsoft-Decision-1](https://ai.azure.com/catalog/models/Microsoft-Decision-1) and [1.1](https://commandline.microsoft.com/microsoft-decision-model-ga/) | Microsoft | $0.042 | Not checked | 1.1 replaces it |
| [Lightning 4B](https://h2o.ai/products/lightning) | H2O | Own graphics card | Stays with you | Open |

All the models named here exist. Two are already outdated: Microsoft-Decision-1 and Liquid d1.2. One tracker lists [37 of them](https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index).

## How good are they?

- **About level with small ordinary models.** On six call-centre sorting jobs the best average was [an ordinary open model, 78.6](https://arxiv.org/abs/2611.22949), ahead of Gemini Decision 1 at 76.2 and Jev at 75.5.
- **Below methods built for the job.** Put into 24 published papers, Jev beat the paper's own method on [8 of 46 test sets and lost on 30](https://arxiv.org/abs/2611.20191).
- **Above a classifier with few examples.** With eight examples a class, two decision models won [12 of 13 tasks](https://arxiv.org/abs/2611.38951), all on financial texts.
- **As a re-ranker, about level on average** with [the best trained one](https://arxiv.org/abs/2612.33328): 6 to 7 points ahead on searches that need reasoning, 5 to 6 behind on ordinary ones. So it is worth a try only for the first kind.

### Can you trust the "how sure"?

- Often better than an ordinary model's stated confidence. On [18 labelling tasks](https://arxiv.org/abs/2609.24574) Jev beat 16 of 19 models at it, though its labels trailed the best model's on 14 of 15.
- Not when the truth is itself uncertain. Then Jev [overstated how likely its pick was](https://arxiv.org/abs/2610.03935).
- Not when the text tries to fool it. One planted comment [broke both accuracy and calibration](https://arxiv.org/abs/2611.27679). So never let one alone judge web pages or messages from strangers where a wrong yes does harm.

### Answering only when sure

This is the useful pattern: the cheap model decides the clear cases and passes the rest up.

- Passing about a third up to GPT-6 [slightly beat GPT-6 alone](https://arxiv.org/abs/2609.26550). On new kinds of work the share passed up reached 74%.
- **Leave a margin.** Taking the first cut-off that reaches the target on your labelled sample broke the promise in [147 of 190 trials](https://arxiv.org/abs/2610.36311). A strict statistical rule ("Learn then Test") broke it in none, but let the model decide less.
- A promise of 95% let Jev decide nearly everything. A promise of 99% let it decide [under half](https://arxiv.org/abs/2610.36311).
- The cut-off doesn't travel. One set on English held in [8 of 51 languages](https://arxiv.org/abs/2610.36311).

**A simple version you can do by hand** (own sums, [code](analysis/promise.py)). Fix the cut-off first. Then check this many accepted answers. If none is wrong, you can be 95% sure of the promise:

| Promise | None wrong | One wrong | Two wrong |
|---|---|---|---|
| 90% right | 29 | 46 | 61 |
| 95% right | 59 | 93 | 124 |
| 99% right | 299 | 473 | 628 |

*Wrong if* the items you check aren't a random sample of the ones it accepts, or if you move the cut-off after seeing them. A new cut-off needs new items.

## What it costs

Own sums for 1,000 items of 800 tokens: Jev 3 cents, Gemini Decision or GPT-6 Luna 8, Haiku 5.5 about 9, Sonnet 5.6 $1.70. **Price is no longer a reason to add one.** Reasons that remain: a free tier for public material, a "how sure" score, and up to 1,000 questions in one request.

## Agreement: what to use in place of z-scores

1. Use one scorer, with a cut-off checked by the table above.
2. If you want a second opinion, make it a different *kind* of check: code, a keyword rule or the source itself. Not a second small model.
3. If the two agree, accept. If they differ, a stronger model decides. Never average raw scores.

The worked example is in report [09](../09-skills-choosing-indexing/analysis/choose_skills.py). *Wrong if* two scorers turn out to make mostly different mistakes on your items.

## Open and unverified

- Google's free tier and its limits come from a page our script couldn't match word for word. Look at it once before relying on it.
- Most studies cover Jev, because it came first. The newer models have few outside tests.
- No study covers a personal news scan over months, with a count of what it missed.
- Fifteen of 70 findings are marked `reported`.
- A second reading judged 34 statements: 76% right, 18% overstated, 6% wrong. Every fault it found is fixed here.
