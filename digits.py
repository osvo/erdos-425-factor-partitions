"""Count boxes in the digit construction of arXiv:2611.05261v2, Section 2."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
import json
import sys


def edges(p, d, slopes):
    for x in product(range(p), repeat=d):
        for a in product(slopes, repeat=d-1):
            y = tuple((u+v) % p for u, v in zip(x, a + (0,)))
            carry = (0,) + tuple(x[j]*y[j]**2 for j in range(d-1))
            z = tuple((u+v+w) % p for u, v, w in zip(x, y, carry))
            yield x, y, z


def parity_cube(cells, layers, rows, cols):
    sides = [[], []]
    for i, j, k in product((0, 1), repeat=3):
        sides[(i+j+k) % 2].append(cells[rows[i], cols[j], layers[k]])
    left, right = sides
    assert len(set(left + right)) == 8
    for j in range(3):
        assert Counter(e[j] for e in left) == Counter(e[j] for e in right)
    return dict(left=left, right=right)


def analyze(p, d, slopes):
    split = (d+1)//2
    rows, cells = defaultdict(lambda: defaultdict(set)), {}
    for x, y, z in edges(p, d, slopes):
        a, b = z[:split], z[split:]
        state = (x[split-1]*y[split-1]**2) % p
        c = (x[:split], y[split:], state)
        assert (a, b, c) not in cells
        cells[a, b, c] = (x, y, z)
        rows[c][a].add(b)
    n, s = p**d, len(slopes)
    assert len(cells) == n*s**(d-1)
    assert sum(len(row) for row in rows.values()) <= n*s**split
    assert len(rows) <= n*p
    first, freq, witness = {}, Counter(), None
    for c, link in rows.items():
        by_col = {}
        for a, neighbors in link.items():
            assert len({cells[a, b, c][1] for b in neighbors}) == 1
            for b in neighbors:
                x, _, z = cells[a, b, c]
                assert z == a+b
                assert by_col.setdefault(b, x) == x
        assert len(by_col) <= s**(d-split-1)
        for a1, a2 in combinations(sorted(link), 2):
            for b1, b2 in combinations(sorted(link[a1] & link[a2]), 2):
                key = (a1, a2, b1, b2)
                if key in first and witness is None:
                    witness = parity_cube(cells, (first[key], c), key[:2], key[2:])
                first.setdefault(key, c)
                freq[key] += 1
    boxes = sum(comb(t, 2) for t in freq.values())
    assert bool(boxes) == bool(witness)
    return [p, d, s, len(cells), len(rows), sum(freq.values()), len(freq), boxes], witness


if __name__ == "__main__":
    show = "--example" in sys.argv
    if not show:
        print("p,d,s,edges,layers,rectangles,signatures,boxes")
    for case in ((5, 2, (0, 1)), (5, 3, (0, 1)), (5, 4, (0, 1)),
                 (5, 5, (0, 1)), (5, 4, (0, 1, 2)),
                 (7, 4, (0, 1)), (7, 4, (0, 1, 3))):
        data, sample = analyze(*case)
        if show and sample:
            print(json.dumps(dict(p=case[0], d=case[1], slopes=case[2],
                                  **sample), indent=2))
            break
        if not show:
            print(*data, sep=",", flush=True)
