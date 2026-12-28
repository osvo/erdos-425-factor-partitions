"""Floating-point search for nearby seven-window parameters.

Use NumPy and SciPy. The lower part of each outer window uses a continuous
profile as a search surrogate. This script does not certify a bound.
"""
from math import exp, log, sqrt
import numpy as np
from scipy.optimize import minimize


def rectangle(a, b, c, d, m):
    w = 1 / m
    total = max(0, min(d, w / b) - c) * (b - a)
    lo, hi = max(c, w / b), min(d, w / a)
    if hi > lo:
        total += w * log(hi / lo) - a * (hi - lo)
    return total


def central(a, d, z):
    area = weight = 0
    for m in range(1, 10):
        u = min(d, z / m)
        if u <= a:
            break
        area += rectangle(a, u, a, u, m)
        weight += u - a
    return sqrt(2 / weight) * area


def square(h, a, b):
    if h * b * b <= 1:
        return h * (b - a)**2
    if h * a * a >= 1:
        return log(b / a)**2
    if h * a * b <= 1:
        z = h * b * b
        return h * (b - a)**2 - z + 1 + log(z) + 0.5 * log(z)**2
    z = h * a * a
    return log(b / a)**2 - 0.5 * log(z)**2 - log(z) - 1 + z


def lower(alpha, z, theta):
    # x in (alpha,1]; relaxed capacity z / max(x,theta).
    weight = z * (1 - alpha / theta + log(1 / theta))
    area = square(z / theta, alpha, theta)
    if alpha >= 1 / z:
        area += 2 * log(1 / alpha) * log(1 / theta) - log(theta)**2
    else:
        t = min(1, max(theta, 1 / z))
        area += 2 * z * ((t - theta) - alpha * log(t / theta))
        area += (2 * (1 - alpha * z) + log(t * z) + log(z)) * log(1 / t)
    return area, weight


def objective(p, trace=False):
    b, c = exp(-p[0]), exp(p[1])
    z = exp(p[2]) * c
    total = central(b, c, z)
    if trace:
        print(f"central B={b:.8g} D={c:.8g} Z={z:.8g} sum={total:.9f}")
    for x, y, h, f in p[3:].reshape(-1, 4):
        # Normalize the lower endpoints by 1/b and upper ones by b.
        alpha, theta = exp(-x), exp(-x * f)
        C = c * b
        D = C * exp(y)
        Z = D * exp(h)
        area, weight = lower(alpha, Z, theta)
        for m in range(1, 19):
            r = min(D, Z / m)
            if r <= C:
                break
            area += 2 * rectangle(alpha, 1, C, r, m)
            weight += r - C
        total += sqrt(2 * b / weight) * area
        c, z, b = D / b, Z / b, b * alpha
        if trace:
            print(f"outer   B={b:.8g} D={c:.8g} Z={z:.8g} theta={theta:.6g} sum={total:.9f}")
    return -total


if __name__ == "__main__":
    start = np.r_[3.1, 1.33, .35, np.tile([2.4, 2.4, .22, .25], 6)]
    bounds = [(.5, 6), (.1, 4), (0, 2)] + [(.2, 7), (.2, 6), (0, 1.4), (0, 1)] * 6
    result = minimize(objective, start, method="L-BFGS-B", bounds=bounds,
                      options={"maxiter": 500, "maxfun": 70000, "ftol": 2e-14, "gtol": 1e-9})
    print(result.message)
    objective(result.x, True)
    print("Exploratory only. Use certify.py for the fixed rational data.")
