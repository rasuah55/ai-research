# How often should an outside look happen? Work goes wrong at random; a look costs money and may raise a false alarm.
# All inputs are assumptions, varied on purpose. Money in dollars of model use. Prints average waste per $20 of work.
import random
def run(T, mtbf, look=.05, sees=.6, false=.15, handle=.15, total=20, n=6000):
    r = random.Random(1); s = 0
    for _ in range(n):
        bad = None; t = 0; waste = 0
        while t < total:
            step = min(T, total - t)
            if bad is None:
                x = r.expovariate(1 / mtbf)
                if x < step: bad = t + x
            t += step
            if T >= total: break                 # never looks
            waste += look
            if bad is not None and r.random() < sees: waste += t - bad; bad = None
            elif bad is None and r.random() < false: waste += handle
        if bad is not None: waste += total - bad  # found by the person, or by nobody
        s += waste
    return s / n
Ts = [.25, .5, 1, 2, 4, 8, 99]
print("waste per $20 of work; interval in $:", Ts)
for m in (3, 10, 30, 100): print(f"goes wrong once per ${m:<4}", [round(run(T, m), 2) for T in Ts])
print("a look that sees only 30%, false alarm 40%:")
for m in (3, 10, 30, 100): print(f"goes wrong once per ${m:<4}", [round(run(T, m, sees=.3, false=.4), 2) for T in Ts])
