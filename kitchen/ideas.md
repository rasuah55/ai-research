# All ideas

The first 175 are the list of the second round. 176 to 199 were found later to be missing from it. 200 to 242 were collected in the main chat. An idea is here because someone raised it, not because it is right.

**What we have** is the strongest support found so far. It says how well an idea was looked at, not whether it is good. Simple readers sorted this and a script checked their quotes, so some cases could be sorted differently. Verdicts are left out on purpose, so that they don't steer a fresh look. They are in [old-verdicts.md](../archive/old-verdicts.md).

| What we have | Ideas |
|---|---|
| Compared in a small test | 24 |
| Seen working once | 9 |
| A source found in the last round | 9 |
| Earlier research | 90 |
| Reasoning only | 33 |
| Nothing yet | 10 |

## 1 to 175

| No. | Idea | What we have | Where |
|---|---|---|---|
| 1 | The smartest model decides on a tight budget; a cheap, capable one does the handiwork, which means doing things, not only reading. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 2 | The cheap model condenses what the strong one needs to decide. How to condense is set by the process, not by either model. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 3 | An orchestrator that only queues questions, so that none suffers from a bloated context. | Earlier research | [08-strong-brain-cheap-workers/claims/session-shape.jsonl](../streams/08-strong-brain-cheap-workers/claims/session-shape.jsonl) |
| 4 | One long session for the strong model instead of a queue. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 5 | The strong model keeps a diary, plans for different scenarios, and is called in batches. | Earlier research | [01-harnesses/report.md](../streams/01-harnesses/report.md) |
| 6 | Decision steps that make the orchestrator consider the right things. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 7 | No model sees the whole context, so bias doesn't reach the finer tasks. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 8 | Cheap workers only read, search and extract. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 9 | Limit the strong model by its effort setting, not by a hard cap. Or let the system set the effort. | Earlier research | [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md) |
| 10 | Panels of cheap models, unanimous decisions, roles, adversarial reviews, tiered drafting, routing and cascading. | Compared in a small test | [results/Tests-1-and-2.md](../evidence/results/Tests-1-and-2.md), [07-several-models/report.md](../streams/07-several-models/report.md) |
| 11 | Skills with brief descriptions: more expertise without a bloated context. | Compared in a small test | [work/S37/answer.md](../archive/run/work/S37/answer.md) |
| 12 | A web of skills in any number of dimensions. Or one small index instead. | A source found in the last round | [work/S38/answer.md](../archive/run/work/S38/answer.md) |
| 13 | A large, indexed library with tags and several ways of finding things. | Earlier research | [16-large-linked-libraries/claims/own.jsonl](../streams/16-large-linked-libraries/claims/own.jsonl) |
| 14 | Protection for when a description misses something, for example by scoring the full procedure. | Earlier research | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 15 | Rulesets turned into a dense index. | Earlier research | [05-shrinking-ai-context/notes/first-searches.md](../streams/05-shrinking-ai-context/notes/first-searches.md) |
| 16 | Different frameworks for different work, mixing parts when each helps most; pyramid structures. | A source found in the last round | [work/S38/answer.md](../archive/run/work/S38/answer.md) |
| 17 | What computer science knows about indexing, search, retrieval and sorting. | Earlier research | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 18 | Narrow the library to a shortlist by keyword or meaning, folders, webs and tags, and let several scoring models pick. The shortlist grows or shrinks with the task, and "none" is allowed. Scores show rank, not certainty. | Earlier research | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 19 | Score every skill for relevance, for strong and cheap models both. | Earlier research | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 20 | Code follows the links between entries, so the strong model doesn't have to. | A source found in the last round | [work/S38/answer.md](../archive/run/work/S38/answer.md), [16-large-linked-libraries/claims/own.jsonl](../streams/16-large-linked-libraries/claims/own.jsonl) |
| 21 | Give each entry many names and example requests, and add more after every miss. | Earlier research | [16-large-linked-libraries/claims/own.jsonl](../streams/16-large-linked-libraries/claims/own.jsonl) |
| 22 | About twelve procedure cards, chosen by rule and tested before they are promoted. | A source found in the last round | [work/S38/answer.md](../archive/run/work/S38/answer.md) |
| 23 | Give a task to a fresh helper that has only the one skill and the facts it needs. | Earlier research | [05-shrinking-ai-context/claims/long-or-fresh.jsonl](../streams/05-shrinking-ai-context/claims/long-or-fresh.jsonl) |
| 24 | A manager that swaps memories, files and instructions in and out as the work changes. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 25 | A cheap side model that assembles a small, clean context for the main one. | Reasoning only |  |
| 26 | Only add to a conversation until a limit, then shorten once. Stable text first, changing text last. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 27 | A "worth reading?" filter before any model reads. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 28 | Models that only score or say yes or no: run several and keep what they agree on most, using statistics. Use them wherever else they help. | Compared in a small test | [results/Tests-1-and-2.md](../evidence/results/Tests-1-and-2.md), [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 29 | The strong model writes a yes/no checklist once; a scoring model grades the work against it. | Compared in a small test | [results/Tests-1-and-2.md](../evidence/results/Tests-1-and-2.md) |
| 30 | Ask the AI to consider what the person is after. | Reasoning only |  |
| 31 | What psychology and sociology know about getting good work. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 32 | Methods of step-by-step self-improvement, and of compression, from any field. | Earlier research | [06-compression-elsewhere/report.md](../streams/06-compression-elsewhere/report.md) |
| 33 | Learn from use which skill works best. New skills and work without a clear pass or fail are the weak spots. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md), [work/S30/links.md](../archive/run/work/S30/links.md) |
| 34 | No self-tuning while running. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md) |
| 35 | Forums and discussions for fast-moving topics; searching beyond one language. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md) |
| 36 | Simulations that use free cloud machines and other AI websites in creative ways. | Nothing yet |  |
| 37 | Share the intent, not the method. One coordinator and one living document. Keep the checker away from cost and schedule. No meetings, layers or chains of sign-offs. Two answers made apart for judgments that matter. Teams end when their question does. Share between rounds, not all the time. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 38 | When something stops, a fresh session continues from a saved status. Limits are agreed in advance. | Seen working once | [work/S41/whole.md](../archive/run/work/S41/whole.md), [01-harnesses/report.md](../streams/01-harnesses/report.md) |
| 39 | Settle what is meant first. | Earlier research | [08-strong-brain-cheap-workers/claims/escalation.jsonl](../streams/08-strong-brain-cheap-workers/claims/escalation.jsonl) |
| 40 | Give several sessions the same thing with different jobs: design it from scratch, break it, cut it down, borrow from another field, walk through it, count the cost, read it as a newcomer. Then let them argue only about what is still open, each against its own choice. One writer puts it together, one fresh session checks it, and it stops. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 41 | Draft the whole before the parts. Walk through it on paper before running it. Count the managing too. Sort additions into now, later or never. Don't show the builders the test. Check that blind is blind. | Reasoning only | [work/S2/answer.md](../archive/run/work/S2/answer.md), [04-other-fields-improve/report.md](../streams/04-other-fields-improve/report.md) |
| 42 | Limit the brain without making the end result worse. Tight limits do harm, and so do long outputs. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 43 | Give the brain its own notes, skills and decision steps, so that a limit hurts less. | Earlier research | [01-harnesses/report.md](../streams/01-harnesses/report.md), [work/S37/answer.md](../archive/run/work/S37/answer.md) |
| 44 | The process decides how to build and condense, not any one model. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 45 | Interweave the ideas in layers instead of parking them. | Reasoning only |  |
| 46 | Aim for both: know which techniques work, and have something that works. | Nothing yet |  |
| 47 | End every piece of research with a decision: use, skip or test. | Nothing yet |  |
| 48 | Find out what already exists and improve on it, instead of repeating it. | Earlier research | [01-harnesses/report.md](../streams/01-harnesses/report.md) |
| 49 | Let the first analysis decide whether to think more or search more. | Reasoning only |  |
| 50 | Judge a source by what it settles, not by a simple score. | Nothing yet |  |
| 51 | Cast the widest net possible, and don't let our own biases steer the search. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 52 | Build systems that are better than the people and models who build them. | Reasoning only | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md) |
| 53 | A stronger model can save money when the process around it is efficient. | A source found in the last round | [work/S39/answer.md](../archive/run/work/S39/answer.md), [work/S40/answer.md](../archive/run/work/S40/answer.md), [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md) |
| 54 | Plan with one model and carry out the plan with another. | Compared in a small test | [work/S39/answer.md](../archive/run/work/S39/answer.md) |
| 55 | Move work to whichever subscription has room. Run several threads at once if something keeps track of them. | A source found in the last round | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 56 | Do research beside the building work, not before it. | Nothing yet |  |
| 57 | Pay for a review only where a mistake would cost more than the review. | A source found in the last round | [work/S36/answer.md](../archive/run/work/S36/answer.md) |
| 58 | Take bigger steps that cover more ground, and skip the tiny tests. | Earlier research | [14-proof-before-work/report.md](../streams/14-proof-before-work/report.md) |
| 59 | Let anything that repeats run by itself. | Seen working once | [work/S34/changes.md](../archive/run/work/S34/changes.md), [work/S30/ideas.md](../archive/run/work/S30/ideas.md) |
| 60 | Put choices in settings, not in code. | Reasoning only |  |
| 61 | Keep separate tracks separate, but share what they learn. | Nothing yet |  |
| 62 | Use the expensive model at the edges: writing the rules, checking at set points, and helping when work is stuck. | Earlier research | [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md), [work/S42/verdict.md](../archive/run/work/S42/verdict.md), [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 63 | Give it short advice calls, with a limit for each task. | Earlier research | [08-strong-brain-cheap-workers/claims/advisor.jsonl](../streams/08-strong-brain-cheap-workers/claims/advisor.jsonl) |
| 64 | Let it turn its judgment into questions and rules once. Cheap models then use them many times. | Earlier research | [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md), [tests/1-haiku-as-check/score.txt](../evidence/tests/1-haiku-as-check/score.txt) |
| 65 | Try it as planner, as reviewer and as rescuer, with everything else kept the same. | Earlier research | [08-strong-brain-cheap-workers/notes/lead.md](../streams/08-strong-brain-cheap-workers/notes/lead.md), [work/S39/answer.md](../archive/run/work/S39/answer.md) |
| 66 | Let it repair only the narrow failure. The first worker finishes the job. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 67 | Spend on a better condenser before a bigger decider. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 68 | Cut work into small single steps over small pieces, do them side by side, then combine. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md), [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md) |
| 69 | Give weak workers a simple goal, not detailed steps. | Earlier research | [08-strong-brain-cheap-workers/claims/handoff.jsonl](../streams/08-strong-brain-cheap-workers/claims/handoff.jsonl) |
| 70 | Give cheap models fixed roles, and say what each must never do. Let strong ones organise themselves. | Earlier research | [08-strong-brain-cheap-workers/claims/format-roles.jsonl](../streams/08-strong-brain-cheap-workers/claims/format-roles.jsonl) |
| 71 | Pick a second model by where it fails differently on our own work, not by its maker. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 72 | Split up only what is independent. Keep step-by-step planning in one place. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md), [07-several-models/report.md](../streams/07-several-models/report.md) |
| 73 | Use plain code for anything mechanical: routes, order, limits, permissions, retries. | Seen working once | [work/S34/changes.md](../archive/run/work/S34/changes.md), [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 74 | Restart a failed draft from a clean page, unless the error is tiny. | A source found in the last round | [work/S35/answer.md](../archive/run/work/S35/answer.md), [work/S42/verdict.md](../archive/run/work/S42/verdict.md), [03-repetition-maths-cs/report.md](../streams/03-repetition-maths-cs/report.md) |
| 75 | Reuse plans for tasks that repeat. | Earlier research | [08-strong-brain-cheap-workers/claims/compiler.jsonl](../streams/08-strong-brain-cheap-workers/claims/compiler.jsonl) |
| 76 | Set the effort for each step: low for mechanical steps, high for decisions. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 77 | Let code check the strong model's plan before it runs: order, dependencies, and what to do if a step fails. | Reasoning only |  |
| 78 | Choose the proof before the procedure. First say what would show that the job is done. | Earlier research | [14-proof-before-work/report.md](../streams/14-proof-before-work/report.md) |
| 79 | Keep the same facts for each entry: when to use it, when not to, what goes in and out, how to check it, how to recover, what it costs, and where it helped or harmed. | Reasoning only | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 80 | Build entries from failures we saw and methods that already worked. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md) |
| 81 | Let an entry in only after it catches a real error or saves work, without spoiling a similar case. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md), [work/S38/answer.md](../archive/run/work/S38/answer.md) |
| 82 | Break big outside skills into parts, each with its own trigger. | Earlier research | [02-self-improving-ai/claims/skill-evolution.jsonl](../streams/02-self-improving-ai/claims/skill-evolution.jsonl) |
| 83 | Borrow a method from another field when the failure it prevents exists here too. | Reasoning only |  |
| 84 | Keep three kinds apart: entries that find something out, that do something, and that check. Never put the checks to a vote. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 85 | Always allow “no extra process”. | Compared in a small test | [work/S37/answer.md](../archive/run/work/S37/answer.md) |
| 86 | Let a cheap, broad pass keep about 30 candidates, then let a sharper judge rank them. | Earlier research | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 87 | Search once for the whole task and once for each part. Then add whatever those entries depend on. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md) |
| 88 | Score each entry for each part of the task: absent, partial, complete or unknown. Pick the least costly set that covers everything. | Earlier research | [16-large-linked-libraries/claims/own.jsonl](../streams/16-large-linked-libraries/claims/own.jsonl) |
| 89 | Now and then, look at what was left out. | Earlier research | [16-large-linked-libraries/claims/own.jsonl](../streams/16-large-linked-libraries/claims/own.jsonl) |
| 90 | Treat finding an entry and deciding how much of it to load as two choices. | Earlier research | [09-skills-choosing-indexing/claims/duet.jsonl](../streams/09-skills-choosing-indexing/claims/duet.jsonl) |
| 91 | Stack summaries in layers, each one covering the layer below. | Earlier research | [06-compression-elsewhere/claims/duet.jsonl](../streams/06-compression-elsewhere/claims/duet.jsonl) |
| 92 | Repeat the hard rules in every message, so that shortening can't erase them. | Earlier research | [05-shrinking-ai-context/claims/read-rules-lost.jsonl](../streams/05-shrinking-ai-context/claims/read-rules-lost.jsonl) |
| 93 | Ask many small questions in one call, and let code add up the answers. | Compared in a small test | [tests/1-haiku-as-check/score.txt](../evidence/tests/1-haiku-as-check/score.txt), [10-decision-models/report.md](../streams/10-decision-models/report.md) |
| 94 | Use three bands: accept the sure ones, retry only the failed points, and send the unsure middle to a stronger model. | Earlier research | [10-decision-models/claims/duet.jsonl](../streams/10-decision-models/claims/duet.jsonl) |
| 95 | Trust a score only after checking it against examples with known answers. Past ratings could serve. | Compared in a small test | [tests/1-haiku-as-check/score.txt](../evidence/tests/1-haiku-as-check/score.txt) |
| 96 | Let disagreement decide what gets checked, not only agreement decide what is kept. | Compared in a small test | [work/S36/answer.md](../archive/run/work/S36/answer.md), [07-several-models/claims/leftovers.jsonl](../streams/07-several-models/claims/leftovers.jsonl) |
| 97 | Mix makers, because models trained alike make the same mistakes. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 98 | Try simpler tools first: a re-ranker, a classifier, or a one-word answer from a cheap model. | Compared in a small test | [work/S41/whole.md](../archive/run/work/S41/whole.md), [08-strong-brain-cheap-workers/claims/code-checks.jsonl](../streams/08-strong-brain-cheap-workers/claims/code-checks.jsonl) |
| 99 | Other uses: tagging against a fixed list, sorting images and PDFs, dividing a budget, and testing a prompt each time it changes. | Earlier research | [10-decision-models/claims/duet.jsonl](../streams/10-decision-models/claims/duet.jsonl) |
| 100 | Start with public material, and check what each service keeps. | Earlier research | [10-decision-models/report.md](../streams/10-decision-models/report.md) |
| 101 | Make the orchestrator plain code or a checklist, not another model. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md) |
| 102 | Treat two kinds of long output differently. Cutting reasoning hurts, while long prose drifts. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 103 | Change the diary by small patches, and never rewrite it whole. | Earlier research | [02-self-improving-ai/claims/bloat-drift.jsonl](../streams/02-self-improving-ai/claims/bloat-drift.jsonl) |
| 104 | Give everyone one shared board to read from and write to. | Earlier research | [08-strong-brain-cheap-workers/claims/fanout-fit.jsonl](../streams/08-strong-brain-cheap-workers/claims/fanout-fit.jsonl) |
| 105 | Let code copy exact words, numbers and names. Summaries lose them. | Seen working once | [work/S41/whole.md](../archive/run/work/S41/whole.md), [05-shrinking-ai-context/claims/lost-first.jsonl](../streams/05-shrinking-ai-context/claims/lost-first.jsonl) |
| 106 | Keep the claim, the exact quote and its place apart, and keep guesses separate from facts. | Earlier research | [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 107 | Reason in plain words first, and put the result into a format later. | Earlier research | [05-shrinking-ai-context/claims/reader-format.jsonl](../streams/05-shrinking-ai-context/claims/reader-format.jsonl) |
| 108 | Keep the full record searchable, with a standing rule to search it before finishing. | Seen working once | [work/S41/whole.md](../archive/run/work/S41/whole.md), [06-compression-elsewhere/claims/duet.jsonl](../streams/06-compression-elsewhere/claims/duet.jsonl) |
| 109 | Hand over the goal, the limits that could change the result, what the next one may do, the evidence so far, and what is still needed. | Seen working once | [work/S41/whole.md](../archive/run/work/S41/whole.md), [06-compression-elsewhere/report.md](../streams/06-compression-elsewhere/report.md) |
| 110 | Pass long material by reference, and check that the receiver can open it. | Seen working once | [work/S41/whole.md](../archive/run/work/S41/whole.md) |
| 111 | Let a program look through long material instead of reading it all in. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md), [08-strong-brain-cheap-workers/claims/rlm.jsonl](../streams/08-strong-brain-cheap-workers/claims/rlm.jsonl) |
| 112 | Learn how to condense from cases where the full version worked and the short one failed. | Earlier research | [05-shrinking-ai-context/claims/masking-vs-summary.jsonl](../streams/05-shrinking-ai-context/claims/masking-vs-summary.jsonl) |
| 113 | State the purpose neutrally. Don't tell those who gather evidence which answer is hoped for. | Earlier research | [11-psychology-sociology/claims/duet.jsonl](../streams/11-psychology-sociology/claims/duet.jsonl) |
| 114 | Keep receipts: code compares what is claimed with what the tools really returned. | Compared in a small test | [work/S36/answer.md](../archive/run/work/S36/answer.md) |
| 115 | Treat “not found” as a claim that needs its own check. | Reasoning only |  |
| 116 | Say which it is: not searched, not reachable, not settled, or contradicted. | Reasoning only |  |
| 117 | Look for the one fact that would overturn the conclusion. | Reasoning only |  |
| 118 | Check every condition on the same candidate. Never build a winner from several. | Reasoning only |  |
| 119 | Count origins, not copies. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md) |
| 120 | Work out important numbers again from their parts. | Reasoning only |  |
| 121 | Give a fresh checker the task and the evidence before the earlier verdict. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 122 | Let a model from another maker check. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 123 | Do one pass that looks for what is missing, not rounds of criticism. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md), [work/S36/answer.md](../archive/run/work/S36/answer.md) |
| 124 | Check some work that nobody flagged. | Reasoning only | [work/S36/answer.md](../archive/run/work/S36/answer.md) |
| 125 | Say what wasn't checked. Written, tested and seen working are three different claims. | A source found in the last round | [work/S36/answer.md](../archive/run/work/S36/answer.md), [14-proof-before-work/report.md](../streams/14-proof-before-work/report.md) |
| 126 | Stop when there is enough to decide, not when everything is covered. | Compared in a small test | [work/S41/whole.md](../archive/run/work/S41/whole.md), [13-does-it-work-when-to-stop/report.md](../streams/13-does-it-work-when-to-stop/report.md) |
| 127 | Stop when the next step is unlikely to change the decision. | Compared in a small test | [work/S41/whole.md](../archive/run/work/S41/whole.md), [13-does-it-work-when-to-stop/report.md](../streams/13-does-it-work-when-to-stop/report.md) |
| 128 | Write down in advance which result means continue, change or stop. | Earlier research | [04-other-fields-improve/claims/science-correction.jsonl](../streams/04-other-fields-improve/claims/science-correction.jsonl) |
| 129 | Allow one follow-up round, and only for a named gap. | Earlier research | [07-several-models/report.md](../streams/07-several-models/report.md) |
| 130 | Bring in a stronger model on hard signs, such as a failed test, and never on a model's own confidence. | Earlier research | [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md) |
| 131 | Try the cheapest correction that fits the kind of failure first. | Reasoning only |  |
| 132 | After no progress twice, change the source or the method, narrow the claim, or record the gap. | Earlier research | [02-self-improving-ai/claims/dig-self-correction.jsonl](../streams/02-self-improving-ai/claims/dig-self-correction.jsonl) |
| 133 | Work backwards from the finished result. | Reasoning only |  |
| 134 | Do cheap checks first when they could make a lot of later work unnecessary. | Reasoning only |  |
| 135 | When something changes, redo only what depends on it. | Reasoning only |  |
| 136 | Give advice with a switch point: what would change the choice. Include doing nothing. | Reasoning only |  |
| 137 | Ask the person only when meaning, permission, money or taste decides, and give a recommendation. | Reasoning only | [08-strong-brain-cheap-workers/claims/escalation.jsonl](../streams/08-strong-brain-cheap-workers/claims/escalation.jsonl) |
| 138 | Find where the missing thing was last present and where it was first absent. | Reasoning only |  |
| 139 | Ask which failed: the choice of process, the plan, the work, or the judge. | Earlier research | [13-does-it-work-when-to-stop/report.md](../streams/13-does-it-work-when-to-stop/report.md) |
| 140 | For the library, tell apart a gap, an entry not found, a wrong pick, and a right entry used badly. | Earlier research | [09-skills-choosing-indexing/report.md](../streams/09-skills-choosing-indexing/report.md) |
| 141 | Change the smallest part that explains it. Test the failure and a nearby success again, and keep the old version. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md) |
| 142 | Keep every failure as a later test. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md) |
| 143 | Save the points where cheap methods failed, and replay them with a stronger model later. | Earlier research | [work/S12/answer.md](../archive/run/work/S12/answer.md) |
| 144 | Count total spend for each good answer, with failures and retries included. | Earlier research | [05-shrinking-ai-context/claims/code-action.jsonl](../streams/05-shrinking-ai-context/claims/code-action.jsonl) |
| 145 | Count decisions settled for each minute the person spends checking. | Nothing yet |  |
| 146 | Record the simplest version first, to compare with. | Earlier research | [03-repetition-maths-cs/report.md](../streams/03-repetition-maths-cs/report.md) |
| 147 | Change one thing at a time, and replay saved inputs. | Earlier research | [02-self-improving-ai/report.md](../streams/02-self-improving-ai/report.md) |
| 148 | Use real questions whose answers can still change something. | Nothing yet |  |
| 149 | Include a trivial task, a false premise, and a question that can't be answered. | Reasoning only |  |
| 150 | Try unfamiliar kinds of work, with the checks written first. | Reasoning only |  |
| 151 | Measure a part by adding it and taking it away: what it rescues and what it spoils. | Earlier research | [01-harnesses/claims/thrown-away.jsonl](../streams/01-harnesses/claims/thrown-away.jsonl) |
| 152 | Compare plans on paper, and carry out only the ones that differ. | Nothing yet |  |
| 153 | Let one rare, serious mistake outweigh a good average. | Reasoning only | [work/S30/design.md](../archive/run/work/S30/design.md) |
| 154 | Test whether an AI bends to a stated preference, or to peers who all agree on something wrong. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 155 | Describe the task clearly instead of using personas, tips, threats or emotion. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 156 | Try prompt endings that cut overthinking. | Earlier research | [08-strong-brain-cheap-workers/report.md](../streams/08-strong-brain-cheap-workers/report.md) |
| 157 | Let the results choose the languages, and keep each original quote beside its translation. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md) |
| 158 | Search forums the way people there talk, follow the links they share, and label it as “people say”. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md) |
| 159 | Start with a broad map, then judge, then write one card for each item. | Reasoning only |  |
| 160 | For each question, find the strongest source and one counterexample. | Earlier research | [11-psychology-sociology/report.md](../streams/11-psychology-sociology/report.md) |
| 161 | Keep all the conditions together when searching, and apply them when judging. | Reasoning only |  |
| 162 | Follow a good source's references before looking for who cites it. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md) |
| 163 | Make every finding change something, become a test, or be dropped with a reason. | Earlier research | [04-other-fields-improve/report.md](../streams/04-other-fields-improve/report.md) |
| 164 | Use our own findings on our own way of working. | Reasoning only |  |
| 165 | Don't assume that a person and an AI together do better than the better one alone. | Reasoning only |  |
| 166 | Keep apart what the person said, what was found, and what an AI suggested. Repeating a suggestion doesn't make it a rule. | Seen working once | [work/S42/verdict.md](../archive/run/work/S42/verdict.md) |
| 167 | For each decision, note who made it and what would undo it. | Reasoning only |  |
| 168 | Keep a list of links and contradictions between the tracks, without merging them. | Reasoning only |  |
| 169 | Count checking and handing over as costs. They may be the largest. | Compared in a small test | [work/S40/answer.md](../archive/run/work/S40/answer.md), [05-shrinking-ai-context/report.md](../streams/05-shrinking-ai-context/report.md) |
| 170 | Let a task start plain, and bring in extra steps only when they're needed. Something other than the working session would have to decide when, because a session doesn't notice its own drift. | Seen working once | [work/S42/verdict.md](../archive/run/work/S42/verdict.md), [work/S41/whole.md](../archive/run/work/S41/whole.md) |
| 171 | Check for drift from outside the working session. Code decides when, and a fresh session compares the person's exact words with the work so far, without seeing the reasoning. | Compared in a small test | [work/S36/answer.md](../archive/run/work/S36/answer.md), [work/S41/whole.md](../archive/run/work/S41/whole.md) |
| 172 | Decide what an answer is worth before searching, and stop there. | Earlier research | [work/S13/answer.md](../archive/run/work/S13/answer.md) |
| 173 | After a new clue, go back over everything already suggested, not only the favourite. | Earlier research | [12-finding-what-search-misses/report.md](../streams/12-finding-what-search-misses/report.md), [work/S31/way/probe.py](../archive/run/work/S31/way/probe.py) |
| 174 | Treat a person's memory as hazy, and expect some details to be wrong. | Nothing yet |  |
| 175 | Give most of the answer to the worry behind the question. | Reasoning only | [work/S31/way/probe.py](../archive/run/work/S31/way/probe.py) |

