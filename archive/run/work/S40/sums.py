"""Sums at the list prices of Dec 2026 ($ per million tokens): cache write 1h, cache read, output."""
P = {"opus": (8, .20, 20), "sonnet": (4, .10, 10), "haiku": (.20, .01, .50)}
def go_on(size, calls, new=1500, out=400, m="opus", cold=False):
    """Cost of `calls` more calls in a session already `size` tokens long; cold = its cache has expired."""
    w, r, o = P[m]; c = size * (w if cold else r); s = size
    for _ in range(calls): c += s * r + new * w + out * o; s += new + out
    return c / 1e6
print("1. Going on against starting fresh (10k basis + 15k of notes and re-reading), Opus, $")
for size in (50, 100, 200, 400):
    for calls in (5, 20, 60):
        print(f"   {size}k long, {calls} calls more: warm {go_on(size*1000, calls):.2f}  cache expired {go_on(size*1000, calls, cold=True):.2f}  fresh {go_on(10000, calls)+15000*8/1e6+.05:.2f}")
print("2. Legwork of n calls (1500 tokens in, 200 out each) in the main session, 100 main calls after it, against a helper that returns 1500 tokens")
for n in (3, 10, 30, 100):
    own = go_on(40000, n, out=200) + n * 1700 * 100 * .20 / 1e6
    row = [f"own {own:.2f}"]
    for m in ("opus", "sonnet", "haiku"):
        row.append(f"{m} {go_on(9000, n, out=200, m=m, cold=True) + (600*20 + 1500*8 + 1500*100*.20 + 40000*.20)/1e6:.2f}")
    print(f"   n={n}: " + "  ".join(row))
print("3. Low first, only noticed failures redone at high (vendor figures, Opus 5.5: low 87.4% $0.11, medium 92.8% $0.21, high 95.3% $0.29); redo succeeds in x of the failures")
for x in (.76, .5, .21):
    for caught in (1, .8, .5, .2):
        good = .874 + .126 * caught * x; cost = .11 + .126 * caught * .29
        print(f"   redo works {x:.0%}, check notices {caught:.0%}: {good:.1%} for ${cost:.3f}, ${cost/good:.3f} per good answer")
