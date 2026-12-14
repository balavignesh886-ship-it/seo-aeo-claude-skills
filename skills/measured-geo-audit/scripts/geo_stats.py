#!/usr/bin/env python3
"""geo_stats.py - statistics for AI-visibility runs. Stdlib only.
cells = list of (hits, runs) per prompt in one prompt group."""
import math
import random

Z = 1.959963984540054


def wilson(x, n, z=Z):
    """95% Wilson interval for x hits in n runs; None means NOT MEASURED."""
    if n == 0:
        return None
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def rule_of_three(n):
    """One-sided 95% upper bound after zero hits in n runs (needs n >= 30)."""
    return 3.0 / n if n >= 30 else None


def newcombe_diff(x1, n1, x2, n2, z=Z):
    """95% interval for p1 - p2 (Newcombe hybrid score)."""
    if n1 == 0 or n2 == 0:
        return None
    l1, u1 = wilson(x1, n1, z)
    l2, u2 = wilson(x2, n2, z)
    p1, p2 = x1 / n1, x2 / n2
    d = p1 - p2
    return (d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2),
            d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2))


def fisher_two_sided(x1, n1, x2, n2):
    k, total = x1 + x2, n1 + n2

    def prob(a):
        return math.comb(n1, a) * math.comb(n2, k - a) / math.comb(total, k)

    observed = prob(x1)
    lo, hi = max(0, k - n2), min(k, n1)
    return min(1.0, sum(prob(a) for a in range(lo, hi + 1) if prob(a) <= observed * (1 + 1e-9)))


def two_prop_test(x1, n1, x2, n2):
    """z-test, or Fisher's exact test when any expected count is below 5."""
    if n1 == 0 or n2 == 0:
        return None
    p = (x1 + x2) / (n1 + n2)
    if min(n1 * p, n1 * (1 - p), n2 * p, n2 * (1 - p)) < 5:
        return {"method": "fisher", "p": fisher_two_sided(x1, n1, x2, n2)}
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    if se == 0:
        return {"method": "z", "z": 0.0, "p": 1.0}
    z = (x1 / n1 - x2 / n2) / se
    return {"method": "z", "z": z, "p": math.erfc(abs(z) / math.sqrt(2))}


def cluster_rate(cells, reps=5000, seed=7):
    """Group rate with a 95% cluster-bootstrap interval over prompts; None if under 10 prompts."""
    cells = [c for c in cells if c[1] > 0]
    if len(cells) < 10:
        return None
    rate = sum(h for h, _ in cells) / sum(r for _, r in cells)
    rng = random.Random(seed)
    draws = []
    for _ in range(reps):
        sample = [rng.choice(cells) for _ in cells]
        draws.append(sum(h for h, _ in sample) / sum(r for _, r in sample))
    draws.sort()
    return rate, draws[int(0.025 * reps)], draws[int(0.975 * reps) - 1]


def bh(pvals, q=0.05):
    """Benjamini-Hochberg: indices of tests that may alert."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    k = 0
    for rank, i in enumerate(order, 1):
        if pvals[i] <= q * rank / m:
            k = rank
    return {order[j] for j in range(k)}
