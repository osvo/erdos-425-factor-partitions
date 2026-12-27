"""Check walks in all passing subsets of three small Latin tables."""
from collections import defaultdict
from itertools import combinations, permutations
from math import prod

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def value(e, q):
    return prod(PRIMES[i*q+x] for i, x in enumerate(e))


def exclusion_table(table, q, limit):
    n = len(table)
    bad = bytearray(1 << n)
    values = [value(e, q) for e in table]
    assert len(set(values)) == n
    # First mark supports of disjoint equal-product subsets.
    for t in range(1, min(limit, n//2) + 1):
        products = defaultdict(list)
        for choice in combinations(range(n), t):
            a = prod(values[i] for i in choice)
            bits = sum(1 << i for i in choice)
            for previous in products[a]:
                if not previous & bits:
                    bad[previous | bits] = 1
            products[a].append(bits)
    for i in range(n):  # propagate to all supersets
        step = 1 << i
        for start in range(0, 1 << n, 2*step):
            for j in range(start, start+step):
                if bad[j]:
                    bad[j + step] = 1
    return bad


def network(selected, crossed):
    adj = defaultdict(list)
    edges = set()
    for i, j in permutations(range(len(selected)), 2):
        x, y, z = selected[i]
        xx, yy, zz = selected[j]
        if y != yy:
            continue
        assert x != xx and z != zz
        a, b = ((0, x, zz), (1, xx, z)) if crossed else (
            (0, x, xx), (1, z, zz))
        assert (a, b) not in edges
        edges.add((a, b))
        adj[a].append((b, i, j))
        adj[b].append((a, i, j))
    for incident in adj.values():
        ids = [i for _, i, j in incident] + [j for _, i, j in incident]
        assert len(ids) == len(set(ids))
    return adj


def count_walks(selected, crossed, k, q):
    graph = network(selected, crossed)
    seen, rivals, total = defaultdict(list), 0, 0
    nums = [value(e, q) for e in selected]

    def extend(start, v, seq):
        nonlocal rivals, total
        if len(seq) == 2*k:
            total += 1
            top = prod(nums[seq[2*t + (t % 2)]] for t in range(k))
            bot = prod(nums[seq[2*t + 1 - (t % 2)]] for t in range(k))
            for other, num, den in seen[start, v]:
                assert num*bot == den*top
                # A common slot coloring can keep two walks iff all
                # original labels occurring on both have matching slots.
                assert any(u in other and other[pos] != u
                           for pos, u in enumerate(seq))
                rivals += 1
            seen[start, v].append((seq, top, bot))
            return
        for w, i, j in graph[v]:
            if i not in seq and j not in seq:
                extend(start, w, seq + (i, j))

    for v in graph:
        if v[0] == 0:
            extend(v, v, ())
    return total, rivals


def table_cases(q, xor, k):
    table = [(x, y, x ^ y if xor else (x+y) % q)
             for x in range(q) for y in range(q)]
    bad = exclusion_table(table, q, 2*k)
    good, maximum = 0, 0
    totals = [0]*4
    for mask, excluded in enumerate(bad):
        if excluded:
            continue
        good += 1
        maximum = max(maximum, mask.bit_count())
        if mask.bit_count() < 2*k:
            continue
        selected = [e for i, e in enumerate(table) if (mask >> i) & 1]
        for j in range(2):
            walks, rivals = count_walks(selected, j == 1, k, q)
            totals[2*j] += walks
            totals[2*j+1] += rivals
    print("xor" if xor else "addition", q, k, good, maximum, *totals,
          sep=",", flush=True)


if __name__ == "__main__":
    print("law,q,k,eligible,max_size,pair_walks,pair_rivals,cross_walks,cross_rivals")
    for q, xor in ((3, False), (4, False), (4, True)):
        for k in (2, 3, 4):
            table_cases(q, xor, k)
