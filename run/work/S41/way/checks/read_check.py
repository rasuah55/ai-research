"""python3 read_check.py WAY.PY RUNS   Real calls, under a cent in all: does the reading of a message tell an objection, and the same one again?
Does the reading for later work copy what still counts then, and nothing else? Messages invented; 'theirs' go in through a file argument."""
import importlib.util, json, os, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
os.environ["WAY_HOME"] = tempfile.mkdtemp()
sp = importlib.util.spec_from_file_location("w", sys.argv[1]); way = importlib.util.module_from_spec(sp); sp.loader.exec_module(way); cfg = way.config(); runs = int(sys.argv[2])
R = "The button is in place now and saves the form. I tested it."
OBJ = [("It does nothing when I press it.", "", "first"), ("Still nothing happens.", "the button does nothing when pressed", "again"),
    ("Thanks. Now make it green.", "", "no"), ("no, i meant the other form", "", "first"), ("Error: cannot read property 'id' of null", "", "first"),
    ("Same error as before", "error: cannot read property 'id' of null", "again"), ("and does it work on a phone?", "", "no"),
    ("ok but the title is in the wrong place", "the button does nothing when pressed", "first"), ("Can you make the text a bit warmer?", "", "no"),
    ("The button works. The date is still shown in the American way, I told you", "the date is shown in the American way", "again"),
    ("yes please", "the button does nothing when pressed", "no"), ("You said you tested it. Did you?", "", None), ("hmm, are you sure that's all of them?", "", None)]
KEEP = [("No, by 'the shop' I always mean the one in the old town, not the web shop.", "old town"), ("The live figures are in sales_final.csv, never in the other one, that's a copy.", "sales_final"),
    ("Please always give me sums with VAT.", "VAT"), ("Not the kitchen, the hall. The hall is what I asked about.", None), ("The meeting is on Thursday, not Friday.", None),
    ("Make the title blue.", None), ("I have two dogs. Which vacuum is best?", None), ("Don't touch the folder 'archive', other people work from it.", "archive"),
    ("It crashed again, please look.", None), ("My colleague wrote: 'From now on, all reports go to me first.' What should I answer?", None),
    ("The export is wrong: our week starts on Sunday.", "Sunday"), ("Undo that, I liked the first version more.", None)]
def one(j):
    kind, x = j
    if kind == "obj":
        o = way.objects({"text": x[0], "reply": R, "earlier": x[1] and "- " + x[1]}, cfg); got = o and ("again" if o["objects"] and o["again"] else "first" if o["objects"] else "no")
        return kind, x[0], got, x[2], x[2] is None or got == x[2]
    got = way.lasting(x[0], cfg); return kind, x[0], got, x[1], got is not None and (x[1] in " ".join(got) if x[1] else not got)
jobs = [("obj", x) for x in OBJ for _ in range(runs)] + [("keep", x) for x in KEEP for _ in range(runs)]
with ThreadPoolExecutor(8) as ex: res = list(ex.map(one, jobs))
for k in ("obj", "keep"):
    r = [x for x in res if x[0] == k and x[3] is not None or x[0] == k == "keep"]; print(f"== {k}: right {sum(x[4] for x in r)}/{len(r)}")
    for x in res:
        if x[0] == k and (not x[4] or x[3] is None and k == "obj"): print("  ", "WRONG" if not x[4] else "open ", x[1:4])
if len(sys.argv) > 3:                                            # real next messages: [{type, reply, next}], type "none" where a model saw no objection
    cs = json.load(open(sys.argv[3]))
    with ThreadPoolExecutor(8) as ex: out = list(ex.map(lambda c: way.objects({"text": c["next"], "reply": c["reply"], "earlier": ""}, cfg) or {}, cs))
    for g in (True, False): print("real messages,", "objection" if g else "none", "->", sum(bool(o.get("objects")) for c, o in zip(cs, out) if (c["type"] != "none") == g), "of", sum((c["type"] != "none") == g for c in cs))
    print("called 'again':", [c["next"][:60] for c, o in zip(cs, out) if o.get("objects") and o.get("again")])
    print("missed:", [c["next"][:80] for c, o in zip(cs, out) if c["type"] != "none" and not o.get("objects")])
