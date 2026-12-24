"""jobs.py - builds the look-up jobs that are pasted into Claude Duet channels.

  python3 duet/jobs.py            writes duet/NN.md (one complete message per job)
  python3 duet/jobs.py --json F   also writes all of them to F, for the page with copy buttons

Only simple work goes out: finding sources and checking statements. Verdicts, designs and reports stay with the coordinator.
What comes back is checked by script: tools/claim.py looks for every quote in its source, tools/sample.py scores the checks.
"""
import json, os, re, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

CODES = {
 "C1": "Background: what can be shortened safely, and what cannot.",
 "R1": "Background: what makes repeated improvement work, stall or go wrong.",
 "M1": "At equal cost, several models or several samples beat one better model.",
 "M2": "A cheap model drafts and a strong one rewrites only the weak parts: cheaper, with no loss.",
 "M3": "Sending each task to the right model (chosen up front, or cheap first and then a step up) is cheaper, with no loss.",
 "M4": "Step up to a stronger model when an outside check fails, not when the model itself says it is unsure.",
 "M5": "One critical review of a finished draft makes it better.",
 "M6": "Choose a second model by how different its mistakes are.",
 "M7": "Cheap models need fixed roles; strong models do better with freer ones.",
 "F3": "Reports should give the claim, the exact quote and its place, not a summary.",
 "F6": "Running notes kept as small structured changes work better than notes that are rewritten.",
 "F10": "A process should change only offline, behind a test on unseen cases.",
 "P1": "A small index that is always loaded, with the full skill loaded only when needed, works well.",
 "P2": "A small library of written procedures, chosen by the kind of task, makes results better.",
 "P3": "What the chooser sees (title and description, a structured card, or the full text) changes how well it picks.",
 "P4": "Several cheap scorers that agree pick better than one scorer or plain rules.",
 "P5": "Run first the check that rules out the most for its cost.",
 "P6": "Promote a procedure only after it has caught a real error without breaking another case.",
 "P7": "Many rules can be held in a small, dense index and pulled in at the right moment.",
 "P8": "A library of procedures can improve itself over time.",
 "D1": "The named decision models exist, and their scores can be trusted.",
 "D2": "Scoring each skill for relevance is a good way to pick one.",
 "D3": "A cheap scorer with a written checklist can grade work nearly as well as a strong model or a person.",
 "D4": "A cheap scorer can filter what is worth reading.",
 "D5": "A cheap scorer can tag many items against a fixed list.",
 "D6": "Keeping only what several decision models agree on is better than using one.",
 "D7": "Decision models beat older cheap tools (re-rankers, embeddings, small classifiers, keyword rules, a one-word answer from a normal model).",
 "Y1": "Personas, tipping, threats and emotional wording improve results.",
 "Y2": "A fixed prompt ending (WHISPER) shortens reasoning without hurting the answers.",
 "Y3": "Telling the AI what the person wants helps, without bending which evidence it keeps.",
 "Y4": "A model that sees unanimous but wrong peers goes along with them.",
 "Y5": "A reviewer judges better when it does not see an earlier verdict first.",
 "N1": "Forums show fast-moving things earlier than studies and news, and accurately enough to use.",
 "N2": "Searching only in English misses important evidence, and the results themselves can show which other language to search in.",
 "N3": "Citation chasing and other paths find primary sources that keyword search misses.",
 "E1": "Two ways of working can be compared honestly with 7 to 30 cases.",
 "E2": "There are workable rules for stopping a search once there is enough to decide.",
 "E3": "A failure can be traced to the earliest step that broke.",
}

