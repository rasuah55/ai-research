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
3. Save as you go, after every ten statements, in one Claude doc titled exactly "AI research {nn} check{v}". Write one line per statement in this form, inside a code block, with straight quote marks:
{{"id": "1.1", "verdict": "right", "found": "the exact words or table row that decide it"}}
{{"id": "1.2", "verdict": "wrong", "found": "the exact words", "why": "the 77.0 belongs to the other system", "fix": "the statement as it should read"}}
4. Do the work yourself in this channel. Do not start Claude Code or Cowork sessions. Do not use my email, files, connected apps or anything you remember about me, and put nothing about me in the doc. Do not sign up, log in, pay or post anywhere.
5. If a source will not open, do not judge that statement. List its number at the end. Do not stop to ask me.

When you finish, tell me only "AI research {nn} check{v} is done" and how many you judged.

STATEMENTS
{items}
"""

JOBS = [
 dict(nn="14", kind="check", title="Check the report on choosing the proof before the work"),
 dict(nn="09", kind="check", title="Check the report on choosing and loading skills"),
 dict(nn="10", kind="check", title="Check the report on decision models"),
 dict(nn="12", kind="check", title="Check the report on finding what normal search misses"),
 dict(nn="11", kind="check", title="Check the report on psychology and sociology"),
 dict(nn="06", kind="check", title="Check the report on compression outside AI")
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
        return CHECK.format(v=j.get("v", ""), nn=j["nn"], count=len(items), items="\n".join(items))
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
