"""Independent floating-point quadrature of the seven candidate windows.

Reads only the exact input constants in windows.py.  It does not
use the area/log/integral routines of the certificate.  This is a numerical
cross-check, not a replacement for outward-rounded rational arithmetic.
"""
import math

from scipy.integrate import quad

from windows import B, D, Z, CUT, SLOTS


def qint(fun, left, right, breaks=()):
    pts = sorted({left, right, *(x for x in breaks if left < x < right)})
    return sum(quad(fun, x, y, epsabs=1e-12, epsrel=1e-12)[0]
               for x, y in zip(pts, pts[1:]))


def square_below(a, b, m):
    # For each x, the allowed y interval is (a,min(b,1/(mx))].
    return qint(lambda x: max(0.0, min(b, 1/(m*x))-a),
                a, b, (1/(m*b), 1/(m*a)))


def rectangle_below(a, b, c, d, m):
    return qint(lambda x: max(0.0, min(d, 1/(m*x))-c),
                a, b, (1/(m*d), 1/(m*c)))


def continuous_lower_square(a, ends, capacities):
    # Symmetry: integrate over a<y<x with k(x) fixed on each strip.
    area = 0.0
    for left, right, k in zip(ends, ends[1:], capacities):
        def inner(x):
            threshold = 1/(k*x)
            constant = k*max(0.0, min(x, threshold)-a)
            hyperbola = math.log(x/max(a, threshold))/x if x > max(a, threshold) else 0.0
            return constant + hyperbola
        area += 2*qint(inner, left, right,
                       (1/math.sqrt(k), 1/(k*a)))
    return area


def run():
    for row in SLOTS.values():
        for k, _ in row:
            p = k+1
            assert p % 2 and all(p % divisor for divisor in
                                 range(3, math.isqrt(p)+1, 2)), p
    print("all 12 capacity-plus-one integers pass direct trial division")
    total = 0.0
    for i in range(len(B)):
        if i == 0:
            a, d, z = map(float, (B[0], D[0], Z[0]))
            limits = [min(d, z/m) for m in range(1, 10)]
            area = sum(square_below(a, u, m) for m, u in enumerate(limits, 1))
            weight = sum(u-a for u in limits)
            correction = 0.0
            exact_low = None
            lower_bound = None
        else:
            a, b, c, d, z = map(float, (B[i], B[i-1], D[i-1], D[i], Z[i]))
            ends = [a, *map(float, CUT.get(i, ())), b]
            capacities = [k for k, _ in SLOTS[i]]
            envelope = continuous_lower_square(a, ends, capacities)
            maximum = capacities[0]
            correction = (b-a)**2 - square_below(a, b, maximum)
            lower_bound = envelope-correction
            area = lower_bound
            weight = sum(k*(right-left) for left, right, k in
                         zip(ends, ends[1:], capacities))
            for m in range(1, 19):
                u = min(d, z/m)
                if u > c:
                    area += 2*rectangle_below(a, b, c, u, m)
                    weight += u-c
            exact_low = None
            if i == 1:
                # Direct finite-label enumeration in this affordable row.
                exact_low = 0.0
                for m in range(1, maximum+1):
                    last = max(right for right, k in zip(ends[1:], capacities)
                               if k >= m)
                    exact_low += square_below(a, last, m)
        coefficient = math.sqrt(2)*area/math.sqrt(weight)
        total += coefficient
        print(f"{i} area_bound={area:.15g} weight={weight:.15g} "
              f"coefficient={coefficient:.12f} total={total:.12f} "
              f"floor_allowance={correction:.9g} "
              f"lower_bound={lower_bound if lower_bound is not None else '-'} "
              f"exact_low={exact_low if exact_low is not None else '-'}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run Python without -O")
    run()
