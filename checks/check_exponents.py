from fractions import Fraction as F

for k in range(2, 101):
    r = 2*k
    alpha = F(1,2) + F(1,2*r)
    beta = 1-alpha
    gamma = F(k+1,2*k+1)
    assert beta*(1+F(1,k)) == alpha-F(1,r*r)
    assert alpha-gamma == F(1,4*k*(2*k+1))
    assert (alpha-gamma)/gamma == F(1,4*k*(k+1))
    assert alpha-(F(1,2)+beta/r) == F(1,2*r*r)
    assert beta < gamma < alpha
print('PASS: exact rational exponent identities for r=4,6,...,200')
