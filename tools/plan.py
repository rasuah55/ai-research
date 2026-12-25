#!/usr/bin/env python3
"""plan.py - the tracker of the plan. It keeps run/status.json and refuses anything the plan doesn't allow.
Only the coordinator runs the commands that change something. After each one: bash tools/save.sh "what changed"

  next                                  what to do now
  check                                 is everything still as agreed?
  start STEP                            begin a step (only when the steps before it are done)
  done STEP "what shows it is done"
  open STEP ROLE MODEL [GAP]            log a session BEFORE starting it; prints its number, or says why it isn't allowed
  in S4                                 the session has handed in its work, saved in run/work/S4/
  stopped S4 [limit]                    the session stopped; "limit" if it only waits for a usage limit to reset
  resume S4
  without S4 "what the person said"     go on without a session that stopped twice
  gap "neutral question" "what it could change"          step 2 only
  settle G1 "answer"  |  park G1 "simplest answer for now"
  again G1 [G2 ..] "what the gatekeeper rejected, or the new evidence"     the second and last pass
  cut "why"                             the sessions are used up: go to the trial, or judge the trial, with what there is
  change "what and why"                 the one change after the trial
  round "why"                           go through steps 1 to 6 again with what was learned; the old round is kept in run/rounds/
  ask "question" STEP                   for the person; only STEP waits for the answer
  answered Q1 "answer"
  revise "what changed" "what we learned"       after an edit of run/steps.json; only between steps
  intent "why"                          after an edit of run/intent.md; only when the person changed the intent
"""
import sys, os, json, hashlib, datetime

