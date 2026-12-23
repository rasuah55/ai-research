#!/usr/bin/env python3
"""cost.py - what each part of a stream cost, read from this session's own logs. Runs with every save. No AI involved.

Writes streams/NN-name/cost.json: for the lead and for every helper the model, turns, tokens, minutes and dollars at list price.
Prices: vendor page, 23 Dec 2026, $ per million tokens: fresh input, cache write (5 min), cache write (1 h), cached read, output.
"""
import json, glob, os, re, sys, hashlib, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRICE = {"haiku": (0.10, 0.125, 0.20, 0.01, 0.50), "haiku-long": (0.50, 0.625, 1.0, 0.05, 2.50), "sonnet": (2, 2.5, 4, 0.10, 10),
         "opus": (4, 5, 8, 0.20, 20), "fable": (8, 10, 16, 0.20, 40)}
SEARCH = 0.01


def read(path):
    msgs, tools, t = {}, {}, []
    for l in open(path, encoding="utf8", errors="replace"):
        try: o = json.loads(l)
        except Exception: continue
        if o.get("timestamp"): t.append(o["timestamp"])
        m = o.get("message") or {}
        if o.get("type") != "assistant" or not isinstance(m, dict): continue
        for b in m.get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use": tools[b.get("id")] = b.get("name")
        if m.get("usage") and m.get("model", "").startswith("claude"): msgs[m.get("id")] = (m["model"], m["usage"])
    if not msgs: return None
    r = dict(turns=len(msgs), start_tokens=0, largest=0, fresh=0, written=0, reread=0, out=0, searches=sum(v == "WebSearch" for v in tools.values()), tool_calls=len(tools), usd=0.0)
    models = {}
    for i, (model, u) in enumerate(msgs.values()):
        f, w, c, o = (u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
        h = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0; size = f + w + c
        fam = next((k for k in ("haiku", "sonnet", "opus", "fable") if k in model), "opus")
        p = PRICE["haiku-long" if fam == "haiku" and size > 100000 else fam]
        usd = (f * p[0] + (w - h) * p[1] + h * p[2] + c * p[3] + o * p[4]) / 1e6
        if i == 0: r["start_tokens"] = size
        r["largest"] = max(r["largest"], size); r["fresh"] += f; r["written"] += w; r["reread"] += c; r["out"] += o; r["usd"] += usd
        models[fam] = models.get(fam, 0) + 1
    r["usd"] = round(r["usd"] + SEARCH * r["searches"], 4); r["model"] = max(models, key=models.get)
    if t:
        a, b = (datetime.datetime.fromisoformat(x.replace("Z", "+00:00")) for x in (min(t), max(t)))
        r["minutes"] = round((b - a).total_seconds() / 60, 1)
    return r


def main():
    sf = os.path.join(ROOT, ".git", "stream"); sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not os.path.exists(sf) or not sid: return
    d = sorted(glob.glob(os.path.join(ROOT, "streams", open(sf).read().strip() + "-*")))
    logs = glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl"))
    if not d or not logs: return
    part = {"lead": read(logs[0]), "helpers": []}
    for p in sorted(glob.glob(logs[0][:-6] + "/subagents/agent-*.jsonl")):
        r = read(p)
        if not r: continue
        try: m = json.load(open(p[:-6] + ".meta.json"))
        except Exception: m = {}
        part["helpers"].append(dict(job=str(m.get("description", ""))[:80], kind=m.get("agentType", ""), **r))
    out = os.path.join(d[0], "cost.json")
    try: allp = json.load(open(out))
    except Exception: allp = {"parts": {}}
    allp["parts"][hashlib.sha1(sid.encode()).hexdigest()[:6]] = part
    every = [x for q in allp["parts"].values() for x in [q["lead"], *q["helpers"]] if x]
    allp["usd_total"] = round(sum(x["usd"] for x in every), 2); allp["helpers_total"] = sum(len(q["helpers"]) for q in allp["parts"].values())
    by = {}
    for x in every: by[x["model"]] = round(by.get(x["model"], 0) + x["usd"], 2)
    allp["usd_by_model"] = by; allp["usd_lead"] = round(sum(q["lead"]["usd"] for q in allp["parts"].values() if q["lead"]), 2)
    json.dump(allp, open(out + ".tmp", "w"), indent=1); os.replace(out + ".tmp", out)


if __name__ == "__main__":
    try: main()
    except Exception as e: print("cost.py:", type(e).__name__, e, file=sys.stderr)
