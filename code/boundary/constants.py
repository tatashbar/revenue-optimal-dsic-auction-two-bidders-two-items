"""Rational checks for the strip and barrier arguments. No floating point."""
from fractions import Fraction as Q
A=Q(2,3)
# sqrt(2)<283/200, hence L>39/200 and the atom cost is below 2L.
assert Q(283,200)**2 > 2
L0=Q(39,200)
assert Q(7,18)<2*L0
a=Q(1,20)
d=Q(1,6)-a
assert Q(1,2)+a+Q(2,25)==Q(63,100)
for t in (Q(5,6),Q(1)):
    gain=Q(3,2)*t*d*d-a*a
    assert gain==t*d/2-t/24+(3*t-2)*a*a/2
    net=2*L0*gain-(2*t-Q(15,16))*Q(2,25)**2
    assert net>0
    print('endpoint',t,'twice the lower bound on the gain per unit',net)
# Peak of 1/27+q/9-2q^2/3 at q=1/12.
q=Q(1,12)
assert Q(1,9)-Q(4,3)*q==0
assert Q(1,27)+q/9-2*q*q/3==Q(1,24)
# Two quadratics bounding the post-strip comparison without dominance.
def bound(x,case):
    R=Q(1,3) if case==0 else Q(81,100)-x
    return R/6-(2*x-Q(5,6))*(A-x)-Q(29,500)*(x-Q(15,32))
for j in (0,1):
    c=bound(Q(0),j)
    b=(bound(Q(1),j)-bound(Q(-1),j))/2
    a=bound(Q(1),j)-b-c
    assert a>0 and b*b-4*a*c<0
    print('discriminant',b*b-4*a*c)
print('Rational constants verified.')
