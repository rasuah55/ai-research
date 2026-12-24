"""run.py PASSAGES STEP...   Test 1: 100 claims, each with its passage. STEPS: plain, yard, lists, fix, fixed, whole.

The passages aren't in this public folder, only where they start and end (items.json). PASSAGES is the private file with the full text.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from ask import Log, ask, run, verdict

CAP = 5.0   # was 4.0. The extra dollar comes from test 2, so both together still stop at $14
SYSTEM = "You check claims against passages."
ASK = "<passage>\n{p}\n</passage>\n\n<claim>\n{c}\n</claim>\n\n"
PLAIN = ASK + ("Does the passage fully support the claim, with every number, direction, comparison and condition right, and nothing stated more broadly than the passage allows? "
               "Answer with one word: yes or no.")
WHOLE = PLAIN.replace("passage", "document")   # extra, added after the first results: the same question on about 15,000 tokens around the passage
LINE = ASK + "{l}\n\nAnswer with one word: yes or no."
WRITE = """A small, cheap model will check whether a claim is fully supported by a passage from its source. Write the checklist it will use.

How it works: for each line, the small model gets the passage, the claim and that one line, and answers yes or no. It never sees the other lines. The claim is accepted only if every line gets a yes. One no rejects it.

Faulty claims have a wrong number, a wrong direction or comparison, a missing or changed condition, or they say more than the passage allows. Correct claims are often worded differently from the passage, round nothing, and must not be rejected.

Write at most 8 lines. Each line is a question that can be understood by itself, where yes means "no fault of this kind", also when the line doesn't apply to the claim. Reply with the lines only, one per line, without numbers or bullets."""
REPAIR = """A small, cheap model checks whether a claim is fully supported by a passage from its source, with the checklist below. For each line it gets the passage, the claim and that one line, and answers yes or no. It never sees the other lines. The claim is accepted only if every line gets a yes. One no rejects it.

<checklist>
{lines}
</checklist>

Here are {n} practice claims with the right verdict and the small model's answer to every line.

{cases}

Repair the checklist, so that the small model catches the faulty claims it let through and stops rejecting correct ones. The new checklist will be used on other claims from other sources, so write nothing that only fits these cases. You may change, merge, split, add or drop lines. At most 8 lines. Each line is a question that can be understood by itself, where yes means "no fault of this kind", also when the line doesn't apply to the claim. Reply with the lines only, one per line, without numbers or bullets."""

full = {x["id"]: x for x in json.load(open(sys.argv[1]))}; items = json.load(open(f"{HERE}/items.json"))
claims = [(f"{x['id']}-{side}", x["set"], full[x["id"]]["passage"], x[side]) for x in items for side in ("right", "wrong")]
WRONG = json.load(open(f"{HERE}/wrong_keys.json")); log = Log(f"{HERE}/answers.jsonl", CAP); path = f"{HERE}/checklists.json"; lists = json.load(open(path)) if os.path.exists(path) else {}
lines = lambda t: [re.sub(r"^\s*(\d+[.)]|[-*•])\s*", "", l).strip() for l in t.split("\n") if l.strip()]


def plain(arm, model, effort, runs): return [[(arm, i, k, model, effort, SYSTEM, PLAIN.format(p=p, c=c), False)] for k in range(1, runs + 1) for i, _, p, c in claims]
def by_line(name, sets): return [[(name, i, k, "haiku", "low", SYSTEM, LINE.format(p=p, c=c, l=l), False)] for i, s, p, c in claims if s in sets for k, l in enumerate(lists[name], 1)]


for step in sys.argv[2:]:
    if step == "plain": run(plain("plain-low", "haiku", "low", 3) + plain("plain-high", "haiku", "high", 3), log)
    if step == "yard": run(plain("sonnet-low", "sonnet", "low", 3) + plain("opus-low", "opus", "low", 2), log)
    if step == "whole": run([[(f"whole-{e}", i, k, "haiku", e, SYSTEM, WHOLE.format(p=full[i[:3]]["doc"], c=c), True) for e in ("low", "high") for k in (1, 2, 3)] for i, _, p, c in claims], log)
    if step in ("lists", "fix"):
        for n in (1, 2, 3):
            new, old = f"{'list' if step == 'lists' else 'fixed'}{n}", f"list{n}"
            if new in lists: continue
            if step == "lists": prompt = WRITE
            else:
                got = {(r["item"], r["run"]): r["answer"] for r in log.rows if r["arm"] == old and "error" not in r}; cases = []
                for k, (i, s, p, c) in enumerate([x for x in claims if x[1] == "practice" and x[0] not in WRONG], 1):
                    a = ["yes" if verdict(got[i, j]) else "no" for j in range(1, len(lists[old]) + 1)]
                    cases.append(f"<case {k}>\nPassage: {p}\n\nClaim: {c}\n\nRight verdict: {'accept' if i.endswith('right') else 'reject'}\nAnswers to lines 1 to {len(a)}: {', '.join(a)}, so the claim was {'accepted' if 'no' not in a else 'rejected'}\n</case {k}>")
                prompt = REPAIR.format(lines="\n".join(f"{j}. {l}" for j, l in enumerate(lists[old], 1)), n=len(cases), cases="\n\n".join(cases))
            r = ask("opus", "high", "You write checklists for other models.", prompt, False); log.add(f"opus-{step}", new, 1, r)
            lists[new] = lines(r["answer"]); json.dump(lists, open(path, "w"), indent=1, ensure_ascii=False); print(new, len(lists[new]), "lines", flush=True)
    if step == "lists": run([c for n in (1, 2, 3) for c in by_line(f"list{n}", ("practice", "score"))], log)
    if step == "fixed": run([c for n in (1, 2, 3) for c in by_line(f"fixed{n}", ("score",))], log)