FIND = """Research job: {title}. Look things up and write down what you find. Give no advice and no conclusions; those are decided elsewhere.

RULES
1. Work through the questions in order. After each one, add what you found to one Claude doc titled exactly "AI research {nn} findings", so nothing is lost if you stop. Keep everything in that one doc.
2. Open every source yourself and read the passage that holds the result. A search summary, a news item or an abstract listing is not enough. arXiv papers open at arxiv.org/html/NUMBER or arxiv.org/pdf/NUMBER.
3. For each question, open the listed sources first, then search for newer work (up to December 2026), then search once for results that point the other way. Aim for 5 to 8 findings a question, strongest evidence first. Move on when two more sources add nothing new.
4. Do the work yourself in this channel. Do not start Claude Code or Cowork sessions. Do not use my email, files, connected apps or anything you remember about me, and put nothing about me in the doc. Do not sign up, log in, pay or post anywhere.
5. Do not stop to ask me. If something is unclear, take the plain reading and say so in the notes at the end.

HOW TO WRITE A FINDING
One experiment or one fact each, in exactly this form. Put the findings of one question in one code block, with a line of three dashes between them:

claim: What was found, in one plain sentence. Name the models, the task and what was compared with what. Keep every "only", "up to", "may" and "but" that the source has.
number: the key figures as printed in the source
source: the arXiv number (like 2612.05657) or the full address of the page you read
title: title of the paper or page
year: year
where: section, table or page
quote: 8 to 40 words copied exactly from the source, holding the result. To skip words, put ... between the parts.
setting: which models or people, which tasks, how many cases
limits: what weakens it (small sample, authors testing their own product, old models), or none seen
bears_on: the code or codes shown after the question
effect: one word, judged against the statement for that code: supports, against, changes (true only under a condition) or neutral (background)
---

If a page that matters will not open, leave out the quote, add the line "status: reported", and say in limits where you saw it.

End the doc with a heading "Notes": searches that found nothing, pages that would not open, and sources that contradict each other. When you finish, tell me only "AI research {nn} is done" and how many findings there are.

WHAT THE CODES MEAN
{codes}

OPEN THESE FIRST
{start}

QUESTIONS
{questions}
"""

CHECK = """Research job: check {count} statements against their sources. They come from a draft report. You did not write them, and some contain a deliberate mistake.

For each statement, open the source, find the place, and judge one thing: does the statement say what the source says? Decisions will rest on these, so a mistake you wave through costs more than a minute of looking.

RULES
1. Look at the place itself: the table's column heads and caption, or the paragraph and the setup it refers to. Be sure what was compared with what, on which model and which tasks. arXiv papers open at arxiv.org/html/NUMBER or arxiv.org/pdf/NUMBER.
2. Give one of four verdicts:
   right: it says what the source says. Rounding and other words are fine.
   overstated: the core is there, but it is stronger or broader than the source, or leaves out a condition that would change what a reader does with it.
   wrong: a number, direction, model, comparison or setting is not what the source says.
   not there: you looked properly and the source does not say this.
   If a statement says several things, it is right only if each one is. Skip parts that are plainly the writer's own advice.
3. Save as you go, after every ten statements, in one Claude doc titled exactly "AI research {nn} check". Write one line per statement in this form, inside a code block, with straight quote marks:
{{"id": "1.1", "verdict": "right", "found": "the exact words or table row that decide it"}}
{{"id": "1.2", "verdict": "wrong", "found": "the exact words", "why": "the 77.0 belongs to the other system", "fix": "the statement as it should read"}}
4. Do the work yourself in this channel. Do not start Claude Code or Cowork sessions. Do not use my email, files, connected apps or anything you remember about me, and put nothing about me in the doc. Do not sign up, log in, pay or post anywhere.
5. If a source will not open, do not judge that statement. List its number at the end. Do not stop to ask me.

When you finish, tell me only "AI research {nn} check is done" and how many you judged.

STATEMENTS
{items}
"""

