"""How often does a rule 'fails without, passes with' let in an entry that does nothing (same success rate p both times), and one that works (0.1 -> 0.9)?"""
from math import comb
def tail(n, k, p): return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))      # at least k right
for name, n, most, least in (("1 run each", 1, 0, 1), ("3 each, 0 of 3 then 3 of 3", 3, 0, 3), ("3 each, at most 1 then at least 2", 3, 1, 2), ("4 each, at most 1 then at least 3", 4, 1, 3), ("5 each, at most 1 then at least 4", 5, 1, 4)):
    f = lambda a, b: (1 - tail(n, most + 1, a)) * tail(n, least, b)
    print(f"{name:36} useless let in, worst case: {max(f(p/100, p/100) for p in range(101)):.0%}   working let in: {f(.1, .9):.0%}")
