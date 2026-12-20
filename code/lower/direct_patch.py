"""Integrate the reciprocal-price rule directly, without a gain calculation.
Standalone. CPython 3.12.16 with assertions enabled. No imported data."""
from fractions import Fraction as F
from itertools import combinations, pairwise

if not __debug__: raise RuntimeError("Assertions must be enabled.")
A,kappa,q,b0,W=map(F,['2/3','.442812','.189791','.861929','.0475'])
def G(k):return F(5,6)+3*k*k/4
d,T,L=G(kappa)-kappa,kappa+q,b0-A
c=d-q

def rule(n):
    z=[F(i,n+1) for i in range(1,n+1)]
    result=[]
    for x in z:
        p=[F(1)]
        for y in z:
            if y!=x:
                p=[(v-y*w)/(x-y) for v,w in zip([F()]+p,p+[F()])]
        result.append((x,sum(v/(j+1) for j,v in enumerate(p))))
    for j in range(n):assert sum(w*x**j for x,w in result)==F(1,j+1)
    return result

def run(E,W=W):
    m=E/W
    H=A+c-E
    assert T<A<H<2*d and G(kappa)<H and d<T and d+c<H
    assert G(c)-c<1 and G(1-q)<1+c
    def conditional(t,r):
        z=t+r
        pi=A if z<=H else (z-c+E+m*A)/(1+m) if z<A+W+c else z-c
        singleton=lambda v:min(F(1),max(A,v,min(v+q,pi)))
        P=singleton(t)
        if t<=d:
            B,C=singleton(r),max(b0,z)
        else:
            C=max(z,t+c,G(t-q))
            if t>A and r<L:C=t+c-max(F(),E-m*(t-A))
            B=min(F(1),C-t+q)
        assert max(P,B)<=C<=P+B
        # Expanded cubic polynomial in the clipped prices.
        return C*(1-2*C+C*C/2)+sum(p*(p*(p-1)+C*(2-3*p/2)) for p in (P,B))

    # All straight boundaries have form r=a+b*t, or t=constant.
    cuts={F(),F(1),d,T,A,A+W}
    lines={(F(),F()),(F(),F(1)),(b0,-1),(H,-1),(A+c+W,-1),(L,0),(c,0),(1-q,0)}
    # P and B use comparisons of affine forms f0+f1*t+f2*r.
    k=1/(1+m)
    forms=[(A,0,0),(1,0,0),(-c,1,1),((-c+E+m*A)*k,k,k)]
    for v in [(1,0),(0,1)]:
        for p,l in combinations(forms+[(0,*v),(q,*v)],2):
            C,X,Y=[F(a-b) for a,b in zip(p,l)]
            if Y:lines.add((-C/Y,-X/Y))
            elif X:cuts.add(-C/X)
    for (a,b),(x,y) in combinations(lines,2):
        if b!=y:cuts.add(F(x-a,b-y))
    cuts=sorted(t for t in cuts if 0<=t<=1)
    outer,inner=rule(9),rule(4)
    total=F()
    for lo,hi in pairwise(cuts):
        for u,w in outer:
            t=lo+u*(hi-lo)
            ys=sorted({a+b*t for a,b in lines if 0<=a+b*t<=t})
            if d<t<T:
                # G(t-q)>t+c and G(t-q)<H. Below z=H one has
                # pi=A,P=A. There the only inner cut is z=G(t-q).
                assert 0<G(t-q)-t<H-t<t
                ys=[F(),G(t-q)-t]+[r for r in ys if r>=H-t]
            assert ys[0]==0 and ys[-1]==t
            for left,right in pairwise(ys):
                total+=4*w*(hi-lo)*(right-left)*sum(v*conditional(t,left+x*(right-left)) for x,v in inner)
    return total

if __name__=='__main__':
    original,new=run(F(0)),run(F('.0106'))
    print('Original revenue',original)
    print('Reciprocal price revenue',new)
    assert original*10**20//1==87697507707142297244
    assert new*10**20//1==87697648249641475692
    assert new-original==F(421627497535341829207,300000000000000000000000000)
    # Optimize the width while holding all other parameters fixed.
    E=F('.0106')
    D=3*q*q/4-(d-F(1,2))
    alpha=L*(-D-E/3)
    beta=q*(c-L)/2-q*E/8+E**2/40
    width=alpha/(2*beta)
    assert width==F(16482599865453343,341417576493165936)
    assert beta>0 and W<width and A+width+q<1
    optimized=run(E,width)
    assert optimized-original==E*alpha**2/beta
    assert optimized-new==4*E*beta*(width-W)**2>0
    print('Revenue with optimal width at fixed height',optimized)
    print('Width-optimized floor at 20 places',optimized*10**20//1)
    print('Direct integration passed')
