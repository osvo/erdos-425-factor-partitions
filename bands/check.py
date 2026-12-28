"""Finite tests of the simultaneous packing and the edge rule. Standard library."""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt
from random import Random
from windows import MAPS


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def vectors(capacities, q):
    """Implement Lemma 3 literally, with the smallest legal examples."""
    d, M = len(capacities), max(capacities)
    B = 1
    while (B + 1)**d <= q:
        B += 1
    D = M * (M.bit_length() - 1)
    assert B > D and prime(q)

    def encode(x):
        return sum(t * B**j for j, t in enumerate(x))

    def digit(h, m):
        v = 0
        for p in range(2, h + 1):
            if prime(p):
                while m % p == 0:
                    m //= p
                    v += MAPS[h][p - 1]
        return v

    phi = {m: encode(digit(h, m) for h in capacities)
           for m in range(1, M + 1)}
    assert len(set(phi.values())) == M
    sums = {}
    for a, b in combinations_with_replacement(phi, 2):
        value = (phi[a] + phi[b]) % q
        assert sums.setdefault(a * b, value) == value
    slots = {}
    for j, h in enumerate(capacities):
        residues = [[] for _ in range(h)]
        for x in product(range(D, B), repeat=d):
            residues[x[j] % h].append(encode(x))
        cells = max(residues, key=len)
        slots[h] = cells
        assert len(cells) * h >= (B - D)**d
        assert len({(y - phi[m]) % q for y in cells
                    for m in range(1, h + 1)}) == len(cells) * h
    return phi, slots


def graphs(capacities, q, seed, trials):
    phi, slots = vectors(capacities, q)
    rng = Random(seed)
    # Use small primes and all labels up to the smaller capacity.
    # The integer cutoff is set high enough for every such triple.
    vertices = [(s, y, h) for s in range(11) for h in [capacities[s % len(capacities)]]
                for y in slots[h][:16]]
    primes = []
    p = max(capacities) + 1
    while len(primes) < len(vertices) + 2:
        if prime(p):
            primes.append(p)
        p += 1
    pairs = []
    for i, j in combinations(range(len(vertices)), 2):
        s, _, a = vertices[i]
        t, _, b = vertices[j]
        if s != t:
            for m in range(1, min(a, b) + 1):
                pairs.append((i, j, m, (s*t + phi[m]) % q))
    best = checks = 0
    for _ in range(trials):
        shift = [rng.randrange(q) for s in range(11)]
        ys = [(y + shift[s]) % q for s, y, h in vertices]
        edges = {}
        numbers = primes[-2:]
        for i, j, m, target in pairs:
            if (ys[i] + ys[j]) % q == target:
                assert (i, j) not in edges
                edges[i, j] = m
                numbers.append(primes[i] * primes[j] * m)
        assert len(set(numbers)) == len(numbers)
        seen = set()
        for a, b in combinations(numbers, 2):
            assert a*b not in seen
            seen.add(a*b)
        checks += len(seen)
        best = max(best, len(edges))
    print("capacities", capacities, "q", q, "vertices", len(vertices),
          "expected edges", f"{len(pairs)}/{q}", "best", best,
          "products checked", checks)
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run Python without -O")
    jobs = [((1,), 23), ((1, 2), 113), ((2, 3), 103),
            ((2, 4), 223), ((4, 6), 503), ((1, 2, 3), 523)]
    total = sum(graphs(c, q, 425 + j, 24) for j, (c, q) in enumerate(jobs))
    print("PASS", len(jobs) * 24, "graphs", total, "pair products")
