"""Exact lower-bound certificate. Run with Python 3, no dependencies."""
from fractions import Fraction as F
from math import isqrt
from windows import B, D, Z, CUT, SLOTS, MAPS

SCALE = 10**22
OUTPUT = 10**8


def check_maps():
    checked = 0
    assert len(MAPS) == 19
    for k in range(1,19):
        r = MAPS[k]
        assert sorted(r) == list(range(k))
        for a in range(1,k+1):
            for b in range(1,k//a+1):
                assert r[a*b-1] == (r[a-1]+r[b-1]) % k
                checked += 1
    print("small capacity identities",checked)


def check_prime(k, witness):
    p = k+1
    assert k >= 2 and k % 2 == 0
    if witness == 0:
        assert p < 10**7 and all(p % a for a in range(2,isqrt(p)+1))
    else:
        # Every prime divisor of p is 1 mod 2^v_2(k).
        power = k & -k
        assert pow(witness, k//2, p) == p-1 and power*power > p


def rounded(lo, hi):
    return F((lo*SCALE)//1, SCALE), F(-((-hi*SCALE)//1), SCALE)


def log_small(r):
    assert 1 <= r <= 2
    t = (r-1)/(r+1)
    low = sum(2*t**j/j for j in range(1,48,2))
    return rounded(low,low+2*t**49/(49*(1-t*t)))


LOG_TWO = log_small(F(2))


def logs(r):
    assert isinstance(r,F) and r>=1
    n = 0
    while r>=2:
        r /= 2
        n += 1
    l,h = log_small(r)
    return l+n*LOG_TWO[0], h+n*LOG_TWO[1]


def rect(a,b,c,d,m):
    """Area of xy<=1/m in (a,b] x (c,d], rounded down."""
    assert 0<a<=b and 0<c<=d
    u = F(1,m)
    result = (b-a)*max(0,min(d,u/b)-c)
    l,h = max(c,u/b), min(d,u/a)
    if h>l:
        result += u*logs(h/l)[0]-a*(h-l)
    return result


def integrate(k,a,b):
    """Enclose the integral of min(k,1/(xy)) on (a,b]^2."""
    assert 0<a<=b
    if k*b*b<=1:
        w = k*(b-a)**2
        return w,w
    p,q = logs(b/a)
    if k*a*a>=1:
        return p*p,q*q
    if k*a*b<=1:
        z = k*b*b
        l,h = logs(z)
        w = k*(b-a)**2-z+1
        return w+l+l*l/2,w+h+h*h/2
    z = k*a*a
    l,h = logs(1/z)
    return p*p-h*h/2+l-1+z,q*q-l*l/2+h-1+z


def top():
    a,d,z = B[0],D[0],Z[0]
    assert z>=d and z/9>a>0
    area = weight = F(0)
    for m in range(1,10):
        u = min(d,z/m)
        area += rect(a,u,a,u,m)
        weight += u-a
    return area,weight

def later(i):
    a,b,c,d,z = B[i],B[i-1],D[i-1],D[i],Z[i]
    assert 0 < a < b < 1 <= c < d <= z
    ends = (a,)+CUT.get(i,())+(b,)
    slots = SLOTS[i]
    assert len(ends)==len(slots)+1
    area = weight = F(0)
    maximum = slots[0][0]
    prev = maximum
    for (l,h),(k,t) in zip(zip(ends,ends[1:]),slots):
        assert l < h and 18 <= k <= prev
        check_prime(k,t)
        area += integrate(k,a,h)[0] - integrate(k,a,l)[1]
        weight += (h-l)*k
        prev = k
    # Any loss from the floor occurs only where maximum*x*y>1.
    area -= (b-a)**2-rect(a,b,a,b,maximum)
    for m in range(1,19):
        u = min(d,z/m)
        if u>c:
            area += 2*rect(a,b,c,u,m)
            weight += u-c
    return area,weight


def fixed(x):
    return str(x//OUTPUT)+"."+str(x%OUTPUT).zfill(8)


def certify():
    check_maps()
    assert len(B)==len(D)==len(Z)==7
    expected = (289193613,112270397,32345795,8828932,2383352,636345,157845)
    total = 0
    for i in range(7):
        area,weight = later(i) if i else top()
        assert area>0 and weight>0
        value = 2*OUTPUT**2*area**2/weight
        lower = isqrt(value.numerator//value.denominator)
        assert lower**2*weight<=2*OUTPUT**2*area**2
        assert lower == expected[i], (i, lower, expected[i])
        total += lower
        print(i, fixed(lower), fixed(total))
    assert total == 445816279
    if total*500 <= 2229*OUTPUT:
        raise ValueError("insufficient lower sum")
    print("PASS: lower bound strictly above 2229/500")
    return total


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("run Python without -O")
    certify()
