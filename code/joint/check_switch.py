"""Exact polynomial checks for the switch argument. No packages required."""
from fractions import Fraction as Q
A = Q(2,3)
half = Q(1,2)
z = Q(27,40)
L0,L1=Q(195,1000),Q(1953,10000)
def G(k): return Q(5,6)+3*k*k/4
def d(k): return A+k-G(k)
assert d(L0)<0<d(L1)
assert 5*L0>Q(91,100)
assert Q(99,10000)+Q(91,100)*Q(9,100)<Q(5,54)
assert (1+z)*(1-z)**2/2>Q(11,125)
assert 2*(1+L0)/(3*(1-L0))<1
assert d(Q(1952,10000))<0 and 5*Q(1952,10000)==Q(976,1000)
L0=Q(1952,10000)
assert 2*(1+L0)/(3*(1-L0))>Q(99,100)
assert Q(1,3)-2*L0/3 < Q(204,1000)
for t in (Q(5,6),Q(1)):
    c=3*t-2
    assert L0*t/2+(half-L0)*(2*t-1-c*z)>(2*t-Q(15,16))*(z-half)
    assert 2*t-1-c*z>c*(z-half)/2
    assert L0*(1+2*(1-t))>Q(7,40)*(Q(114,125)+1-t+L0)
    assert 1+L0*c>2*t-Q(15,16)
print('Switch exclusion constants and higher barrier passed.')
# Independent expansion of F using the unit-square sale areas.
def F(p,b,C):
    k,l=C-b,C-p
    xy=(1-k)*(1-l)-(p-k)**2/2
    return p*l*(1-p)+b*k*(1-b)+C*xy
def lhs_v(k,s):
    S=max(G(k),s)
    return F(min(A,S-k),A,S)
def D(f,a):
    h=Q(1,1000000)
    return (f(a-2*h)-8*f(a-h)+8*f(a+h)-f(a+2*h))/(12*h)
def integ(f,a,b):
    return (b-a)*(f(a)+4*f((a+b)/2)+f(b))/6
# Exact differentiation on each degree <=4 price piece and integration on each affine piece.
for k in [Q(1,5),Q(21,100),Q(1,4),Q(3,10)]:
    for y in [half,Q(51,100),Q(53,100)]:
        for s in [y,(G(k)+A+k)/2,A+k+Q(1,100)]:
            val = -D(lambda w:lhs_v(w,s),k)
            assert val==3*k*max(Q(0),A+k-max(G(k),s))
        marginal=integ(lambda s:3*k*d(k),y,G(k))+integ(lambda s:3*k*(A+k-s),G(k),A+k)
        assert marginal==3*k*d(k)*(G(k)-y+d(k)/2)
        for T in (Q(6,7),Q(9,10),Q(99,100)):
            q=((1-T)+3*k*d(k)*(G(k)+d(k)/2))/(2*(1-T)+3*k*d(k))
            assert 2*(1-T)*(q-half)==3*k*d(k)*(G(k)-q+d(k)/2)
for p in (Q(17,20),Q(9,10),Q(99,100)):
    b=Q(3,5)
    for l in [half,Q(11,20)]:
        J=(b-half)**2-(l-half)**2+3*p*(A-l)**2/2
        assert F(p,A,p+l)-F(p,b,p+b)==J-(A-l)**3/2
        B=Q(13,20)
        e=A-l
        assert F(p,B,p+l)-F(p,b,p+b)-(2-2*B-l)*(B-l)**2/2 == J-e**3-3*(p-2*e)*(A-B)**2/2-2*(A-B)**3
print('Reverse marginal, inverse price and forward interpolation identities passed.')
print('The tests check algebra. The continuous optimization and feasibility arguments are in the text.')
