"""Independent reciprocal-price profile calculation alongside vertical.py.
Python 3.12.16, SymPy 1.14.0. No auction solver, no price-layer formula.
"""
from math import isqrt, lcm
from itertools import pairwise
import sympy as sy
import vertical as V
A,q,c,d,b0=V.A,V.q,V.c,V.d,V.b0
Q=sy.Rational
L=b0-A
D=3*q*q/4-d+Q(1,2)
X=-2*D*L/(3*q*(c-L))
S=10**12
N=64

def height(x):
    # Floor the nonnegative root via integer square root after clearing denominators.
    a,b,g=-2*D*L-3*x*q*(c-L),2*L-3*x*q,3*x/2
    m=lcm(int(a.q),int(b.q),int(g.q))
    a,b,g=int(a*m),int(b*m),int(g*m)
    if g:
        h=(isqrt((b*b+4*g*a)*S*S)-b*S)//(2*g)
    else:
        h=a*S//b
    if not (g*h*h+b*h*S<=a*S*S<g*(h+1)**2+b*(h+1)*S):
        raise ArithmeticError('root bracket')
    return Q(h,S)

def area(P,B,C):
    no_sale=P*B-(P+B-C)**2/2
    return C*(1-no_sale)-(C-P)**2*(1-P)-(C-B)**2*(1-B)

def boole(left,right,g):
    # Exact through degree five. All integrands here have degree at most four.
    return (right-left)*sum(w*g(left+j*(right-left)/4)
                            for j,w in enumerate((7,32,12,32,7)))/90

def changed(t,z):
    # t=pi(z), u is opponent value for a fixed item.
    # The other price cancels in the difference. Use B=1.
    p=max(A,z-c)
    return sum(boole(lo,hi,lambda u:area(new(u),1,C(u))-area(old(u),1,C(u)))
               for lo,hi,old,new,C in [
                 (p-q,t-q,lambda u:p,lambda u:u+q,lambda u:z),
                 (t-q,z-c,lambda u:p,lambda u:t,lambda u:z),
                 (z-c,p,lambda u:p,lambda u:t,lambda u:u+c),
                 (p,t,lambda u:u,lambda u:t,lambda u:u+c)])

def change():
    knots=[(A+x,height(x)) for x in (X*i/N for i in range(N+1))]
    low=sing=Q(0)
    for (a,ha),(b,hb) in pairwise(knots):
        if not 0<=hb<=ha<Q(106,10000):
            raise ArithmeticError('invalid height')
        slope=(hb-ha)/(b-a)
        def e(t):return ha+slope*(t-a)
        def z(t):return t+c-e(t)
        # Low-coordinate gain and reciprocal singleton cost. Split at z=A+c.
        low+=boole(a,b,lambda t:L*(area(t,d-e(t),z(t))-area(t,d,t+c)))
        cut=min(b,max(a,a+(A+c-z(a))/(1-slope)))
        for l,r in ((a,cut),(cut,b)):
            if l<r:
                sing+=(1-slope)*boole(l,r,lambda t:changed(t,z(t)))
    print('low adjustment',4*low)
    print('singleton adjustment',4*sing)
    return 4*(low+sing)

if __name__=='__main__':
    base=V.check()
    extra=change()
    total=base+extra
    print('profile gain',extra)
    print('final',total,sy.N(total,48))
    if total!=Q(
        32700655164221480898754525065211806956820007319563261086280970376143311302726644011383594861978844755323136772071019,
        37287949900813747329845910631146407226562500000000000000000000000000000000000000000000000000000000000000000000000000):
        raise ArithmeticError('unexpected total')
