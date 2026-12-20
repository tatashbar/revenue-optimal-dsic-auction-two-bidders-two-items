"""Direct conditional integration of Fang's rule. Uses no upstream files.
Run with Python 3.12.16, no third-party packages, assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, pairwise
from math import isqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
A, d, c, u, lam = F(2,3), F(1,2), F(157,500), F(3421,10000), F(4,5)
q = d-c
a = A+q*q/2
s,b,T,U = a+d,a+c,1-2*c/3,F(5,3)-2*c
D = 10**36
eps = F(1,D)
b0 = (4-F(isqrt(2*D*D),D))/3  # only for the integration
assert 0 < (4-3*b0)**2 < 2 < (4-3*(b0-eps))**2
jump = lam*(u-c)

def inverse(t):
    if t<=d+jump: return c
    if t<=u+q: return (t-q-lam*u)/(1-lam)
    return t-q

def conditional(t,r,tau):
    """t,r = sorted, clamped, scaled opponent values, own type uniform in actual units."""
    z = t+r
    g = lam*(u-r) if c<=r<=u else F()
    h = 1-tau
    extra = F()
    if t<=A and z<=b:
        P = A
        if t<=d:
            B,C = A,max(b0,z)
        else:
            k = inverse(t)
            C = max(F(5,6)+3*k*k/4,z)
            assert C >= k+r+q+g
            B = min(A,C-k)
    elif A<t<T and r<c:
        delta,ell = F(9,16)*(T-t)*(U-t),(3*t-2)/2
        P,B,C = t,d+delta,t+c+delta
        extra = h*h*delta*ell*(h*ell+tau)/2
    else:
        H = max(F(),t-a,z-b)
        P,B,C = H+min(a,s-r),H+min(a,s-t)+g,H+b+g
    x,y,w = tau+h*min(P,1),tau+h*min(B,1),2*tau+h*C
    assert 0<=x<=1 and 0<=y<=1 and max(x,y)<=w<=x+y
    # Singleton and bundle demand areas. A clipped singleton has area zero.
    return (x*(1-x)*(w-x) + y*(1-y)*(w-y)
            + w*((1-w+x)*(1-w+y)-(x+y-w)**2/2) + extra)

def rule(n):
    """Open equispaced nodes with certified polynomial precision n-1."""
    nodes = [F(i,n+1) for i in range(1,n+1)]
    weights = []
    for x in nodes:
        p = [F(1)]
        for y in nodes:
            if x!=y:
                p = [(v-y*w)/(x-y) for v,w in zip([F()]+p,p+[F()])]
        weights.append(sum(z/(j+1) for j,z in enumerate(p)))
    result = list(zip(nodes,weights))
    for j in range(n): assert sum(w*x**j for x,w in result)==F(1,j+1)
    return result

inner,outer = rule(4),rule(9)

def cut_curves(t0):
    """r cuts represented by coefficient triples, constant term first."""
    def values(t):
        cuts = [F(),t,c,u,d,1-q,b-t,1+c-t]
        if t0<=d:
            cuts += [b0-t]
        elif t0<=A:
            k = c if t0<=d+jump else (t-q-lam*u)/(1-lam) if t0<=u+q else t-q
            cuts += [F(5,6)+3*k*k/4-t,A+k-t]
        return cuts
    return set((x,(y-z)/2,(y+z)/2-x) for x,y,z in zip(values(F()),values(F(1)),values(F(-1))))

def val(f,t):
    c0,c1,c2 = f
    return c0+t*(c1+t*c2)

def sub(f,g):
    return tuple(x-y for x,y in zip(f,g))

def proposals(curves):
    """Root approximations for speed only. Exact signs below decide acceptance."""
    for f,g in combinations(curves,2):
        C,B,A = sub(f,g)
        if not A:
            if B: yield -C/B
            continue
        rad = B*B-4*A*C
        if rad<0: continue
        z = F(isqrt((rad*D**2).__floor__()),D)
        for root in {z,z+eps}:
            for sign in (-1,1): yield (-B+sign*root)/(2*A)

def nonnegative(f,l,h):
    C,B,A = f
    if min(val(f,l),val(f,h))<0: return False
    if A<=0 or not l<-B/(2*A)<h: return True
    return 4*A*C>=B*B

def integrate(tau):
    assert F()<=tau<1
    atom = conditional(F(),F(),tau)
    line = area = lost = F()
    cells = 0
    edges = sorted({F(),d,d+jump,u+q,A,a,T,1-q,F(1)})
    for lo,hi in pairwise(edges):
        curves = cut_curves((lo+hi)/2)
        # At r=0, no additional interior breakpoints are needed.
        line += (hi-lo)*sum(w*conditional(lo+(hi-lo)*x,F(),tau) for x,w in outer)
        ts = sorted({lo,hi}|{t for t in proposals(curves) if lo<t<hi})
        for l,h in pairwise(ts):
            mid = (l+h)/2
            ys = sorted(curves,key=lambda y:val(y,mid))
            if not all(nonnegative(sub(g,f),l,h) for f,g in pairwise(ys)):
                lost += (h*h-l*l)/2
                continue
            ys = [y for y in ys if 0<=val(y,mid)<=mid]
            assert val(ys[0],mid)==0 and val(ys[-1],mid)==mid
            cells += len(ys)-1
            for x,w in outer:
                t = l+x*(h-l)
                for L,R in pairwise(ys):
                    r,dr = val(L,t),val(R,t)-val(L,t)
                    assert dr>0
                    area += (h-l)*w*dr*sum(v*conditional(t,r+dr*y,tau) for y,v in inner)
    assert lost<10**4*eps
    total = 2*(tau*tau*atom + 2*tau*(1-tau)*line + 2*(1-tau)**2*area)
    return total-10*eps,total+8*lost+10*eps,cells

def decimal(x,up=False,digits=28):
    z = x*10**digits
    return "0."+str(z.__ceil__() if up else z.__floor__()).zfill(digits)

if __name__=="__main__":
    for tau in (F(0),F(83,10000)):
        lo,hi,cells = integrate(tau)
        print("tau",tau,"cells",cells,"revenue",decimal(lo),decimal(hi,True))
        if tau:
            assert F('0.876514341027067549900397423113') < lo <= hi < F('0.876514355424052828335888359874')
        else:
            expected = (F(35791404252341621852527735747861637,42525000000000000000000000000000000)
                        + F(31,1215)*F(isqrt(2*D*D),D)
                        - F(15059524650320123,8305664062500000000000)*F(isqrt(493894*D*D),D))
            assert abs(lo-expected)<10**5*eps and abs(hi-expected)<10**5*eps