JOBS = [
 dict(nn="02", kind="check", title="Check the report on AI that improves itself"),
 dict(nn="07", kind="find", title="Several models on one job", codes="M1 M2 M3 M4 M5 M6 M7",
  start="2609.26532, 2609.07786, 2606.27288, 2602.09902, 2602.19509 (version 4 of December 2026 only: its authors withdrew earlier results), 2606.22840, 2512.08296, 2503.13657, 2603.28990, 2608.25152, 2305.14325, 2502.08788, 2404.18796, 2407.21787, 2408.03314.",
  q=["(M1) Which studies give one better model and a group (several models, or several samples of one) the same money or tokens? Record the budget and the score of both sides. Cover three kinds of task: with an automatic check (code, maths), with one right answer and no check, and open writing or research.",
     "(M1) Debate, mixture of agents and juries: what is left of the gain against a simple majority vote, or against one model that gets the same number of tokens?",
     "(M3) Routers, and cheap-first chains that step up: money saved and quality lost, against always using the strong model and against a fixed rule. What triggers the step up, and how many wrong answers does the trigger let through?",
     "(M4) How well does a model's own confidence predict its mistakes, against an outside check such as tests, a second model or token probabilities? Models from 2025 and 2026.",
     "(M2) Cheap draft, strong edit: cost and quality against the strong model alone. Does a poor draft pull the strong model down?",
     "(M5) One review pass: real errors found, false alarms, right answers made wrong, and cost. The same model against a different one; with and without the author's reasoning in view.",
     "(M6) How often do different models fail on the same questions, inside one family and between families? What did adding a second family gain?",
     "(M7) Fixed roles against free roles, by strength of model. At what number of agents do results stop rising, or fall?",
     "(M1, M5) People, measured results only: double reading in radiology, second opinions in pathology, code review, independently written programs that fail together (Knight and Leveson), averaging forecasts."]),
 dict(nn="08", kind="check", title="Check the report on a strong brain with cheap workers"),
 dict(nn="14", kind="find", title="Choosing the proof before the work", codes="P2 P6 P8 E3",
  start="2503.13657, 2505.00212, 2402.03620, 2602.12670, 2608.11888, 2602.11988; Graber and others on diagnostic error; Bossavit, The Leprechauns of Software Engineering; Coulthart, and the RAND reviews, on structured analytic techniques; Walton, Reed and Macagno on argument schemes.",
  q=["(E3) Where do failures of AI agents begin? Find studies that sort failures into kinds and count them. Record every kind with its share, and which kind each study calls the first or root cause: misreading the task, choosing what would count as proof, planning, doing, checking or reporting.",
     "(P2) Look for the opposite: studies where most failures come from doing or checking, and not from understanding the task.",
     "(P2) The same question for people: shares of diagnostic error by cause; experts and beginners compared on time spent framing the problem; solving the wrong problem (errors of the third kind). Is the claim that a requirements mistake costs 100 times more to fix later backed by data?",
     "(P2) In AI, does writing the test of success first help? Checklists or rubrics written before the work, tests first, a written spec, plan and then act. Results with and without, by model.",
     "(P2, P6) In other fields, does it help? Pre-registration and registered reports, test-driven development trials, surgical checklists and their repeats, structured analytic techniques, structured clinical questions. Sizes of effect, and cases where it only added paperwork.",
     "(P2, P8) Libraries of methods chosen for each task (Self-Discover and later ones, reasoning modules, skill libraries) against letting the model work it out alone, by strength of model. What did it cost to keep old expert systems up to date, with numbers?",
     "(P2) Ready-made schemes that say which kind of question needs which kind of evidence. Copy the mapping itself, word for word: the Oxford levels of evidence by question type, engineering verification methods (test, analysis, inspection, demonstration), critical questions for argument schemes, standards of proof in law.",
     "(P2) Do such aids matter less as models get stronger? Find the same aid tested on a weaker and a stronger model."]),
 dict(nn="13", kind="find", title="Knowing whether it works, and when to stop", codes="E1 E2 E3 P6 F10",
  start="2306.05685, 2411.15594, 2404.13076, 2505.00212, 2503.13657, 2609.24972, 2612.05657, 2411.00640; Dwork and others on the reusable holdout; Blum and Hardt on the Ladder; Recht and others on new ImageNet test sets; Zeller on delta debugging.",
  q=["(E1) How much do results change when the same model gets the same task again? Agent and coding tests from 2025 and 2026. How much of the gap between two entries on a leaderboard is noise?",
     "(E1) Published advice for testing language models with few cases: paired comparisons, graded scores in place of pass or fail, several runs per case, tests that allow looking early. Record the sample sizes and the size of difference they can detect.",
     "(F10, P6) Using the same test cases again and again while tuning, and picking the best of many: how much of the gain disappears on new cases? Measured shrinkage in machine learning, AI agents, medicine and business experiments.",
     "(E1) AI as judge, 2025 and 2026: agreement with human experts, and the size of each known bias (own output, length, order, confident tone). Checklists against one overall score; comparing two against scoring one.",
     "(E1) Correcting an AI judge with a small number of human labels: methods, how many labels, and what was gained.",
     "(E3) Finding the step where an agent went wrong: how often automatic methods name the right step and the right agent, best results to date, and what helps (replaying with one step changed, tests in between).",
     "(E2) When do research and search agents stop, too early or too late? Measured results of stopping rules. In medicine, how much do trials that stop early overstate the effect?",
     "(E1) Tools one person could use: promptfoo, Inspect, Braintrust, DeepEval, the skill-creator tests, claude plugin eval. From their own pages: price, licence, date of the last release, and whether they compare two versions case by case."]),
 dict(nn="09", kind="find", title="Skills: choosing, loading, indexing, ordering", codes="P1 P3 P4 P5 P7 D2",
  start="2602.12670, 2603.22455, 2610.08875, 2604.04323, 2606.18051, 2608.06196, 2608.14943, 2609.35692, 2608.04828, 2608.11888, 2605.09163, 2602.11988, 2604.27488; the skills pages at code.claude.com/docs; agentskills.io.",
  q=["(P1) Do written skills help an AI? Success with and without them, by strength of model, by who wrote them (people or models) and by kind of task. When did they hurt?",
     "(P3) What the chooser sees: title and description, a structured card, or the full text. Every measured comparison.",
     "(P1, P7) How often is the right skill or tool picked as the library grows (10, 50, 100, 500 and more), for strong and weak models? What drives the drop: overlap, length, or place in the list?",
     "(P4, D2) Ways of choosing compared on the same test: the model reads the list, keyword search, embedding search, a cheap filter and then a careful pick, a scorer for each skill, plain rules.",
     "(P1) The wrong skill loaded, several loaded, or none needed: what does each cost, and how often does the chooser rightly say none?",
     "(P4) Combining several rankings or scores: reciprocal rank fusion, Borda count, averaging normalised scores (z-score, min-max). Which won, on what data, and when was it unstable?",
     "(P5) The exact rule for ordering checks by cost and by the chance that they rule something out: Hellerstein and Stonebraker on expensive predicates, the same rule in test sequencing and fault finding, and later work on checks that depend on each other. Quote each rule with its assumptions.",
     "(P7) Older work on choosing a method: algorithm selection (Rice, SATzilla and later), case-based reasoning, and the utility problem (learned rules that slow a system down). Measured gains and losses only.",
     "(P1) What tools already do, from their own current pages: how Claude Code loads skills, how much of each description it keeps, what happens with very many skills, and its tool search; the agent skills specification. Quote the limits and give the date you read them."]),
 dict(nn="10", kind="find", title="Decision models and cheap scoring", codes="D1 D3 D4 D5 D6 D7 P4",
  start="2610.14912, 2611.22949, 2611.38951, 2610.03935, 2610.33775, 2611.32368, 2611.20191; the makers' own documentation and price pages; model cards on Hugging Face; openrouter.ai/api/v1/models for live prices. Decision models are models that return a score or a yes/no probability and write no text.",
  q=["(D1) For each name below, from the maker's own page: does it exist, what is its exact name, who makes it, is it open or closed, what does it cost, how long an input and how many requests does it take, what does it return, are inputs kept or used for training, is there a free tier and what is the catch? Names: OpenAI Decisions API; Gemini Decision 1 and 2; Jev 1.16; Liquid d1.2; Perplexity Decider V1.3; Nemotron 3.5 Decision 8B; Microsoft Decision-1; H2O Lightning 4B; and any other you come across. If you find a name only in news or a search summary, use \"status: reported\". If you cannot find one at all, say so in the notes.",
     "(D1) Tests by someone other than the maker: accuracy, and calibration (when it says 0.9, is it right 90% of the time?).",
     "(D1, D7) The same against a normal cheap model that is asked for one word, with its token probabilities read out.",
     "(D7) Against older cheap tools at similar cost: re-rankers, embedding similarity, small trained classifiers, keyword rules.",
     "(D3) Grading by checklist: agreement with people against one overall score, which kinds of question work, how many, and how it gets gamed.",
     "(D6, P4) Combining several scorers: majority vote, Dawid and Skene, weak supervision. Measured gains over the best single one. Also answering only when sure (selective or conformal prediction): quote the guarantee and what it assumes.",
     "(D4) Language models screening abstracts for systematic reviews, or filtering news: share of relevant items kept, share of reading saved, cost.",
     "(D5) Language models tagging items against a fixed list of labels: accuracy against people, how it changes with the number of labels, and cost per 1,000 items."]),
 dict(nn="12", kind="find", title="Finding what normal search misses", codes="N1 N2 N3 E2",
  start="2606.08577, 2508.07999, 2610.21184; the TARCiS statement on citation searching; the Cochrane Handbook chapter on searching; Haddaway and others on citation chasing and on grey literature; Wineburg and McGrew on lateral reading.",
  q=["(N1) Forums against studies and news: how much earlier did forum posts show a drug side effect, product fault, outage or outbreak, and how often were they wrong? Measured comparisons only.",
     "(N1) How an AI session can read each of these places today: Reddit, Hacker News, Stack Exchange, GitHub issues, X, Discord, Mastodon, Lemmy, app store reviews, YouTube comments. From the official pages: is there an API, is it free, what are the limits, what do the terms forbid, is there an archive?",
     "(N1) Planted, paid or AI-written posts: how common are they, and how well can they be told apart?",
     "(N2) How much evidence is missed, and how far do results change, when a review searches in English only? Also: do AI search tools prefer English pages?",
     "(N2) Methods that find relevant pages in other languages without choosing the language beforehand (multilingual embeddings, translated queries, following names and citations). Measured results. Give the languages a study covered under setting.",
     "(N3) What share of relevant sources is found only through each path: references of a paper, papers that cite it, asking experts, registers, theses, government and court documents, hand searching?",
     "(N3) How AI search agents miss things, from tests of 2025 and 2026 with counts: did not look, did not open, did not notice, did not report.",
     "(E2) Knowing how much is still unfound: capture-recapture on two independent searches, stopping rules in screening with active learning, recall estimates in legal discovery. How far off were they?",
     "(N3) Checking a source: trials of lateral reading, how often citations misstate what they cite, and claims traced back to one weak first source."]),
 dict(nn="06", kind="find", title="Compression outside AI", codes="C1 F3 F6 P7 R1",
  start="2309.10668; Cover and Thomas on rate distortion; Berger, Zhang and Viswanathan on the CEO problem; the I-PASS trial (New England Journal of Medicine, 2014); Peters and Chin-Yee on overgeneral AI summaries; Greenberg 2009 on citation distortion; Bartlett on serial reproduction.",
  q=["(C1, F3) Theorems, each quoted with its assumptions: rate distortion; indirect (remote) rate distortion; the CEO problem (many noisy agents report to one decider over a limited channel); coding with side information at the reader (Slepian and Wolf, Wyner and Ziv); successive refinement; the data processing inequality; the information bottleneck and its main criticism.",
     "(P7) Small searchable stores: the size and error formula of a Bloom filter, what an FM-index can do without unpacking, minimum description length, and what limits each.",
     "(F6) Storage systems that keep a full log and tidy it later: log-structured merge trees, the trade-off between reading, updating and memory (RUM), write-ahead log with snapshots, event sourcing. When do they compact, and what does it cost?",
     "(C1) People: how many chunks working memory holds, gist against exact wording (fuzzy-trace theory), the near-constant information rate of languages. Main numbers and criticism.",
     "(F3, C1) Handover formats and summaries at work, measured: I-PASS and SBAR and harm, structured abstracts, summary first (bottom line up front), copied text in medical records.",
     "(C1, F3) What summaries lose: spin in abstracts, dropped caveats in science news, overgeneral AI summaries. Shares and sample sizes.",
     "(F6, R1) Summarising again and again: serial reproduction, iterated learning, chains of language models that rewrite each other. How much is left after each round, and what does it drift towards?",
     "(P7) Organising so that little must be read: back-of-book indexes, facets, controlled vocabularies, tables of contents. Measured effects on finding things."]),
 dict(nn="11", kind="find", title="Psychology and sociology", codes="Y1 Y2 Y3 Y4 Y5 M1",
  start="2310.13548, 2608.25152, 2603.28990, 2609.26532, 2509.06861; the prompting reports of Wharton's Generative AI Labs; Meincke and others on persuading AI (said to be in PNAS, 2026: record the true journal, year and numbers); Bond and Smith 1996 on conformity; Nemeth on devil's advocacy; Dror on forensic experts; MacCoun and Perlmutter on blind analysis.",
  q=["(Y1) Personas, tips, threats, politeness, praise and emotional wording: effect on accuracy and quality for models of 2025 and 2026, task by task.",
     "(Y2) The prompt ending called WHISPER, said to shorten reasoning: find the paper. What does it show, on which models, and was any closed model tested?",
     "(Y3) Telling an AI what the person wants or believes: does it raise relevance, and does it change which evidence is kept or the answer given? Sizes of effect for models of 2025 and 2026, including leading questions in AI search.",
     "(Y3) The human side: allegiance effects, expectancy effects, and what blind analysis changed. Meta-analyses first.",
     "(Y4) Models shown wrong answers from other models or people: how often do they switch, by number of peers, unanimity, stated confidence and claimed expertise? What lowers it? The human figures from Bond and Smith.",
     "(Y5) A reviewer that sees an earlier verdict against one that does not: AI judges and people (forensics, radiology, peer review). Sizes of effect.",
     "(M1) Group methods and their measured record: devil's advocate against real dissent, Delphi, nominal groups, premortems, red teams, analysis of competing hypotheses, prediction markets.",
     "(M1) Findings on teams with solid evidence: knowing who knows what (transactive memory), accountability, incentives that backfire, social loafing. Meta-analyses only. Also list popular effects that failed to replicate."]),
]


