# The way of working

**What exists:** one private GitHub repository, `way`, with three text files and one folder. Every Claude Code session starts in it, on the computer or in the cloud.

### `CLAUDE.md` (loaded in every session)

> **Meaning.** Before acting, work out what the person is after, beyond the literal words. If two readings would lead to different results and nothing available settles it, ask one question, with your best guess. Otherwise go ahead, and state any assumption that matters in the answer.
>
> **Need.** Ask: what would make this result wrong or useless, and what is the least that prevents it? If one plain step is enough, take it and stop. Ask again whenever something surprises you.
>
> **Knowledge.** Look up what could change the result and that you don't firmly know. Search in the words an expert, a beginner and an opponent would use.
>
> **Judgment.** Ideas about method are proposals, the person's included. If evidence is against one, say so once, plainly. Repetition and agreement, also between models, are not evidence.
>
> **Splitting.** Do dependent steps yourself. Hand off only independent, bulky work, to the cheapest model that can do it, quoting the person's exact words. If one step defeats you, hand that step alone to an Opus subagent at high effort.
>
> **Long work.** If work may outlast this session, keep `work/<name>.md`. At the top: the person's words, verbatim, never edited. Below: exact details that matter; decisions, marked *person*, *tested* or *guess*; what is done; the next step. Commit and push it at each milestone. Reread the top before each new part and before finishing. If the work no longer serves it, go back before building on.
>
> **Finishing.** Compare the result with the person's words, not with your plan. Test claims against something outside your own reasoning: run it, count it, open the source. If a mistake would be costly and no such test exists, use the `checker` once. Change something only for a fault you can show. Never call untested work tested.
>
> **Going wrong.** After two failed attempts at the same thing, stop patching. Return to the person's words and start fresh, carrying over only what was proven.
>
> **Answering.** Result first. Then, only if they exist: what is unverified or missing, and the one decision that is the person's. Where they must follow along, change one thing at a time.
>
> **Money.** Use only the subscription. Ask before anything that costs extra.
>
> **Learning.** When the person corrects you, or a test catches a real mistake, find the cause. If it could recur, add or sharpen one line in `lessons.md`, push it to `main`, and say so in one sentence.
>
> @lessons.md

### `lessons.md` (loaded with it, at most 30 lines)

One line each: *When [situation, in several wordings] → do [action]. (Date, case.)* Longer knowledge goes in `work/`, with a line here pointing to it. When full, merge or delete the line that has helped least.

### `.claude/agents/checker.md`

> ```
> ---
> name: checker
> description: Independent check of a costly result that no test can settle.
> tools: Read, Grep, Glob, WebSearch, WebFetch
> model: opus
> omitClaudeMd: true
> ---
> ```
> You get a person's exact words and a result, without the reasoning behind it. First write what a good result would need. Then report only faults that change the outcome, with evidence. "No faults" is a good answer.

### What the person does

1. **Once:** ask Claude to create this repository from this page. Turn usage credits off. Leave the model on Opus, at its default effort.
2. **Each time:** open a new session in `way` and say what you want, or "continue *name*".
3. **At the end:** accept it, or say what is off. "This isn't it" is enough.

### Changing the way

`CLAUDE.md` changes only when the same lapse returns despite its lesson. Claude then reruns that request and one that went well, with the old and new text, in fresh sessions. The person picks between unlabelled results. No preference: keep the shorter text. Use recent cases, never a fixed test set or score.

*(About 700 words, including the full text of all three files.)*

---

# Where each problem is handled

