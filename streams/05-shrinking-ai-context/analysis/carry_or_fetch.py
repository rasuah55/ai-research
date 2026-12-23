#!/usr/bin/env python3
"""Two small sums that go with context_cost.py (same prices).

1. Keep the whole record in the prompt, or fetch a small piece of it for each question?
   Kept text is re-read at the cached price. A fetched piece is new each time, so it pays the full input price.
2. What does an exact quote in a worker's report cost, against the lead opening the source itself to check?
"""
from context_cost import P


def keep_limit(m, fetched, questions=None):
    """Record size at which keeping costs the same as fetching `fetched` tokens per question.
    questions=None: the record is already cached and stays so. Else it is stored once and asked `questions` times."""
    if questions is None: return fetched * m.inp / m.read
    return questions * fetched * m.inp / (m.write + (questions - 1) * m.read)


def quote_cost(lead, worker, tokens, rereads):
    """$ for `tokens` extra tokens of quote: the worker writes them, the lead stores them once and carries them for `rereads` calls."""
    return tokens * (worker.out + lead.write + rereads * lead.read) / 1e6


def main():
    # check of the formula: total cost at the limit is equal on both sides
    for m in P.values():
        n, f = 20, 700; L = keep_limit(m, f, n)
        assert abs(L * m.write + (n - 1) * L * m.read - n * f * m.inp) < 1e-6 * n * f * m.inp
    print("Keep the record in the prompt as long as it is smaller than this (tokens), against fetching 700 or 3,000 per question")
    print(f"{'':28}{'warm, 700':>10}{'warm, 3000':>11}{'10 q, 3000':>11}{'50 q, 3000':>11}{'cold each time, 3000':>21}")
    for name, m in P.items():
        print(f"{name:28}{keep_limit(m,700):10,.0f}{keep_limit(m,3000):11,.0f}{keep_limit(m,3000,10):11,.0f}{keep_limit(m,3000,50):11,.0f}{3000*m.inp/m.write:21,.0f}")
    print("(extracting and storing facts costs extra and is left out, which favours fetching; Haiku above 100,000 tokens costs 5 times as much)")
    print("\nOne 60-token quote written by Haiku 5.5, stored by the lead and carried for 30 calls, against the lead opening a 10,000-token source")
    h = P["Haiku 5.5"]
    for name in ("Fable 5.2", "Opus 5.6", "Sonnet 5.6"):
        m = P[name]; q = quote_cost(m, h, 60, 30); s = 10_000 * (m.write + 30 * m.read) / 1e6
        print(f"{name:28}quote ${q:.5f}   open source ${s:.4f}   the quote pays if it saves one opening in {s/q:.0f}")


if __name__ == "__main__": main()