def packets(nn):
    out = []
    for p in sorted(glob.glob(f"{ROOT}/checks/{nn}-report/packet-*.md"), key=lambda x: int(re.search(r"(\d+)\.md$", x).group(1))):
        k = re.search(r"(\d+)\.md$", p).group(1)
        for part in re.split(r"(?m)^## ", open(p, encoding="utf8").read())[1:]:
            n, body = part.split("\n", 1); f = re.search(r"\*\*Finding:\*\*\s*(.*)", body).group(1).strip(); s = re.search(r"\*\*Sources?:\*\*\s*(.*)", body).group(1).strip()
            f = f.replace("*", "").replace("| `", "| ").replace("` |", " |")
            out.append(f"{k}.{n.strip()} {f}\n    Source: {s}")
    return out


def message(j):
    if j["kind"] == "check":
        items = packets(j["nn"]); j["count"] = len(items); j["blurb"] = f"{len(items)} statements, each against its source"
        return CHECK.format(nn=j["nn"], count=len(items), items="\n".join(items))
    j["count"] = len(j["q"]); j["blurb"] = f"{len(j['q'])} questions to look up"
    return FIND.format(nn=j["nn"], title=j["title"], start=j["start"], codes="\n".join(f"{c}: {CODES[c]}" for c in j["codes"].split()),
                       questions="\n".join(f"{i}. {q}" for i, q in enumerate(j["q"], 1)))