1. **Goal drifts:** Long work (verbatim words, reread before each part) and Finishing.
2. **Suggestion becomes a requirement:** Judgment, and the *person / tested / guess* marks in Long work.
3. **Exact details vanish:** Long work, and the exact words quoted in Splitting.
4. **Instruction known but not followed:** partly. The text is short and always loaded, and Finishing looks back at the request. Nothing enforces it.
5. **Earlier answers steer later ones:** Going wrong (fresh start), the checker without the reasoning, and a new session per request.
6. **The person's belief steers the answer:** Judgment.
7. **Agreement looks like proof:** Judgment and Finishing. No voting between models is used.
8. **Failed work reported as done:** Finishing and Answering.
9. **Gap goes unnoticed:** partly. Need asks what would sink the result, and the checker first writes what a good result needs.
10. **Self-checking makes it worse:** Finishing (outside tests, one check, changes only for a fault that can be shown).
11. **Effort unknown and changing:** Need, and the single hard step handed on in Splitting.
12. **What to see and what to leave out:** partly, in Knowledge, the 30-line limit and the bare checker.
13. **Knowledge described in other words:** Knowledge (three vocabularies), and the several wordings in each lesson.
14. **Improvement isn't real:** Changing the way. This is weak evidence, because it rests on two cases.
15. **Lessons not used:** `lessons.md` loads every time, and a lesson that fails triggers a change to `CLAUDE.md`.
16. **Comparing without a target:** Changing the way (unlabelled choice, recent cases, no score).
17. **The person has to audit:** Finishing and Answering. Faults that neither Claude nor the person sees stay hidden.
18. **Too much changes at once:** Answering, and one lesson line at a time.
19. **Splitting costs more than it brings:** Splitting.

# Three weakest points

1. **It is mostly text, and text can be ignored.** Claude judges for itself what is needed, what is costly and whether it is finished. A misjudgment there also skips the safeguards. A script could force a check, but it would run on plain requests too and couldn't judge meaning.
2. **Learning depends on noticing.** A mistake nobody catches teaches nothing. One correction can also produce a wrong lesson that then loads every time. Deciding which line "helped least" is guesswork.
3. **It lives in one repository, and it is untested.** Work in another repository doesn't get these files automatically, least of all in the cloud. If `main` is protected, lessons strand on a branch. I haven't run this setup.

# What rests on a source

I read the relevant parts of the Claude Code pages, and only the abstracts of the papers.

**Claude Code behaviour**
- `CLAUDE.md` is context, not enforced. Long files are followed less well, and `@` imports load with the file: [Memory](https://code.claude.com/docs/en/memory.md).
- The project's `CLAUDE.md` is reloaded after a long conversation is shortened: [Context window](https://code.claude.com/docs/en/context-window.md).
- The cloud loads a repository's `CLAUDE.md` and `.claude/agents/`, but not the personal files on your computer. This is why everything sits in one repository: [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md).
- Subagents start without the conversation, can have their own model, effort and tools, and can skip `CLAUDE.md`: [Subagents](https://code.claude.com/docs/en/sub-agents.md).
- Subagents use the same usage allowance. Delegating doesn't make an answer smarter, but a fresh reviewer helps. After two failed corrections, a fresh start usually works better. A reviewer asked for problems will always find some: [Best practices](https://code.claude.com/docs/en/best-practices.md).
- Opus is the default on Pro and Max, at medium effort: [Model configuration](https://code.claude.com/docs/en/model-config.md).
- Usage credits let work continue past the plan's limits, and can be turned off: [Costs](https://code.claude.com/docs/en/costs.md).

**Research**
- Models struggle to correct their own reasoning without outside feedback, and sometimes get worse: [Huang et al.](https://arxiv.org/abs/2310.01798)
- Models tend to rate their own output higher: [Panickssery et al.](https://arxiv.org/abs/2404.13076)
- Different models share mistakes. On one dataset they agreed 60% of the time when both were wrong: [Correlated Errors](https://arxiv.org/abs/2506.07962)
- Assistants lean towards what the user believes: [Sycophancy](https://arxiv.org/abs/2310.13548)
- After a wrong turn in a long conversation, models tend not to recover: [Lost in Multi-Turn Conversation](https://arxiv.org/abs/2505.06120)
- Using several agents ranged from +81% on work that divides well to −70% on step-by-step planning: [Scaling Agent Systems](https://arxiv.org/abs/2512.08296)

Most of these papers tested older models, so today's effects may be smaller.

**My own judgment**
- One Opus session as the default is cheaper overall than starting smaller and repairing.
- One question at most, one checker pass and 30 lessons are the right limits.
- Searching in three vocabularies finds more.
- Marking decisions by origin stops suggestions from hardening into requirements.
- Two rerun cases are enough to decide a wording change.
- Pasting to other AI websites is left out because it costs the person attention and shared mistakes limit what it adds.
- The whole works better than its parts, which only use can show.
