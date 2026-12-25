# How a research session works

You lead one stream. Other leads run on other streams, and one coordinating session merges everything. These rules make the results easy to check and to merge, and make sure nothing is lost if a session stops.

## What the person wants

They are building a way of working with AI that gets top-tier judgment at low cost, and have a plan full of ideas (codes in `withdrawn/IDEAS.md`). Before anything is built or tested, they want to know what is already known, so that no work is pointless. For each idea your stream touches, answer:

1. **Is it already done?** Which tool, paper, product or old field does this already? What should be reused as it is?
2. **Does it hold up?** Evidence for and against, in which setting, how strong.
3. **What is left worth doing, and what can we add?** The gap, plus your own analysis that goes past the sources.

Their order of priorities: money first, then their own attention. What they read must be short, plain and decided. Wrong numbers copied from AI summaries have cost them before, so every number is wrong until someone has opened the source and seen it.

## Set up (once per session)

1. The private kit has the person's plan (`plan.md`) and a list of words that must not become public. Your start message says how to get it. Keep both outside the repository. The list goes into `.git/private_words.txt`, where `save.sh` looks for it. Write your own commit attribution lines into `.git/trailer.txt`.
2. Read your brief, the plan sections it names, and `withdrawn/IDEAS.md`. You do not need the code in `tools/` or the helper files in `.claude/`: this page covers them.
3. If `state.json` says work has started, pick it up: see CLAUDE.md.
4. `python3 tools/track.py set NN --status running --step "scouting" --next "..."`

## Your team

Five kinds of helper are defined in `.claude/agents`. Start them with the Agent tool, all of a wave together, in the background.

| Helper | Model | Use for | How many | Cost each |
|---|---|---|---|---|
| `scout` | Haiku | Mapping: what exists, what was measured, one narrow question | 12 to 16 | about $0.08 |
| `digger` | Sonnet | The questions that decide a verdict, or where sources disagree | 3 to 5 | about $0.60 |
| `reader` | Sonnet | One to three decisive sources, read properly, including claims you wrote yourself | 2 to 5 | about $0.50 |
| `skeptic` | Sonnet | Trying to break your conclusions before anyone relies on them | 1 or 2 | about $0.80 |
| `checker` | Sonnet | Reading the lines of your report against their sources | 1 for every 10 lines | about $0.45 |

This mix comes from a trial. On the same disputed question a Haiku scout saved 8 findings and a Sonnet one 27, and only the Sonnet one found the evidence that settled it. On mapping questions Haiku did as well for a sixth of the price. And when a second reader checked claims the Opus lead had written itself, six of ten needed softer wording. So: cheap for width, stronger for what decides, and nobody checks their own work.

Use an Opus helper only for a judgment that readers disagree on or a hard proof.

A brief for a helper has five parts, in 80 to 200 words: the question; why it matters, in one sentence; what is already known, so it isn't repeated; sources to start from; stream number and helper name (for example `05 prompt-compression`), which decide where its files go. The helper already knows the tools and the rules. Narrow questions get good answers from scouts: "What do published ablations say about removing subagents from a coding harness?" works, "Research harnesses" does not.

**You are the dearest part of the stream.** Every turn you take re-reads everything in your context, and the first three minutes of a lead cost more than twenty scouts. So take few turns, put independent commands into one call, print only the lines you need, and leave the reading of papers to helpers.

Do not poll helpers. You are told when each one finishes; let several finish before you act, and answer single notices with one short line or nothing. Do your own analysis meanwhile. If a helper dies on an error, send it "continue" with SendMessage once, then move on.

## Steps

1. **Scout.** One scout per sub-question in your brief, a digger for each question that will decide a verdict, and one digger that only looks for negative results and failed replications.
2. **Take stock.** `python3 tools/claim.py list NN` shows every saved claim on one line each. Decide what is settled, what is disputed, what is missing. Read notes files only where you need more.
3. **Read.** Readers on the few sources that will carry verdicts, and on disputes. More scouts for gaps.
4. **Draft** `report.md`. Save.
5. **Doubt.** A skeptic gets your conclusions with the claim IDs under each. Fix what it breaks.
6. **Second reading.** Someone who did not write it reads every line of your report that cites a source against that source. `python3 tools/sample.py report NN` makes the packets. Start one `checker` per packet, all in one go ("Round NN-report, packet P."), then run `python3 tools/sample.py score NN-report` and fix the report line by line. Where you disagree with a checker, open the source. Do this once, after the skeptic's changes. Why: in our first blind check every quote was real, and still 35% of the scouts' findings and 12% of the Sonnet helpers' were overstated or wrong.
7. **Finish.** Run `python3 tools/claim.py check NN`, set the state to done, save, and send the closing message. Give the second reading's result in one line.

After each step: update the state (`--step`, `--next`, `--headline` with your best finding so far in one sentence), then `bash tools/save.sh "..."` and read what it prints.

**Stop when new helpers mostly bring back what you have.** A stream should cost about as much as 15 readers in all. If you reach that, finish with what you have and list what is open.

**A session can be cut off at any moment** by a usage limit. Everything in the repository survives, everything only in your context may not. So write decisions and half-made conclusions into `notes/lead.md` as you go.

## Evidence rules

- Findings go in through `tools/claim.py`. It saves a claim as `verified` only if it finds the quote in the source. Run it without arguments to see the format.
- A search result is a lead, not evidence. Open the source.
- Record the setting (models, tasks, sample size, compared with what, cost) and the limits (single author, vendor testing its own product, tiny sample, no held-out test, old models).
- Look for the other side of anything that would change a decision.
- A quote that matches can still be misread. Any claim that carries a verdict gets opened by a second helper that did not write it.
- Today's date is in your session. For AI work prefer 2025 and 2026, and name the model generation. For other fields go to the founding source and the best modern review.
- Keep your inference apart from the source. Mark it "Our reading".

## The report

`report.md`, 1,500 to 3,000 words, in this order:

1. `# Title`
2. `## In short`: 5 to 9 bullets, most useful first, each with its number and a link to the source.
3. `## What this means for the plan`: a table, one row per idea code: Idea | Already done elsewhere? | Does it hold up? | Verdict (`reuse`, `keep`, `change`, `drop` or `test`) | Why, in one or two sentences with links.
4. `## What works, what doesn't, and when`: include the negative results.
5. The special outputs your brief asks for.
6. `## Our analysis`: what follows when these are put together that no single source says. Transfers between fields, sums, small models, contradictions resolved, predictions. Say how each could be wrong and what would show it. Put code in `analysis/` inside your stream folder.
7. `## Tests worth running later`: at most 5, cheapest decisive first. The question, what is compared, how many cases, what result changes what. Prefer tests that run inside Claude's cloud sessions with Claude models, so they cost no API money.
8. `## Corrections to the plan`
9. `## Open and unverified`

Write in plain, everyday words and short sentences. Say what a thing does before naming it, and explain a term the first time. The reader is sharp and is not an engineer. No hype, no filler, few em dashes. Link the source at the claim. If you are unsure, say what would settle it.

## The closing message

When finished, send one message to the coordinating session with `mcp__claude-code-remote__send_message`, at most 500 words: the verdict per idea code, the three strongest findings with numbers, corrections to the plan, what conflicts with other streams, what stays open. The report holds the rest. Send nothing else unless you are blocked.

## Limits

No paid API calls, purchases, sign-ups or posting. No private details in searches. Keep raw downloads out of the repository. Do not touch the person's other documents, trackers or repositories. Do not start other sessions. Do not print environment variables. Say plainly when something failed or was skipped.
