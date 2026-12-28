"""Run with python audit.py. Numerical and finite checks of the paper.
Decimal slice integration is independent of the square-case formulas.
"""
import sys, re, itertools, random, hashlib
from pathlib import Path
from decimal import Decimal as D, localcontext
sys.dont_write_bytecode = True
SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
import windows as w
import certify as c

def dec(x):
    if hasattr(x, 'numerator'):
        return D(x.numerator)/D(x.denominator)
    return D(x)

def square_slice(h,a,b):
    """Integrate in y, then x, splitting where the horizontal slice changes."""
    h,a,b = dec(h),dec(a),dec(b)
    if a == b: return D(0)
    cuts = sorted(set([a,b]+[x for x in [1/(h*b),1/(h*a)] if a<x<b]))
    ans = D(0)
    for l,r in zip(cuts,cuts[1:]):
        x = (l+r)/2
        if h*x*b <= 1:
            ans += h*(b-a)*(r-l)
        elif h*x*a >= 1:
            ans += (b/a).ln()*(r/l).ln()
        else:
            def ant(t): return t.ln()+(b*h*t).ln()**2/2-h*a*t
            ans += ant(r)-ant(l)
    return ans

def rectangle_slice(a,b,c_,d,m):
    a,b,c_,d,m = map(dec,(a,b,c_,d,m))
    cuts = sorted(set([a,b]+[x for x in [1/(m*d),1/(m*c_)] if a<x<b]))
    ans = D(0)
    for l,r in zip(cuts,cuts[1:]):
        x=(l+r)/2
        if m*x*d<=1: ans+=(d-c_)*(r-l)
        elif m*x*c_>=1: pass
        else: ans+=(r/l).ln()/m-c_*(r-l)
    return ans

