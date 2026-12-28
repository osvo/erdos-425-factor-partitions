"""Independent high-precision numerical cross-check of core425/certify.py.

This is a diagnostic calculation, not a directed-rounding certificate.
It uses Decimal logarithms and cumulative sums rather than the source's
integer atanh enclosures and per-j summation.
"""

from decimal import Decimal, localcontext
from pathlib import Path
import runpy


def main():
    with localcontext() as ctx:
        ctx.prec = 60
        base = Path(__file__).resolve().parent
        weights = [int(x) for x in (base / "weights.txt").read_text().split()]
        D, H, N, K, P, T = 40, 3, 935, 348, 100000, 511405
        Q = 10**22
        assert len(weights) == H + N and all(x > 0 for x in weights)
        b = Decimal(D + 1) / D
        h = b.ln()
        delta = b ** (-N)
        max_m = (D + 1) ** (K + 1) // D ** (K + 1)
        harmonic = [Decimal(0)]
        log_harmonic = [Decimal(0)]
        for m in range(1, max_m + 1):
            harmonic.append(harmonic[-1] + Decimal(1) / m)
            log_harmonic.append(log_harmonic[-1] + Decimal(m).ln() / m)

        # F(t) = (t-1) H_floor(exp(t)) - sum(log(m)/m)
        #        + floor(exp(t))*exp(-t).  The cumulative tables make this
        # independent of the summand-by-summand rounding in certify.py.
        F = []
        for j in range(K + 2):
            M = (D + 1) ** j // D ** j
            F.append((j * h - 1) * harmonic[M] - log_harmonic[M] + Decimal(M) * b ** (-j))
        A = {-1: F[1]}
        for s in range(K):
            A[s] = F[s + 2] - 2 * F[s + 1] + F[s]
            assert A[s] >= 0, s
        for s in range(K, 2 * N):
            A[s] = h * h

        source = runpy.run_path(str(base / "certify.py"))
        log_unit = source["log_unit"]
        checked_logs = 0
        for m in range(1, max_m + 1):
            two_power = 1 << (m.bit_length() - 1)
            lower, upper = log_unit(m, two_power)
            exact = (Decimal(m) / two_power).ln() * Q
            assert Decimal(lower) <= exact <= Decimal(upper), m
            checked_logs += 1
        for numerator, denominator in ((41, 40), (2, 1)):
            lower, upper = log_unit(numerator, denominator)
            exact = (Decimal(numerator) / denominator).ln() * Q
            assert Decimal(lower) <= exact <= Decimal(upper)
            checked_logs += 1
        source_A, _, _ = source["mass_bounds"]()
        for s in range(-1, 2 * N):
            assert A[s] * Q <= source_A[s], s

        I = 3 * T * delta
        J = 3 * (N * h + Decimal(3) / 2) / T
        for i in range(-H, N):
            wi = Decimal(weights[i + H])
            I += wi / P * b ** (-i) / (D + 1)
            J += P * sum((A[s] for s in range(-1, i - H)), Decimal(0)) / wi
            for j in range(-H, i + 1):
                J += P * A.get(i + j, Decimal(0)) / ((1 + (i == j)) * (wi + weights[j + H]))

        cert_I = Decimal(31041166784561858717173) / Q
        cert_J = Decimal(31041174902494630047075) / Q
        assert I <= cert_I and J <= cert_J
        print("M_max =", max_m, "bins =", len(weights))
        print("checked log intervals =", checked_logs, "mass upper bounds =", 2 * N + 1)
        print("I_check =", I)
        print("J_check =", J)
        print("I_slack =", cert_I - I)
        print("J_slack =", cert_J - J)
        print("sqrt(8 I_check J_check) =", (8 * I * J).sqrt())
        print("certified 8.78 gap =", Decimal("8.78") - (8 * cert_I * cert_J).sqrt())


if __name__ == "__main__":
    main()
