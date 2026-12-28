"""Small independent combinatorial controls. No asymptotic inference."""
from itertools import combinations, product
from collections import Counter

def test_labels():
    # m=4 allows an unequal factorization 1*4=2*2.
    vertices = [7,11,13,17]
    edges = list(combinations(vertices, 2))
    cycles = [(7,11,13,17), (7,11,17,13), (7,13,11,17)]
    totals = Counter()
    for labels in product(range(5), repeat=6):
        graph = dict(zip(edges, labels))
        numbers = [u*v*m for (u,v),m in graph.items() if m] + [19,23]
        prods = [a*b for a,b in combinations(numbers,2)]
        distinct = len(prods)==len(set(prods))
        balanced = ordinary = False
        for a,b,c,d in cycles:
            vals = [graph[tuple(sorted(e))] for e in ((a,b),(b,c),(c,d),(d,a))]
            if all(vals):
                ordinary = True
                balanced |= vals[0]*vals[2] == vals[1]*vals[3]
        assert distinct != balanced
        totals[(distinct,ordinary)] += 1
        if distinct:
            # Check all nonempty choices of a set of left vertices.
            for mask in range(1,16):
                left = [v for i,v in enumerate(vertices) if mask>>i & 1]
                deg = Counter()
                for (u,v),m in graph.items():
                    if m:
                        if u in left:
                            deg[v,m] += 1
                        if v in left:
                            deg[u,m] += 1
                assert sum(d*(d-1) for d in deg.values()) <= len(left)*(len(left)-1)
    print("label tests", sum(totals.values()), dict(sorted(totals.items())))


def test_shift():
    # The common shift is sampled on a complete grid for each denominator.
    count = 0
    for d in range(2,41):
        for a in range(1,d):
            copies = []
            for b in range(d):
                s = [(a*i+b)//d for i in range(41)]
                keep = [j for j in range(1,41) if s[j]>s[j-1]]
                assert all(s[u]<s[v] for u,v in zip(keep,keep[1:]))
                assert all(d*s[j]<a*j+d for j in keep)
                copies.append(set(keep))
            counts = [sum(j in t for t in copies) for j in range(1,41)]
            assert counts==[a]*40
            for i,j in combinations(range(1,41),2):
                assert sum(i in t and j in t for t in copies)>=2*a-d
                count += 1
    print("joint retention inequalities", count)


def test_crossing():
    # Scaled experiments only. They need 1<b<z<b^2 and (z/b)^3>b^2.
    count = 0
    for b,z in [(18,144),(32,512),(60,1200)]:
        assert b<z<b*b and z**3>b**5
        primes = [p for p in range(2,b) if all(p%d for d in range(2,p))]
        def rec(seq, value):
            nonlocal count
            if value >= b:
                if value >= z:
                    count += 1
                    assert len(seq)==2 and seq[-1]*b >= z
                return
            for p in primes:
                if not seq or p<=seq[-1]:
                    rec(seq+(p,), value*p)
        rec((),1)
    print("factor crossings", count)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("run without -O")
    test_labels()
    test_shift()
    test_crossing()
