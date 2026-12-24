"""ask.py - one short, separate Claude call per question. Used by both tests.

Each call: `claude -p` from an empty folder, no tools, no skills, no connectors, no project files, its own short system prompt.
Every answer is written to a file the moment it arrives, so a stop loses nothing and a restart skips what is done.
A cost cap ends the run. Costs are list prices as the program reports them.
"""
import json, os, re, subprocess, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor

MODEL = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-6", "opus": "claude-opus-5-6"}
EMPTY = tempfile.mkdtemp(prefix="empty-"); LOCK = threading.Lock(); STOP = threading.Event()


def ask(model, effort, system, prompt, cache):
    env = dict(os.environ, **({"FORCE_PROMPT_CACHING_5M": "1"} if cache else {"DISABLE_PROMPT_CACHING": "1"}))
    cmd = ["claude", "-p", "--model", MODEL[model], "--effort", effort, "--tools", "", "--system-prompt", system, "--strict-mcp-config",
           "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
    err = ""
    for k in range(3):
        if STOP.is_set(): return None
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=240, cwd=EMPTY, env=env)
            d = json.loads(p.stdout)
            if not d.get("is_error") and isinstance(d.get("result"), str):
                u = d["usage"]; served = max((d.get("modelUsage") or {MODEL[model]: {}}).items(), key=lambda x: x[1].get("outputTokens", 0))[0]
                return dict(answer=d["result"].strip(), usd=d["total_cost_usd"], served=served, fresh=u["input_tokens"], written=u["cache_creation_input_tokens"],
                            reread=u["cache_read_input_tokens"], out=u["output_tokens"], ms=d["duration_ms"])
            err = str(d.get("result"))[:300]
            if "limit" in err.lower() and ("usage" in err.lower() or "reset" in err.lower()): STOP.set(); print("STOPPED:", err, flush=True); return None
        except Exception as e: err = f"{type(e).__name__}: {str(e)[:200]}"
        time.sleep(3 * (k + 1))
    return dict(error=err)


def verdict(answer):
    """yes -> True, no -> False. Takes the first word if it is yes or no, else the last yes or no in the answer."""
    m = re.match(r"\W*(yes|no)\b", answer, re.I); w = [m.group(1)] if m else re.findall(r"\b(yes|no)\b", answer, re.I)
    return w[-1].lower() == "yes" if w else None


def number(answer):
    """The last number in the last line that has one."""
    for line in reversed(answer.split("\n")):
        n = re.findall(r"(?<![\w.])-?(?:\d[\d,]*(?:\.\d+)?|\.\d+)", line.replace("−", "-"))
        if n: return float(n[-1].replace(",", ""))


class Log:
    """The answers file. Knows what is done and what has been spent."""
    def __init__(self, path, cap):
        self.path, self.cap = path, cap; self.rows = [json.loads(l) for l in open(path)] if os.path.exists(path) else []
        self.done = {(r["arm"], r["item"], r["run"]) for r in self.rows if "error" not in r}; self.spent = sum(r.get("usd", 0) for r in self.rows)

    def add(self, arm, item, run, r):
        with LOCK:
            row = dict(arm=arm, item=item, run=run, **r); self.rows.append(row); self.spent += r.get("usd", 0)
            if "error" not in r: self.done.add((arm, item, run))
            open(self.path, "a").write(json.dumps(row, ensure_ascii=False) + "\n")
            if self.spent >= self.cap and not STOP.is_set(): STOP.set(); print(f"STOPPED: the cap of ${self.cap} is reached", flush=True)


def run(chains, log, workers=int(os.environ.get("WORKERS", 8))):
    """chains: lists of calls (arm, item, run, model, effort, system, prompt, cache). Calls in one chain go one after the other, chains side by side."""
    n = [0]; todo = sum((c[0], c[1], c[2]) not in log.done for ch in chains for c in ch); t0 = time.time(); print(f"{todo} calls to make, ${log.spent:.2f} spent so far", flush=True)
    def chain(ch):
        for arm, item, k, model, effort, system, prompt, cache in ch:
            if STOP.is_set(): return
            if (arm, item, k) in log.done: continue
            r = ask(model, effort, system, prompt, cache)
            if r is None: return
            log.add(arm, item, k, r); n[0] += 1
            if n[0] % 50 == 0: print(f"{n[0]}/{todo}  ${log.spent:.2f}  {time.time() - t0:.0f}s", flush=True)
    with ThreadPoolExecutor(workers) as ex: list(ex.map(chain, chains))
    print(f"finished: {n[0]} calls, ${log.spent:.2f}, {time.time() - t0:.0f}s, errors {sum('error' in r for r in log.rows)}", flush=True)