## 176 to 199: missing until now

| No. | Idea | What we have | Where |
|---|---|---|---|
| 176 | Harnesses: what others have built around models, and what can be taken from it. **Asked for by name at the start** | A full report | [01-harnesses](../streams/01-harnesses/report.md) |
| 177 | Recursive improvement: getting better step by step, in AI, maths, computer science and any other field. **Asked for by name at the start.** Until now it shared idea 32 with compression | Three full reports | [02-self-improving-ai](../streams/02-self-improving-ai/report.md), [03-repetition-maths-cs](../streams/03-repetition-maths-cs/report.md), [04-other-fields-improve](../streams/04-other-fields-improve/report.md) |
| 178 | Compression, in AI and anywhere else. **Asked for by name at the start.** The other half of idea 32 | Two full reports | [05-shrinking-ai-context](../streams/05-shrinking-ai-context/report.md), [06-compression-elsewhere](../streams/06-compression-elsewhere/report.md) |
| 179 | Recursive language models: a model that calls itself on pieces of long material. Idea 111 holds only half of it | Some findings | claims in streams 03, 05 and 08 |
| 180 | Self-critique loops and automatic prompt improvers (Self-Refine, Reflexion, DSPy, TextGrad) | In a report | [02-self-improving-ai](../streams/02-self-improving-ai/report.md) |
| 181 | Debate or free chat between models, against fixed jobs | In reports | [07-several-models](../streams/07-several-models/report.md), [11-psychology-sociology](../streams/11-psychology-sociology/report.md) |
| 182 | Give the whole task in one turn, because spreading it over turns loses quality | Some findings | claims in streams 05 and 08 |
| 183 | Very short reasoning (Chain of Draft) | Some findings | claims |
| 184 | Guard helpers against instructions hidden in pages and files | Some findings | claims |
| 185 | A fixed answer form for helpers, so that nothing needs a second try | Some findings | claims |
| 186 | State machines: which states work can be in, what may follow, and what to do when a helper fails | Barely anything | claims in streams 01 and 05 |
| 187 | Quote whole sentences. A real quote can still carry a wrong claim | Some findings | [05-shrinking-ai-context](../streams/05-shrinking-ai-context/report.md) |
| 188 | A list of open and answered sub-questions. One counts as answered only with two sources | Nothing yet |  |
| 189 | Follow only those references that several good sources share | Nothing yet |  |
| 190 | Planners that plan everything first, or switch between fast and slow thinking (ReWOO, SwiftSage) | Nothing yet |  |
| 191 | Write the result only from checked notes, with a way back when something is missing | Nothing yet |  |
| 192 | A later document doesn't settle an earlier case: match date, version and scope | Nothing yet |  |
| 193 | Decision methods from outside AI: decision tables, operations research, conformal prediction, decision-focused learning | Barely anything | claims in stream 10 |
| 194 | Rank options by how similar they are to past cases | Nothing yet |  |
| 195 | Run a cheap model on one's own machine for free | Some findings | claims |
| 196 | Use cheaper hours and batch prices | Some findings | [10-decision-models](../streams/10-decision-models/report.md) |
| 197 | Persuasion as a risk: a model can be talked into what it should refuse | Barely anything |  |
| 198 | Rules for fair tests: made-up cases, held-out kinds of task, nobody tests their own work, a planted fact to see what survives, an audited answer key | Some findings | [13-does-it-work-when-to-stop](../streams/13-does-it-work-when-to-stop/report.md) |
| 199 | How to work with a person: one step at a time, plain words, exact prompts to copy, an order for what to save first | Followed so far, never examined |  |

