"""Check the two-slope formula directly, also checking the claimed output pairing."""
from itertools import combinations


def words(p, d, s, t):
    assert p > 3 and d >= 4 and s != t
    half = pow(2, -1, p)
    delta = t-s
    a0 = (-s-delta*half**2) % p
    b0 = (a0-delta*half) % p
    gap = (b0*(b0+t)**2-a0*(a0+s)**2)*half % p
    a, b = (-t+gap*half) % p, (-t-gap*half) % p
    rows = [([0]*4, [s, t, t, s]),
            ([a0, a0, b0, b0], [a0+s, a0+s, b0+t, b0+t]),
            ([a, a+delta, b, b+delta], [a+t, a+t, b+t, b+t])]
    while len(rows) < d:
        x, y = rows[-1]
        c = (x[0]*y[0]**2-x[2]*y[2]**2)*half % p
        h = 0 if len(rows) == d-1 else s
        rows.append(([0, 0, c, c], [h, h, c+h, c+h]))
    return [[tuple(row[k][i] % p for row in rows) for i in range(4)]
            for k in (0, 1)]


def verify(p, d, s, t):
    xs, ys = words(p, d, s, t)

    def edge(i, j):
        x, y = xs[i], ys[j]
        assert x[-1] == y[-1]
        assert all((v-u) % p in {s, t} for u, v in zip(x[:-1], y[:-1]))
        z = tuple((x[h]+y[h]+(x[h-1]*y[h-1]**2 if h else 0)) % p
                  for h in range(d))
        return x, y, z

    first = [edge(i, i) for i in range(4)]
    second = [edge(i, i ^ 1) for i in range(4)]
    assert len(set(first + second)) == 8
    assert all(first[i][2] == second[i ^ 2][2] for i in range(4))
    for j in range(3):
        assert sorted(e[j] for e in first) == sorted(e[j] for e in second)
    assert all(sum(a == b for a, b in zip(e, f)) <= 1
               for e, f in combinations(first+second, 2))


if __name__ == "__main__":
    print("p,d,verified_pairs")
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for d in (4, 5, 6):
            pairs = list(combinations(range(p), 2))
            for s, t in pairs:
                verify(p, d, s, t)
            print(p, d, len(pairs), sep=",")
