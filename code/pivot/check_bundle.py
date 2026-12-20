"""Exact inequalities used in the fixed-singleton counterexample. Python 3.9+."""
from fractions import Fraction as Q
from itertools import product

e = Q("0.00001")
d = Q("0.02")
low, high = Q("1.61"), Q("1.65")
left = Q("0.9")
width, height = 1-left, high-low
r0, r1 = low-1, high-left
assert (r0, r1) == (Q(".61"), Q(".75"))
assert r0-e > Q(".6") and left-e > Q(".6")
assert 4-3*(low-e) < 0
assert 3*low-4 > Q(".8")

def J(a,b):
    return 2*(a+b)-1-3*a*b

assert min(J(a,b) for a,b in product((left,1),(r0,r1))) >= Q(".25")
assert max(J(a,b) for a,b in product((Q(".6"),1),repeat=2)) <= Q(".4")
assert Q(".4")+2*(d+2*e)<1
assert Q(".8")-Q("1.5")*(d+e)>0
assert 3*left-2 == Q(".7")
assert 3*(r1+d+e)-2 < Q(".32")
assert r1+d+e < 1
assert (left+d)<1
# Lower bound on the gain via a rectangular integral and its boundary strips.
inside = height*((width-d)*Q(".7")*d - width*(e+Q(".32")*(d+e)))
excess = (width+e)*(height+e)-width*height
gain = e*(inside-excess)
assert gain == Q(177471,10**15)>0
print("Fixed singleton projection, exact gain lower bound",gain)
