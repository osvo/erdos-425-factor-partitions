"""Compare equal products with 2 by 2 by 2 subarrays. No external libraries."""
from collections import defaultdict
from itertools import combinations, product, count
from math import isqrt, prod


def primes():
    for i in count(2):
        if all(i % j for j in range(2, isqrt(i)+1)):
            yield i


def collisions(size):
    ranges = [range(n) for n in size]
    triples = list(product(*ranges))
    stream = primes()
    blocks = [{u: next(stream) for u in product(ranges[i], ranges[j])}
              for i, j in ((0, 1), (0, 2), (1, 2))]
    a = [blocks[0][i, j]*blocks[1][i, k]*blocks[2][j, k]
         for i, j, k in triples]
    assert len(a) == len(set(a))
    masks = set()
    raw = 0
    for t in range(1, 5):
        seen = defaultdict(list)
        for comb in combinations(range(len(triples)), t):
            key = prod(a[i] for i in comb)
            s = sum(1 << i for i in comb)
            for other in seen[key]:
                assert t == 4 and other & s == 0
                raw += 1
                masks.add(other | s)
            seen[key].append(s)
    boxes = set()
    for axes in product(*(combinations(axis, 2) for axis in ranges)):
        boxes.add(sum(1 << triples.index(e) for e in product(*axes)))
    assert boxes == masks and len(boxes) == raw
    print("x".join(map(str, size)), len(triples), raw, len(boxes), sep=",")


if __name__ == "__main__":
    print("shape,entries,product_equalities,boxes")
    for dimensions in ((2, 2, 3), (2, 3, 3), (3, 3, 3), (3, 3, 5),
                       (4, 4, 4)):
        collisions(dimensions)
