#!/usr/bin/env python3
"""How much do extra voters help when their mistakes overlap?

Each of n voters is right with chance p. Their mistakes are correlated: rho is the correlation between two voters' being wrong
(0 = independent, 1 = they always fail together). Modelled with a shared hidden "how hard is this question" factor (Gaussian copula).
Prints majority-vote accuracy, the number of independent voters the group is worth, and the ceiling no number of voters can pass.
"""
import numpy as np
from math import erf, sqrt
rng = np.random.default_rng(3)
Phi = lambda x: 0.5 * (1 + np.vectorize(erf)(x / sqrt(2)))
Z = rng.standard_normal(200000)


def inv(p):
    lo, hi = -8, 8
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if 0.5 * (1 + erf(m / sqrt(2))) < p else (lo, m)
    return (lo + hi) / 2


def cond(p, a):
    """chance of being right given the question's hidden ease, for latent correlation a"""
    return Phi((inv(p) + sqrt(a) * Z) / sqrt(1 - a)) if a < 1 else (Z < inv(p)).astype(float)


def rho_of(p, a):
    q = cond(p, a); return (np.mean(q * q) - p * p) / (p * (1 - p))


def latent(p, rho):
    lo, hi = 0.0, 0.999
    for _ in range(30):
        m = (lo + hi) / 2; lo, hi = (m, hi) if rho_of(p, m) < rho else (lo, m)
    return (lo + hi) / 2


def vote(q, n):
    from math import comb
    return np.mean(sum(comb(n, k) * q**k * (1 - q)**(n - k) for k in range(n // 2 + 1, n + 1)))


if __name__ == "__main__":
    print(f"{'each right':>10}{'overlap':>9}{'1':>8}{'3':>8}{'5':>8}{'9':>8}{'25':>8}{'ceiling':>9}{'n=5 is worth':>14}")
    for p in (0.6, 0.75, 0.9):
        for rho in (0.0, 0.2, 0.4, 0.6, 0.8):
            q = cond(p, latent(p, rho)) if rho else np.full(1, p)
            ceil = np.mean(q > 0.5)
            print(f"{p:>10.0%}{rho:>9.1f}" + "".join(f"{vote(q, n):>8.1%}" for n in (1, 3, 5, 9, 25)) + f"{ceil:>9.1%}{5 / (1 + 4 * rho):>11.1f}   ")
