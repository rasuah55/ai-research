"""Builds two jobs from Python's own library: files nobody here wrote, with faults planted by a seeded script. Usage: make.py OUTDIR"""
import ast, json, os, random, sys, sysconfig
random.seed(40); out = sys.argv[1]; lib = sysconfig.get_paths()["stdlib"]
def size(p): return os.path.getsize(p)
names = sorted(n for n in os.listdir(lib) if n.endswith(".py") and not n.startswith("_") and 14000 < size(f"{lib}/{n}") < 34000)
random.shuffle(names)
SWAP = {ast.Lt: "<=", ast.LtE: "<", ast.Gt: ">=", ast.GtE: ">", ast.Eq: "!=", ast.NotEq: "==", ast.Is: "is not", ast.IsNot: "is", ast.In: "not in", ast.NotIn: "in"}
def spots(src):
    """Every place where one small token can be flipped: (line, col0, col1, new text, function)."""
    lines, res = src.split("\n"), []
    for f in ast.walk(ast.parse(src)):
        if not isinstance(f, (ast.FunctionDef,)): continue
        for n in ast.walk(f):
            if isinstance(n, ast.Compare) and len(n.ops) == 1 and n.left.end_lineno == n.comparators[0].lineno:
                res.append((n.left.end_lineno, n.left.end_col_offset, n.comparators[0].col_offset, f" {SWAP[type(n.ops[0])]} ", f.name))
            if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)) and isinstance(n.right, ast.Constant) and n.left.end_lineno == n.right.lineno:
                res.append((n.right.lineno, n.left.end_col_offset, n.right.col_offset, " - " if isinstance(n.op, ast.Add) else " + ", f.name))
            if isinstance(n, ast.BoolOp) and n.values[0].end_lineno == n.values[1].lineno and len(n.values) == 2:
                res.append((n.values[1].lineno, n.values[0].end_col_offset, n.values[1].col_offset, " or " if isinstance(n.op, ast.And) else " and ", f.name))
    good = []
    for l, a, b, new, fn in set(res):
        s = lines[l - 1]
        if s.isascii() and "(" not in s[a:b] and ")" not in s[a:b]: good.append((l, a, b, new, fn))
    return sorted(good)
def plant(src, k):
    while True:
        pick = random.sample(spots(src), k)
        if min([abs(x[0] - y[0]) for x in pick for y in pick if x is not y] or [99]) > 8: break
    lines = src.split("\n"); key = []
    for l, a, b, new, fn in pick:
        was = lines[l - 1]; lines[l - 1] = was[:a] + new + was[b:]; key.append({"line": l, "function": fn, "was": was.strip(), "now": lines[l - 1].strip()})
    ast.parse("\n".join(lines)); return "\n".join(lines), key
i = 0
for job, n, k in (("large", 10, 2), ("small", 3, 4)):
    os.makedirs(f"{out}/{job}/files"); key = {}; done = 0
    while done < n:
        name = names[i]; i += 1; src = open(f"{lib}/{name}", encoding="utf-8").read()
        if len(spots(src)) < 15: continue
        done += 1; new, faults = plant(src, k); f = f"part{done:02d}.py"
        open(f"{out}/{job}/files/{f}", "w").write(new); key[f] = {"from": name, "faults": faults}
    json.dump(key, open(f"{out}/{job}-key.json", "w"), indent=1)
    print(job, sum(size(f"{out}/{job}/files/{f}") for f in key), "bytes", {f: v["from"] for f, v in key.items()})
