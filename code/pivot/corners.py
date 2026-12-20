"""Rational corner checks used in the separate-price comparisons."""
from fractions import Fraction as Q
from itertools import product
A, m, L = Q(2,3), Q(1,2), Q(17,100)
assert (A-L)**2 > Q(6,25)
assert (A-Q(47,250))**2>Q(2,9)+Q(7,100)**2
def value(b,z,u,d):
    return u*b/2-(3*b-2)*z*(A-(m-u)/2)+d*z-(3*b-2)*z*z/4-Q(5,5000)
for u,d in [(L,Q(3,50)),(Q(47,250),0)]:
    vals=[value(b,z,u,d) for b,z in product([A,Q(1)],[0,Q(1,6)])]
    print('High cut margin',u,d,min(vals))
    assert min(vals)>0
    assert min(value(b,z,u,d)-(1-b)/6 for b,z in product([A,Q(1)],[0,Q(1,6)]))>0
assert L/2-Q(1,6)*(A-(m-L)/2)==Q(1,720)
assert Q(1,720)-Q(5,5000)-Q(1,6000)>0
assert Q(877964,10**6)-Q(11,10000)<Q(876908,10**6)
print('Conditional price comparisons passed.')
