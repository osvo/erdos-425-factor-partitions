"""Upper certificate for Erdős 425(i). Standard Python 3, integer arithmetic."""
from pathlib import Path

Q = 10**22      # every scaled integer stands for its value divided by Q
P = 10**5       # denominator of the step heights
D, K, N, H, T = 40, 348, 935, 3, 511405
WEIGHTS = Path(__file__).with_name("weights.txt")


def ceildiv(a, b):
    assert b > 0
    return -((-a)//b)


def log_unit(a, b):
    """Interval for Q log(a/b), 1 <= a/b <= 2, by 24 positive terms."""
    assert b <= a <= 2*b
    u, v = a-b, a+b
    p, q = u, v
    lo = hi = 0
    for j in range(1, 48, 2):
        lo += (2*Q*p)//(j*q)
        hi += ceildiv(2*Q*p, j*q)
        p, q = p*u*u, q*v*v
    # Now p/q=t^49, t=u/v. Bound the remaining denominators below by 49.
    return lo, hi + ceildiv(2*Q*p*v*v, 49*q*(v*v-u*u))


def mass_bounds():
    """Return upper bounds on Q times the masses for pairs of bins."""
    loh, hih = log_unit(D+1, D)
    lo2, hi2 = log_unit(2, 1)
    # F_j = sum_{m<=b^j} ((j log b - log m - 1)/m + b^(-j)).
    # Cache all logarithms and enclose each summand by directed rounding.
    logs = [(0, 0)]
    F = []
    for j in range(K+2):
        num, den = D**j, (D+1)**j
        M = den//num
        while len(logs) <= M:
            m = len(logs)
            k = m.bit_length()-1
            a, b = log_unit(m, 1 << k)
            logs.append((a+k*lo2, b+k*hi2))
        lo = (Q*M*num)//den
        hi = ceildiv(Q*M*num, den)
        for m in range(1, M+1):
            lm, um = logs[m]
            lo += (j*loh-um-Q)//m
            hi += ceildiv(j*hih-lm-Q, m)
        assert lo <= hi
        F.append((lo, hi))
    square = ceildiv(hih*hih, Q)
    A = {-1: F[1][1]}
    for s in range(K):
        A[s] = F[s+2][1] - 2*F[s+1][0] + F[s][1]
        assert 0 <= A[s]
    for s in range(K, 2*N):
        A[s] = square
    # A_s vanishes identically for s <= -2.
    return A, hih, len(logs)-1


def certify(path=WEIGHTS):
    weights = [int(w) for w in path.read_text(encoding="ascii").split()]
    assert len(weights) == N+H and min(weights) > 0
    w = dict(zip(range(-H, N), weights))
    A, h, log_count = mass_bounds()
    # I is the integral of the step function plus its power-law tail.
    I = ceildiv(Q*3*T*D**N, (D+1)**N)
    # J is the integral over x<y, with the small-x tail counted first.
    J = ceildiv(3*(2*N*h+3*Q), 2*T)
    pairs = 0
    for i in range(-H, N):
        # Width of bin i is (D/(D+1))^i / (D+1).
        a, b = (D**i, (D+1)**i) if i >= 0 else ((D+1)**(-i), D**(-i))
        I += ceildiv(Q*w[i]*a, P*b*(D+1))
        # Larger y outside the support has j < -H, hence s <= i-H-1.
        J += ceildiv(P*sum(A[s] for s in range(-1, i-H)), w[i])
        for j in range(-H, i+1):
            # On the diagonal half of the square is used.
            J += ceildiv(P*A.get(i+j, 0), (1+(i == j))*(w[i]+w[j]))
            pairs += 1
    print("bins", len(w), "bin pairs", pairs, "integer logs", log_count)
    print("scale", Q)
    print("upper I", I)
    print("upper J", J)
    # The prime normalization multiplies the graph bound by 2^(3/2).
    gap = 439**2*Q*Q - 8*50**2*I*J
    print("439^2 Q^2 - 8*50^2 I J =", gap)
    if gap <= 0:
        raise ValueError("bound not certified")
    print("PASS: sqrt(8 I J) / Q < 439/50")
    return I, J


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("use Python without -O")
    certify()
