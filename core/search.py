"""Search aid. Only certify.py evaluates the published inequality."""
import numpy as np
from math import log,sqrt,exp
from pathlib import Path

def solve(d=40,cut=348,N=935,H0=3):
    h=log(1+1/d)
    ii=np.arange(-H0,N); w=np.exp(-h*ii)
    dx=w/(1+d)
    def F(j):
        z=exp(-h*j)
        v=np.arange(1,int(1/z)+1,dtype=float)
        return np.sum((-np.log(v*z)-1)/v+z)
    vals=np.array([F(j) for j in range(cut+2)])
    A=np.full(2*N+1+2*H0,h*h)
    A[:cut]=np.diff(vals,2)
    A[-2*H0-1:]=0; A[-1]=vals[1]; D=np.cumsum(A[ii-H0-1])
    u=(ii+.5)*h
    f=np.sqrt((.05+2*np.maximum(0,u))*np.exp(u))
    W=A[ii[:,None]+ii[None,:]]
    # Update each positive weight by damped Newton steps with the others frozen.
    # Solve the diagonal derivative at the same value as the coordinate.
    np.fill_diagonal(W,0.)
    D+=.25*A[2*ii]
    def solve1(f):
        a=f.copy()
        for k in range(5):
            H=1/(a[:,None]+f[None,:])
            G=W*H**2
            err=dx-(G.sum(axis=1)+D/a**2)
            der=2*((G*H).sum(axis=1)+D/a**3)
            a=np.maximum(.00001,np.maximum(a*.6,a-err/der))
        return a
    for it in range(35):
        g=solve1(f)
        change=np.max(abs(g/f-1))
        f=.35*f+.65*g
        if change<1.e-10: break
    f=np.rint(f*1e5)/1e5
    T=round(sqrt((N*h+1.5)*exp(N*h)))
    I=dx@f+3*T*exp(-N*h)
    J=(W/(f[:,None]+f[None,:])).sum()/2+D@(1/f)+3*(N*h+1.5)/T
    print(d,cut,N,T,I,J,sqrt(8*I*J),sqrt(2)*(I+J),it,change, f[:H0+2])
    p = Path(__file__).with_name('weights.txt')
    candidate = [round(a*1e5) for a in f]
    original = [int(v) for v in p.read_text(encoding='ascii').split()]
    print('Entries differing from the stored certificate:', sum(x != y for x,y in zip(original, candidate)))
    print('Maximum absolute difference in integer units:', max(abs(x-y) for x,y in zip(original,candidate)))
if __name__=='__main__':
    solve()
