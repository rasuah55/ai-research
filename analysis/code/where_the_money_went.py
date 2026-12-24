"""Where did this project's own money go? From the cost records saved with every topic (list prices, 23 December 2026).

Leads are Opus sessions that keep their memory for an hour (writing costs double the normal input price).
Helpers are Haiku or Sonnet sub-agents that keep it for five minutes.
"""
import glob, json, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = {"haiku": (.1, .125, .01, .5), "sonnet": (2, 2.5, .1, 10), "opus": (4, 8, .2, 20)}   # fresh, write, re-read, output, $ per million
S = {"sonnet-lead": (2, 4, .1, 10)}
def parts(x, lead):
    p = S["sonnet-lead"] if lead and x["model"] == "sonnet" else P[x["model"]]
    return [x["fresh"] * p[0] / 1e6, x["written"] * p[1] / 1e6, x["reread"] * p[2] / 1e6, x["out"] * p[3] / 1e6]
groups, starts, once = {}, {}, {}
for f in sorted(glob.glob(R + "/streams/*/cost.json")):                                    # one session can be in several files, each time with its running total: keep the largest
    for sid, part in json.load(open(f))["parts"].items():
        if sid not in once or part["lead"]["usd"] > once[sid]["lead"]["usd"]: once[sid] = part
if once:
    for part in once.values():
        L = part["lead"]; who = "coordinator (this plan's main chat)" if L["turns"] > 150 else "topic leads"
        for x, name, lead in [(L, who, True)] + [(h, h["model"].capitalize() + " helpers", False) for h in part["helpers"]]:
            if x["model"] not in P: continue
            g = groups.setdefault(name, [0, 0, [0] * 4]); g[0] += 1; g[1] += x["turns"]
            for i, v in enumerate(parts(x, lead)): g[2][i] += v
            starts.setdefault(name, []).append(x["start_tokens"])
print(f"{'who':38s} runs turns   cost | fresh  written  re-read  output | tokens before any work (median)")
for k, (n, t, v) in groups.items():
    s = sum(v); st = sorted(starts[k]); print(f"{k:38s} {n:4d} {t:5d} ${s:6.2f} | {100*v[0]/s:4.0f}% {100*v[1]/s:7.0f}% {100*v[2]/s:7.0f}% {100*v[3]/s:6.0f}% | {st[len(st)//2]:,}")
m = sorted(starts["topic leads"])[len(starts["topic leads"]) // 2]
print(f"\nStarting one more session costs {m:,} tokens before it does anything. Written once at the one-hour price:")
for k, p in (("Opus", 8), ("Sonnet", 4), ("Haiku", .2)): print(f"   {k:7s} ${m*p/1e6:.2f}, and ${m*{'Opus':.2,'Sonnet':.1,'Haiku':.01}[k]/1e6*50:.2f} more to re-read it over 50 turns")
h = sorted(starts["Haiku helpers"])[len(starts["Haiku helpers"]) // 2]; print(f"A helper started inside a session begins with {h:,} tokens, {m/h:.0f} times fewer.")
