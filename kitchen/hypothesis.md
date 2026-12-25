# The working hypothesis: a kitchen

This is a draft that may change. The aim in [intent.md](intent.md) stays as it is, and this page is measured against it.

**Who said it:** 🟢 the person · 🟣 added by the AI, not yet confirmed · 🔵 found in research

## In short

🟢 One process that finds its own way ("Shape B"). A strong AI leads, cheap AIs do the legwork, and fixed steps in code help the leader choose recipes from a library.

| Step | Who | What happens |
|---|---|---|
| 1. Read the order | Chef (strong leader) | 🟢 Decides whether a question is needed, and when |
| 2. Fill in the order slip | Chef | 🟢 Sets the effort, the type of lookup, how many recipes and which, and who cooks |
| 3. Fetch recipes | Code | 🟢 Searches the library. 🟣 The way the slip says |
| 4. Pick | Chef | 🟢 Chooses the recipe or recipes |
| 5. Cook | Line cooks (cheap helpers) | 🟢 Do the rest of the legwork |
| 6. Taste | Chef | 🟢 Checks "the way a chef does for line cooks" |

🟣 The chef decides. The code makes sure a decision was made, then carries it out.

## The dials

🟢 Effort is not one setting with three steps. Dials may change midway and differ between parts of a job. 🟣 A first set:

| Dial | Low | High |
|---|---|---|
| Thinking | answer directly | reason at length |
| Lookup | one recipe, quick search | wide search, several recipes |
| Tries | one cook | several cooks make the same dish |
| Checking | a glance | a strict check |
| Asking | state a guess and go on | ask first |

Open: how fine the dials are, and how the chef learns to set them.

## The recipe books

🟢 "Maybe there are different recipe books for different types of decisions." 🟣 A first set, tied to [the problems](problems.md):

| Book | Decides | Problems |
|---|---|---|
| Asking | Is it clear? Ask, or state a guess? | 1, 2, 20, 21, 24 |
| Effort | Where the dials start, and when to turn them | 11, 31, 32 |
| Crew | What runs side by side, what waits, how many cooks, what each is told | 3, 12, 19 |
| Cooking | How to do the work itself, such as ways of reasoning and planning | 13 |
| Tasting | How to pick and check, and whether it is what was meant | 4 to 10, 22, 23, 26, 28, 30 |
| Lessons | What gets added, changed or thrown out | 14, 15, 16, 27, 29 |

Problems 17 and 18, about the load on the person, and 25, a process that serves itself, belong to every book.

## The crew: a first draft

🟢 The questions: "What could get done in parallel? What needs the other first? What needs just one cook? How many might be needed?" 🟣 The answers:

| The work | The crew |
|---|---|
| Small | The chef does it |
| Parts that don't need each other | One cook per part, side by side |
| Some parts need others first | Write down what needs what. Code starts each part when its turn comes |
| One long chain | One cook. If it matters, several cooks each do the whole chain, and the best is picked |
| One AI already does it well | One cook. Extra cooks add little |

🔵 A trick from large web services: don't send a second worker at once. Send one only when the first takes [longer than usual](https://blog.acolyer.org/2015/01/15/the-tail-at-scale/). That cut long waits a lot for about 5% more work. 🟣 For us: start with one cook, and add a second when the first fails or gets stuck.

## What has been built already

🔵 A first look, not a full search. Parts of the kitchen exist. No single system with all the parts turned up.

| Part | Who built it | What they found | Watch out |
|---|---|---|---|
| Recipe book | [MetaSkill](https://arxiv.org/abs/2611.29274): 26 general methods, picked per task, switched if they don't fit | 65.2% solved, against 52.8% with ordinary skills only. Methods made up on the spot: 53.9%. The book merely pasted in: 55.1% | Used about 75% more tokens in that comparison. 89 tasks |
| Order slip | [AOrchestra](https://arxiv.org/abs/2602.03786): the leader writes instruction, context, tools and model for each helper | DeepSeek V3.2 rose from 46.7% working alone to 67.9% in this setup | Its cost rose from $0.03 to $0.14 a task |
| Crew plan | [Co-Coder](https://arxiv.org/abs/2606.00953): maps what needs what, then splits | Up to 14% more passed, up to 35% cheaper | Coding only, 28 tasks |
| Side by side | [LLMCompiler](https://arxiv.org/abs/2312.04511): borrowed from how compilers run code | Up to 3.7 times faster and 6.7 times cheaper | Compared with one step at a time, older models |
| Several cooks, one dish | [LLM-as-a-Verifier](https://github.com/llm-as-a-verifier/llm-as-a-verifier), [Fusion](https://openrouter.ai/blog/announcements/fusion-beats-frontier/), [Synth](https://trustedrouter.com/blog/fusion-evals-open-source) | Better than one try in all three | Makers' own tests. No prices for the first |

## What speaks against it so far

- 🔵 **The chef makes mistakes too.** In three research systems, [53 to 100%](https://arxiv.org/abs/2608.24306) of the errors in the final report came from the leader, not the helpers.
- 🔵 **The strongest AI isn't always the best chef.** With the same five cooks, GPT-5.5 as the one who merges scored [62.2 and Opus 4.8 scored 70.6](https://trustedrouter.com/blog/fusion-evals-open-source), although GPT-5.5 did better alone.
- 🔵 **More cooks can hurt.** With equal thinking, teams gained [81% on work that splits and lost 39 to 70% on step-by-step planning](https://arxiv.org/abs/2512.08296).
- 🔵 **Votes add little.** Five weaker AIs voting got [55% for $12.60, one stronger AI 87% for $7.24](https://arxiv.org/abs/2606.13003). 🟢 "No democracy replaces a head chef."

## Fields to learn from

🟢 Learn, don't copy: use what works, when it applies, and avoid what fails, "keeping in mind the conditions that led it to be so".

| Field | What it may teach | State |
|---|---|---|
| Computer science: chips, networks, search engines, the internet | Sharing out work, waiting, retrying, finding | Hardly covered |
| Military command | Orders that carry the intent | Hardly covered |
| Real kitchens | Many dishes at once, tasting | Not covered |
| Reasoning methods | Deduction, induction and others, as recipes | Not covered |
| Corporate strategy | Choosing between options | Not covered |
| Auditing processes | 🟢 Left open on purpose: which kind of audit is not defined | Not looked at yet |
| Libraries, medicine, aviation and others | Finding, checking, using lessons | Partly covered, topics 4 and 16 |

## Rule for rabbit holes

Go one level down. If it is still open, take the simplest answer that could work, mark it as a guess, and move on. Come back only if it causes a problem.