Many of the first 175 also lost some detail when the list was written. The person's own documents hold the full wording.

## 200 to 242: from the main chat, 25 December

Collected, not sorted or judged. Some come close to older ideas, and that gets settled when they are sorted.

| No. | Idea | Who raised it | Source |
|---|---|---|---|
| 200 | One process that finds its own way, with a strong leader's judgment inside it: a kitchen with a chef, line cooks and recipes. | The person |  |
| 201 | An order slip: before work starts, the leader writes down the effort, the type of lookup, how many recipes, and who cooks. | The person, worked out with the AI |  |
| 202 | Effort as several dials instead of one setting. They may change midway, and differ between parts of a job. | The person, worked out with the AI |  |
| 203 | The leader decides when a question to the person is needed, and whether it is needed at all. | The person |  |
| 204 | A fixed process for the leader itself, to check whether the intent is clear and to set the effort. System prompts and standing rules already work this way. | The person |  |
| 205 | The leader picks the type of lookup and how many recipes to fetch. | The person |  |
| 206 | Different recipe books for different types of decisions. | The person |  |
| 207 | The leader works out the crew: what can run side by side, what needs something else first, what needs just one cook, and how many. | The person |  |
| 208 | Any number of chefs, with any number of dishes and recipe books. | The person |  |
| 209 | The leader tastes what the cheap helpers make, the way a chef does for line cooks. | The person |  |
| 210 | No votes. "No democracy replaces a head chef." | The person | [votes](https://arxiv.org/abs/2606.13003) |
| 211 | Ways of reasoning, such as deductive and inductive, as methods to use. | The person |  |
| 212 | Methods from military and corporate strategy, and from real kitchens. | The person |  |
| 213 | What computer science knows about running things in parallel: chips, networks, search engines, the internet. | The person |  |
| 214 | Auditing processes. Which kind is left open on purpose. | The person |  |
| 215 | Learn from the best and from the worst, both. | The person |  |
| 216 | Learn from what others built without copying it: use what is good when it applies, and avoid what is bad, with the conditions that made it so. | The person |  |
| 217 | Learn from the process while using it, so that each round improves the next. | The person |  |
| 218 | Every helper keeps honing its craft, the best ones too. Some may have to be let go. | The person |  |
| 219 | Take stock of the available AIs and their settings before choosing who does what. | The person |  |
| 220 | Several channels at once, each going deep into one field, round after round. | The person |  |
| 221 | One AI distills or refines what another one found. | The person |  |
| 222 | Deep-research tools from other makers, where they help. | The person |  |
| 223 | Set everything up before work starts: the parts, then the protocol, then the tasks, then who does them. | The person |  |
| 224 | Keep the intent free of how-to. Rules on how to work go elsewhere. | The person |  |
| 225 | A rule for rabbit holes: go one level down. If it is still open, take the simplest answer that could work, mark it as a guess and move on. | AI's proposal, the person agreed |  |
| 226 | Define one part at a time, and stop for the person's view before the next. | The person |  |
| 227 | Code makes sure that the leader made a decision, then carries it out. | The AI, in this chat |  |
| 228 | A finished job becomes a new recipe (inductive), and a recipe is applied to a new job (deductive). | The AI, in this chat |  |
| 229 | Fixed moments for looking at the list of problems: before a big step, and at the end. | The AI, in this chat |  |
| 230 | Keep only what is in use up front, and everything else in an archive, so that old pages stop steering. | The AI, in this chat |  |
| 231 | One shared picture, such as the kitchen, to talk about a complicated design in plain words. | The AI, in this chat |  |
| 232 | A recipe guides every step and can be swapped midway, instead of only being pasted in. | Research | [MetaSkill](https://arxiv.org/abs/2611.29274) |
| 233 | Prepare methods beforehand rather than have the AI make one up on the spot. | Research | [MetaSkill](https://arxiv.org/abs/2611.29274) |
| 234 | Make each helper when it is needed, from four parts: instruction, context, tools and model. | Research | [AOrchestra](https://arxiv.org/abs/2602.03786) |
| 235 | Draw a map of what depends on what, and choose the shape of the team from it. | Research | [AdaptOrch](https://arxiv.org/abs/2602.16873), [Co-Coder](https://arxiv.org/abs/2606.00953) |
| 236 | Start with one worker. Send a second only when the first is unusually slow or stuck. | Research | [large web services](https://blog.acolyer.org/2015/01/15/the-tail-at-scale/) |
| 237 | When two workers have the same job, the first to start tells the other to stop. | Research | [large web services](https://blog.acolyer.org/2015/01/15/the-tail-at-scale/) |
| 238 | Choose the leader by how well it merges the work of others, not by how strong it is alone. | Research | [TrustedRouter, a seller's own test](https://trustedrouter.com/blog/fusion-evals-open-source) |
| 239 | Several tries at the same job, merged into one answer by a good writer. | Research | [Fusion](https://openrouter.ai/blog/announcements/fusion-beats-frontier/), a seller's own test |
| 240 | Several tries at the same job, with a separate checker that picks the best. | Research | [LLM-as-a-Verifier](https://github.com/llm-as-a-verifier/llm-as-a-verifier), the makers' own test |
| 241 | Someone other than the leader checks the leader's own result. | Research | [errors by leaders](https://arxiv.org/abs/2608.24306) |
| 242 | Knowing how to lead a team is a skill of its own, and gets better with use. | Research | [Skill-MAS](https://arxiv.org/abs/2606.18837) |