def prime64(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    s,d=0,n-1
    while d%2==0: s,d=s+1,d//2
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0: continue
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True

def test_packing(K,q):
    M=max(K); d=len(K); bound=M*(M.bit_length()-1)
    B=1
    while (B+1)**d<=q: B+=1
    assert B>bound and prime64(q)
    primes=[p for p in range(2,M+1) if prime64(p)]
    def vector(m):
        result=[]
        for h in K:
            val=0
            for p in primes:
                if p>h: continue
                n=m
                while n%p==0:
                    val+=w.MAPS[h][p-1]; n//=p
            result.append(val)
        return tuple(result)
    V={m:vector(m) for m in range(1,M+1)}
    enc=lambda x:sum(t*B**j for j,t in enumerate(x))
    phi={m:enc(v)%q for m,v in V.items()}
    assert len(set(phi.values()))==M
    products={}
    for a,b in itertools.product(phi,repeat=2):
        s=(phi[a]+phi[b])%q
        assert products.setdefault(a*b,s)==s
    grid=list(itertools.product(range(bound,B),repeat=d))
    sizes=[]
    for j,h in enumerate(K):
        classes=[[enc(x) for x in grid if x[j]%h==r] for r in range(h)]
        C=max(classes,key=len)
        assert len(C)*h>=len(grid)
        for shift in (0,1,q//2,q-1):
            diffs=[(y+shift-phi[m])%q for y in C for m in range(1,h+1)]
            assert len(set(diffs))==len(diffs)
        sizes.append(len(C))
    print('packing',K,'q',q,'B',B,'sizes',sizes,'PASS')

def test_graph():
    # All pairs are eligible; test the collision exclusion without area estimates.
    q=127; B=11; bound=3; K=(2,3)
    # For M=3 the proof's bound is 3; v(2)=(1,1), v(3)=(0,2).
    phi={1:0,2:1+B,3:2*B}
    grid=list(itertools.product(range(bound,B),repeat=2))
    C={h:max(([x+B*y for x,y in grid if (x,y)[j]%h==r] for r in range(h)),key=len) for j,h in enumerate(K)}
    primes=[p for p in range(101,10000) if prime64(p)]
    rng=random.Random(425)
    for run in range(3):
        vertices=[]
        for s in range(20):
            h=K[s%2]; T=rng.randrange(q)
            for y in C[h][:12]: vertices.append((s,(y+T)%q,h))
        integers=[]; edges=[]
        for i,j in itertools.combinations(range(len(vertices)),2):
            s,y,h=vertices[i]; t,z,k=vertices[j]
            if s==t: continue
            labels=[m for m in range(1,min(h,k)+1) if (y+z-phi[m]-s*t)%q==0]
            assert len(labels)<=1
            if labels:
                m=labels[0]; edges.append((i,j,m)); integers.append(m*primes[i]*primes[j])
        assert len(integers)==len(set(integers))
        # Include independent primes larger than all used vertex primes.
        integers+=primes[len(vertices):len(vertices)+8]
        products={}
        for i,j in itertools.combinations(range(len(integers)),2):
            product=integers[i]*integers[j]
            assert product not in products, (products.get(product),(i,j),run)
            products[product]=(i,j)
        print('graph run',run,'vertices',len(vertices),'edges',len(edges),'distinct pair products',len(products),'PASS')

def main():
    tex=(SRC/'bands425.tex').read_text(encoding='utf-8')
    for f in ('bands425.tex','windows.py','certify.py'):
        print('SHA256',f,hashlib.sha256((SRC/f).read_bytes()).hexdigest())
    expected_B=('0.06604','0.00493','0.0003578','0.00002528','0.000001643','0.00000007871','0.0000000001')
    expected_D=('3.2373','34.15','448.8','6218','91090','1610000','56880000')
    expected_Z=('4.5318','48.07','631.2','8714','125900','2078000','56880000')
    assert tuple(map(c.F,expected_B))==w.B
    assert tuple(map(c.F,expected_D))==w.D
    assert tuple(map(c.F,expected_Z))==w.Z
    table_maps=re.findall(r'(\d+) & \\texttt\{([0-9A-H]+)\}',tex)
    assert len(table_maps)==18
    for h,s in table_maps:
        assert tuple(int(ch,18) for ch in s)==w.MAPS[int(h)]
    for slots in w.SLOTS.values():
        for h,t in slots:
            assert f'{h}_{t}' in tex
            assert prime64(h+1)
    print('input tables/maps and independent primality PASS')
    c.check_maps()
    for K,q in [((1,),101),((2,3),1009),((3,5),1009),((2,4,6),100003)]:
        test_packing(K,q)
    test_graph()
    with localcontext() as ctx:
        ctx.prec=75
        # Diverse branch/boundary tests, including zero-width squares.
        for h in (1,2,3,7,1000):
            for a,b in [(c.F(1,100),c.F(1,10)),(c.F(1,10),c.F(10)),(c.F(1),c.F(2)),(c.F(1),c.F(1))]:
                lo,hi=c.integrate(h,a,b); exact=square_slice(h,a,b)
                assert dec(lo)-D('1e-65')<=exact<=dec(hi)+D('1e-65')
        total=0
        for i in range(7):
            certified,W=(c.top() if i==0 else c.later(i))
            if i==0:
                area=sum((rectangle_slice(w.B[0],min(w.D[0],w.Z[0]/m),w.B[0],min(w.D[0],w.Z[0]/m),m) for m in range(1,10)),D(0))
            else:
                a,b,cc,d,z=w.B[i],w.B[i-1],w.D[i-1],w.D[i],w.Z[i]
                ends=(a,)+w.CUT.get(i,())+(b,)
                area=sum((square_slice(h,a,r)-square_slice(h,a,l) for (l,r),(h,_) in zip(zip(ends,ends[1:]),w.SLOTS[i])),D(0))
                area-=dec((b-a)**2)-rectangle_slice(a,b,a,b,w.SLOTS[i][0][0])
                area+=sum((2*rectangle_slice(a,b,cc,min(d,z/m),m) for m in range(1,19) if min(d,z/m)>cc),D(0))
            assert dec(certified)<=area+D('1e-65')
            assert abs(dec(certified)-area)<D('1e-16')
            value=(2*area*area/dec(W)).sqrt()
            out=int(value*10**8)
            assert f'{out//10**8}.{out%10**8:08}' in tex
            total+=out
            print('window',i,'W',str(dec(W)),'area_lower_smooth',str(area),'coefficient',str(value),'out',out)
        assert total==445816279
        print('independent coefficient total',D(total)/10**8,'PASS')
    print('ALL CHECKS PASS')

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run Python without -O")
    main()
