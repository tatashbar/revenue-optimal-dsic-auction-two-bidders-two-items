"""Exact scalar checks for the positive-diagonal-utility comparison. Python 3."""
from fractions import Fraction as Q
A=Q(2,3)
p0=Q(15,32)
b_lo=Q('.8164')
c_lo=Q('1.1547')
def V(x):
    return (243*x**4-432*x**3+108*x**2+236)/432
def W(x):
    return x*(Q(1,2)-Q(9,4)*(A-x)**2)
def F(c):
    return Q(4,9)+(2*A-c)/3-(2*A-c)**3/2
def slope(c):
    return Q(1,3)-Q(3,2)*(2*A-c)**2

assert b_lo**2 < A and c_lo**2 < Q(4,3)
assert p0>Q(4,9) and 2*p0>b_lo and p0>Q(1,3)
for x in (A,Q(19,20)):
    assert (1-x)*(x-Q(1,6)-(3*x-1)*(1-x))>Q(1,36)
for z in (Q(1,2),A):
    assert (z-Q(1,2))**2<z/20
for x in (Q(1,2),A):
    assert (b_lo-x)*W(x)>Q(2,45)+Q('.005')
assert (2*A-1)**2/(6*A)+(2*A-1)/20==Q(2,45)
assert -4*A+3+Q(1,10)-1/(6*A*A)>0
assert Q(2,3)-3*(2*A-c_lo)**2>Q(1,3)
for x in map(Q,('.57','.59','.572','.583')):
    assert V(x)>F(x+max(x,1/(3*x)))
assert 3*Q(19,9)**2>Q(1579,432)**2
assert V(Q('.572'))>F(Q('1.155'))
assert W(Q('.583'))<Q('.283')<Q('.285')<slope(Q('1.155'))
assert 3*Q('.583')**2-1<Q('.02')
C=Q('1.166')
assert C-c_lo<Q('.0114')<Q('.012')
assert C-Q('.583')-Q('.027')>Q('.555')
assert 2-3*(Q('.583')+Q('.027'))>=Q('.17')
assert Q('.027')*Q('.17')*Q('.555')-Q('.0114')*(Q('.166')+Q('.0114'))>Q('.0004')
assert Q('.02')*Q('.006')<Q('.0004')
assert V(Q('.583'))>F(C)
assert slope(c_lo)>Q('.28')>3*(C-A)*(A+Q('.555')-c_lo)
assert F(c_lo)-Q(3,2)*(c_lo-A)*(A+Q('.555')-c_lo)**2<V(Q('.583'))
assert Q('.02')*Q('.011')<Q('.005')
print('All rational inequalities in the diagonal comparison passed.')