ROOT = os.environ.get("PLAN_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.join(ROOT, "run"); STATUS = os.path.join(RUN, "status.json")
WORD = {"no": "Not started", "on": "**Working**", "done": "Done", "skip": "Not needed", "cut": "Cut short"}
OVER = ("done", "skip", "cut")
BUILD = ("3", "4", "5")


def no(why): sys.exit("NOT ALLOWED: " + why)
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
def sha(name): return hashlib.sha256(open(os.path.join(RUN, name), "rb").read()).hexdigest()[:16]
def plan(): return json.load(open(os.path.join(RUN, "steps.json"), encoding="utf8"))


def load():
    if os.path.exists(STATUS):
        return json.load(open(STATUS, encoding="utf8"))
    return {"intent": sha("intent.md"), "steps_file": sha("steps.json"), "pass": 1, "steps": {s["id"]: {"is": "no"} for s in plan()["steps"]},
            "sessions": [], "gaps": [], "questions": [], "changes": 0, "log": []}


def save(st, what=None):
    if what: st["log"].append([now(), what])
    json.dump(st, open(STATUS + ".tmp", "w", encoding="utf8"), indent=1, ensure_ascii=False); os.replace(STATUS + ".tmp", STATUS)
    g = os.path.join(ROOT, ".git")
    if os.path.isdir(g): open(os.path.join(g, "readme_due"), "w").close()       # tells save.sh to rebuild the page


def work(sid):
    """fingerprint of what a session has saved so far"""
    d = os.path.join(RUN, "work", sid); h = hashlib.sha256(); some = False
    for base, _, files in sorted(os.walk(d)):
        for f in sorted(files):
            some = True; h.update(f.encode()); h.update(open(os.path.join(base, f), "rb").read())
    return h.hexdigest()[:16] if some else ""


def used(st):
    t = sum(s["step"] == "6" for s in st["sessions"])
    return len(st["sessions"]) - t, t


def title(p, i): return next((s["title"] for s in p["steps"] if s["id"] == i), i)
def find(xs, i, what): return next((x for x in xs if x["id"] == i), None) or no(f"there is no {what} {i}")
def live(st, step=None): return [s for s in st["sessions"] if s["is"] in ("running", "stopped", "waiting") and s["role"] != "coordinator" and step in (None, s["step"])]


def problems(st, p):
    bad = []
    if sha("intent.md") != st["intent"]: bad.append("The intent was changed. Only the person can change it")
    if sha("steps.json") != st["steps_file"]: bad.append("The steps or limits were changed without saying what we learned")
    if len(st["sessions"]) > p["limits"]["sessions"]: bad.append("More sessions than the limit")
    return bad


def missing(st, p, step):
    """roles that still have to hand in before a step can be done"""
    out = []
    if st.get("trial_cut") and step == "6": return out
    for role, r in p["roles"].get(step, {}).items():
        if r.get("pass", st["pass"]) != st["pass"] or not r.get("must"): continue
        spots = [g["id"] for g in st["gaps"] if g["is"] == "open"] if r.get("per_gap") else [None]
        for g in spots:
            n = sum(s["step"] == step and s["role"] == role and s["gap"] == g and s["is"] in ("in", "done without") and (step not in BUILD or s["pass"] == st["pass"]) for s in st["sessions"])
            if n < r["must"]: out.append(f"{role}{' for ' + g if g else ''} ({n} of {r['must']} in)")
    return out


def ready(st, p, s):
    return st["steps"][s["id"]]["is"] == "no" and all(st["steps"][n]["is"] in OVER for n in s["needs"]) and not any(q["step"] == s["id"] and not q["answer"] for q in st["questions"])


def todo(st, p):
    out = [b + "." for b in problems(st, p)]
    if out: return out
    for s in st["sessions"]:
        if s["is"] == "stopped": out.append(f"Resume {s['id']} ({s['role']}) from its saved work.")
        if s["is"] == "waiting": out.append(f"Resume {s['id']} ({s['role']}) once the usage limit has reset.")
    for s in p["steps"]:
        if s.get("person"): continue
        if st["steps"][s["id"]]["is"] == "on":
            m = missing(st, p, s["id"]); r = [x["id"] for x in live(st, s["id"]) if x["is"] == "running"]
            out.append(f"Step {s['id']}, {s['title'].lower()}: " + (f"{', '.join(r)} still working." if r else "still needed: " + ", ".join(m) + "." if m else f"finish it. Done when: {s['done_when']}."))
        elif ready(st, p, s): out.append(f"Start {'' if s['id'][0] == 'A' else 'step '}{s['id']}: {s['title'].lower()}.")
    if not out: out = ["The plan is finished." if all(x["is"] in OVER for x in st["steps"].values()) else "Nothing. It waits for the person."]
    return out


def for_person(st, p):
    out = [f"{q['id']}: {q['q']} (step {q['step']} waits for this)" for q in st["questions"] if not q["answer"]]
    if st["steps"]["A5"]["is"] == "no": out.append("Think of three real tasks, as different from each other as possible. Don't say what they are; say only when there are three. Needed before step 6.")
    if st["steps"]["6"]["is"] == "on" and not missing(st, p, "6"): out.append("Compare the unlabelled results of the three tasks, and say which are what was meant.")
    return out


def run(a):
    p = plan(); st = load(); lim = p["limits"]; c, a = a[0], a[1:]
    if c == "next": print("\n".join("- " + x for x in todo(st, p)) + ("\nFor the person:\n" + "\n".join("- " + x for x in for_person(st, p)) if for_person(st, p) else "")); return
    if c == "check":
        b = problems(st, p); print("\n".join(b) or "As agreed."); sys.exit(bool(b))
    if c == "intent": st["intent"] = sha("intent.md"); return save(st, f"The person changed the intent: {a[0]}")
    if c == "revise":
        if live(st): no("sessions are still working. The plan changes only between steps")
        what, learned = a
        for s in p["steps"]: st["steps"].setdefault(s["id"], {"is": "no"})
        st["steps_file"] = sha("steps.json"); return save(st, f"Plan revised: {what}. Because we learned: {learned}")
    if problems(st, p): no("; ".join(problems(st, p)))
    if c == "start":
        s = find(p["steps"], a[0], "step"); i = s["id"]
        if s.get("person"): no("that one is for the person. Use: done")
        if st["steps"][i]["is"] != "no": no(f"step {i} is {st['steps'][i]['is']}")
        wait = [n for n in s["needs"] if st["steps"][n]["is"] not in OVER]
        if wait: no(f"step {i} comes after " + ", ".join(f"{n} ({title(p, n).lower()})" for n in wait))
        if not ready(st, p, s): no("a question for the person has to be answered first")
        st["steps"][i] = {"is": "on"}; return save(st, f"Step {i} started: {s['title']}")
    if c == "done":
        i, proof = a; s = find(p["steps"], i, "step")
        if not proof.strip(): no("say what shows it is done")
        if st["steps"][i]["is"] != ("no" if s.get("person") else "on"): no(f"step {i} hasn't been started, or is over")
        if live(st, i): no("still working or stopped: " + ", ".join(x["id"] for x in live(st, i)))
        if missing(st, p, i): no("not in yet: " + ", ".join(missing(st, p, i)))
        if i == "5" and any(g["is"] == "open" for g in st["gaps"]): no("every gap has to be settled or parked: " + ", ".join(g["id"] for g in st["gaps"] if g["is"] == "open"))
        st["steps"][i] = {"is": "done", "proof": proof}
        if i == "2" and not st["gaps"]:
            for x in BUILD: st["steps"][x] = {"is": "skip"}
        return save(st, f"Step {i} done: {proof}")
    if c == "open":
        i, role, model = a[:3]; gap = a[3] if len(a) > 3 else None; model = model.lower()
        b, t = used(st); share = lim["sessions"] - lim["kept_for_trial"]
        if b + t >= lim["sessions"]: no(f"all {lim['sessions']} sessions are used")
        if role == "coordinator":
            if any(s["role"] == role for s in st["sessions"]): no("there is one coordinator. Use: resume")
        else:
            r = p["roles"].get(i, {}).get(role) or no(f"step {i} has no {role}. It has: " + (", ".join(p["roles"].get(i, {})) or "no sessions"))
            if i == "after":
                if not st["changes"]: no("log the change first: change")
            elif st["steps"][i]["is"] != "on": no(f"step {i} isn't under way")
            if r.get("pass", st["pass"]) != st["pass"]: no(f"{role} belongs to pass {r['pass']}")
            if model not in r["models"]: no(f"{role} runs on " + " or ".join(r["models"]))
            if r.get("per_gap"):
                if find(st["gaps"], gap, "gap")["is"] != "open": no(f"{gap} is closed")
            else: gap = None
            same = [s for s in st["sessions"] if s["step"] == i and s["role"] == role and s["gap"] == gap and s["is"] != "given up" and (i not in BUILD or s["pass"] == st["pass"])]
            if any(q["step"] == i and not q["answer"] for q in st["questions"]): no("a question for the person has to be answered first")
            if len(same) >= r["max"]: no(f"{role} has had its {r['max']} session(s)")
            if r.get("same_model") and same and same[0]["model"] != model: no(f"the trial runs on one model, {same[0]['model']}")
        if i not in ("6", "after") and b >= share: no(f"the {share} sessions for building are used. Park what is open, then: cut")
        sid = f"S{st.get('before', {}).get('sessions', 0) + len(st['sessions']) + 1}"
        st["sessions"].append({"id": sid, "step": i, "role": role, "model": model, "gap": gap, "pass": st["pass"], "is": "running", "stops": 0, "saved": ""})
        save(st, f"{sid} opened: {role}, {model}{', ' + gap if gap else ''}"); print(sid); return
    if c in ("in", "stopped", "resume"):
        s = find(st["sessions"], a[0], "session")
        if s["is"] in ("in", "given up"): no(f"{s['id']} is over")
        if c == "in":
            if s["step"] != "6" and s["role"] != "coordinator" and not work(s["id"]): no(f"nothing is saved in run/work/{s['id']}/")
            s["is"] = "in"; return save(st, f"{s['id']} handed in")
        if c == "resume":
            if s["is"] == "running": no(f"{s['id']} is running")
            s["is"] = "running"; return save(st, f"{s['id']} resumed")
        if s["is"] != "running": no(f"{s['id']} isn't running")
        if a[1:] == ["limit"]: s["is"] = "waiting"; return save(st, f"{s['id']} waits for a usage limit to reset")
        w = work(s["id"]); s["stops"] = 1 if w != s["saved"] else s["stops"] + 1; s["saved"] = w
        if s["stops"] < 2 or s["role"] == "coordinator": s["is"] = "stopped"; return save(st, f"{s['id']} stopped")
        s["is"] = "given up"; save(st, f"{s['id']} stopped twice without new work")
        if s["gap"]: print(f"Park {s['gap']}: park {s['gap']} \"simplest answer for now\"")
        else:
            st["questions"].append({"id": f"Q{len(st['questions']) + 1}", "q": f"{s['id']} ({s['role']}) stopped twice without new work. Try again, or go on without it?", "step": s["step"], "answer": ""})
            save(st); print("This goes to the person.")
        return
    if c == "without":
        s = find(st["sessions"], a[0], "session")
        if s["is"] != "given up" or s["gap"]: no("that is only for a session that stopped twice, and not for a gap (park the gap)")
        if not any(q["answer"] and q["q"].startswith(s["id"] + " ") for q in st["questions"]): no("the person decides that. Log the answer first: answered")
        s["is"] = "done without"; return save(st, f"Going on without {s['id']}: {a[1]}")
    if c == "gap":
        q, changes = a
        if st["steps"]["2"]["is"] != "on": no("gaps are named in step 2")
        if len(st["gaps"]) >= lim["gaps"]: no(f"{lim['gaps']} gaps at most. Keep the ones that would change the result most")
        g = f"G{st.get('before', {}).get('gaps', 0) + len(st['gaps']) + 1}"; st["gaps"].append({"id": g, "q": q, "changes": changes, "is": "open", "answer": ""}); save(st, f"{g} named: {q}"); print(g); return
    if c in ("settle", "park"):
        g = find(st["gaps"], a[0], "gap")
        if g["is"] != "open": no(f"{g['id']} is {g['is']}. Only new evidence reopens it: again")
        if c == "settle" and (st["steps"]["5"]["is"] != "on" or missing(st, p, "5")): no("a gap is settled in step 5, after the gatekeeper has handed in")
        if not a[1].strip(): no("give the answer")
        g["is"] = {"settle": "settled", "park": "parked"}[c]; g["answer"] = a[1]
        for s in st["sessions"]:
            if s["gap"] == g["id"] and s["is"] in ("running", "stopped", "waiting"): s["is"] = "given up"
        return save(st, f"{g['id']} {g['is']}")
    if c == "again":
        *ids, why = a
        if not ids or not why.strip(): no("name the gaps and the reason")
        if st["pass"] >= lim["passes"]: no("the second pass was the last. Park what is still open")
        if st["steps"]["5"]["is"] != "on" or missing(st, p, "5"): no("the gatekeeper has to hand in first (step 5)")
        for i in ids: g = find(st["gaps"], i, "gap"); g["is"] = "open"; g["answer"] = ""
        rest = [g["id"] for g in st["gaps"] if g["is"] == "open" and g["id"] not in ids]
        if rest: no("settle or park these first: " + ", ".join(rest))
        st["pass"] += 1
        for x in BUILD: st["steps"][x] = {"is": "no"}
        return save(st, f"Second pass for {', '.join(ids)}: {why}")
    if c == "cut":
        b, t = used(st)
        if st["steps"]["6"]["is"] == "on":
            if b + t < lim["sessions"]: no("there are sessions left")
            if live(st): no("sessions are still working")
            if not any(s["step"] == "6" and s["is"] == "in" for s in st["sessions"]): no("there is nothing to judge. This goes to the person: ask")
            st["trial_cut"] = a[0]; return save(st, f"All sessions used. The trial is judged on what is in: {a[0]}")
        if b < lim["sessions"] - lim["kept_for_trial"]: no("there are building sessions left")
        if st["steps"]["2"]["is"] != "done": no("there is no version to try yet")
        if any(g["is"] == "open" for g in st["gaps"]) or live(st): no("park the open gaps and close the running sessions first")
        for x in BUILD:
            if st["steps"][x]["is"] not in OVER: st["steps"][x] = {"is": "cut"}
        return save(st, f"Building cut short: {a[0]}")
    if c == "change":
        if st["steps"]["6"]["is"] != "done": no("the trial comes first")
        if st["changes"] >= lim["changes_after_trial"]: no("the result has been changed once already")
        st["changes"] += 1; return save(st, f"Changed after the trial: {a[0]}")
    if c == "round":
        if not a[0].strip(): no("say why")
        if live(st): no("sessions are still working")
        if st["steps"]["6"]["is"] not in ("on", "done") or missing(st, p, "6"): no("the trial has to be judged first")
        n = st.get("round", 1); d = os.path.join(RUN, "rounds", str(n)); os.makedirs(d)
        json.dump(st, open(os.path.join(d, "status.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
        b = st.get("before", {}); st["before"] = {"sessions": b.get("sessions", 0) + len(st["sessions"]), "gaps": b.get("gaps", 0) + len(st["gaps"])}
        st.update({"round": n + 1, "pass": 1, "sessions": [s for s in st["sessions"] if s["role"] == "coordinator"], "gaps": [], "questions": [], "changes": 0}); st.pop("trial_cut", None)
        st["before"]["sessions"] -= len(st["sessions"])
        for i in st["steps"]:
            if i == "A5" or i[0] != "A": st["steps"][i] = {"is": "no"}
        return save(st, f"Round {n + 1} started: {a[0]}")
    if c == "ask":
        find(p["steps"], a[1], "step"); q = f"Q{len(st['questions']) + 1}"
        st["questions"].append({"id": q, "q": a[0], "step": a[1], "answer": ""}); save(st, f"{q} asked"); print(q); return
    if c == "answered": q = find(st["questions"], a[0], "question"); q["answer"] = a[1]; return save(st, f"{q['id']} answered")
    sys.exit(__doc__)


def cell(x): return str(x or "").replace("|", "/").replace("\n", " ")


def page():
    """the top of README.md, as a list of lines"""
    p = plan(); st = load(); lim = p["limits"]; S = st["steps"]; b, t = used(st); share = lim["sessions"] - lim["kept_for_trial"]
    ask = for_person(st, p); bad = problems(st, p)
    short = [f"The trial is incomplete: {st['trial_cut']}"] if st.get("trial_cut") else []
    out = ["## Now", ""]
    if bad: out += ["> **Stopped:** " + ". ".join(bad) + ".", ""]
    out += ["**Next**", "", *["- " + x for x in todo(st, p)], ""]
    out += ["**For the person**", "", *(["- " + x for x in ask] or ["- Nothing."]), ""]
    if st.get("round", 1) > 1: out += [f"**Round {st['round']}.** The earlier ones are in [run/rounds](run/rounds).", ""]
    out += [f"**Sessions used:** {b} of {share} for building, {t} of {lim['kept_for_trial']} for the trial." + (" This is the second and last pass." if st["pass"] > 1 else ""), ""]
    out += [x + "\n" for x in short]
    if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "run", "board", "whole.md")):
        out += ["**The result so far:** [the way of working](run/board/whole.md)" + (". Checked, but not yet tried on real tasks." if S["5"]["is"] == "done" and S["6"]["is"] != "done" else ""), ""]
    kind = {"no": "todo", "on": "now", "done": "done", "skip": "done", "cut": "done"}
    lab = lambda i: f'"{i}. {title(p, i)}"'
    need = {s["id"]: s["needs"] for s in p["steps"]}
    out += ["## Map", "", "Green is done, orange is being worked on, grey is still to come.", "", "```mermaid", "flowchart TD"]
    out += [f"  s{s['id']}[{lab(s['id'])}]:::{kind[S[s['id']]['is']]}" for s in p["steps"]]
    out += [f"  s{n} --> s{s['id']}" for s in p["steps"] for n in s["needs"] if not any(n in need[m] for m in s["needs"])]      # an arrow already implied by another is left out
    out += ['  s5 -. "once more, only for gaps that need it" .-> s3',
            "  classDef done fill:#2da44e,stroke:#1a7f37,color:#ffffff", "  classDef now fill:#fb8f44,stroke:#bc4c00,color:#000000", "  classDef todo fill:#eaeef2,stroke:#8c959f,color:#24292f", "```", ""]
    out += ["## Steps", "", "| Step | Who | Done when | Status |", "|---|---|---|---|"]
    for s in p["steps"]:
        x = S[s["id"]]; name = f"{s['id']}. {s['title']}"
        out.append(f"| {name} | {s['who']} | {cell(s['done_when'])} | {'Waiting for the person' if s.get('person') and x['is'] == 'no' else WORD[x['is']]}{': ' + cell(x['proof']) if x.get('proof') else ''} |")
    out.append("")
    if st["gaps"]:
        out += ["## Gaps", "", "| Gap | Question | Status | Answer |", "|---|---|---|---|", *[f"| {g['id']} | {cell(g['q'])} | {g['is'].capitalize()} | {cell(g['answer'])} |" for g in st["gaps"]], ""]
        if any(g["is"] == "parked" for g in st["gaps"]): out += ["Parked means the simplest answer is used for now. It isn't settled.", ""]
    if st["sessions"]:
        out += ["## Sessions", "", "| Session | Step | Job | Model | Status |", "|---|---|---|---|---|", *[f"| {s['id']} | {s['step']} | {s['role']}{' ' + s['gap'] if s['gap'] else ''} | {s['model'].capitalize()} | {s['is'].capitalize()} |" for s in st["sessions"]], ""]
    out += ["## What keeps it on course", "",
            "- Everything is measured against [the intent](run/intent.md). If its text changes, the tracker stops until the person confirms it.",
            "- A step starts only when the ones before it are done, and it is done only when the tracker says what shows it.",
            f"- At most {lim['gaps']} gaps, {lim['passes']} passes, {lim['sessions']} sessions, one restart without new work, and one change after the trial. The script refuses anything beyond that.",
            "- The plan itself can change, but only between steps, and only with a note of what was learned.",
            "- The script can't tell whether work is good. The gatekeeper judges that.",
            "- It sees only sessions that were logged. The coordinator logs each one before starting it.", ""]
    if st["log"]: out += ["## Latest changes", "", *[f"- {w} UTC: {cell(x)}" for w, x in st["log"][-8:][::-1]], ""]
    return out


if __name__ == "__main__":
    try: run(sys.argv[1:]) if sys.argv[1:] else print(__doc__)
    except (IndexError, ValueError): sys.exit("Something is missing in that command.\n" + __doc__)