def for_research_tool(t, nn, kind):
    """The same job for a tool that answers with one report and has no documents or channels."""
    if kind == "check":
        t = re.sub(r"3\. Save as you go.*?straight quote marks:", "3. Put all verdicts in your answer. Write one line per statement in this form, inside a code block, with straight quote marks:", t, flags=re.S)
    else:
        t = re.sub(r"1\. Work through the questions in order\..*?\n", "1. Work through the questions in order, and put every finding in your answer in the form below. Do not write a narrative report.\n", t)
        t = t.replace("End the doc with", "End your answer with")
    t = re.sub(r"4\. Do the work yourself in this channel\..*?\n", "4. Use public web pages only. Do not sign up, log in, pay or post anywhere.\n", t)
    return re.sub(r"(End your answer with.*?)? ?When you finish, tell me only .*?\n", lambda m: (m.group(1) or "") + "\n", t)


if __name__ == "__main__":
    out = []
    for j in JOBS:
        t = message(j); open(f"{HERE}/{j['nn']}.md", "w", encoding="utf8").write(t)
        used = set(re.findall(r"\b[A-Z]\d{1,2}\b", " ".join(re.match(r"\(([^)]*)\)", q).group(1) for q in j.get("q", [])))); known = set(j.get("codes", "").split())
        if used - known: print("codes without a meaning in", j["nn"], used - known)
        if known - used: print("codes never used in", j["nn"], known - used)
        out.append(dict(nn=j["nn"], title=j["title"], blurb=j["blurb"], text=t, other=for_research_tool(t, j["nn"], j["kind"]))); print(j["nn"], len(t.split()), "words", j["blurb"])
    if "--json" in sys.argv: json.dump(out, open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False)
