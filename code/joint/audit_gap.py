"""Exact checks for the residual square in the symmetric diagonal argument."""
from fractions import Fraction as Q
A=Q(2,3)
x0,x1,x2=map(Q,('0.57','0.583','0.59'))
c0,c1=map(Q,('1.154','1.166'))
k=Q('0.555')
h=Q('0.027')
def F(s):
    return Q(4,9)+(2*A-s)/3-(2*A-s)**3/2
def G(u):
    return Q(5,6)+3*u*u/4
def V(u):
    return (243*u**4-432*u**3+108*u**2+236)/432
def W(u):
    return u*(Q(1,2)-9*(A-u)**2/4)
assert c0**2<Q(4,3)
assert x1*2==c1
assert -3*(2*A-x0-x1)+Q(1,2)-Q(9,4)*(A-x0)**2+Q(9,2)*x0*(A-x2)>0
assert all(F(x+x1)<V(x) for x in [x0,x2])
assert c1-x1-h>k
assert F(c1)<V(x1)
assert G(x1)<c0
assert V(k)-(c0-G(k))**2<V(x1)
dmax=x1-c0/2
excess=3*x1*x1-1
assert dmax==Q('.006') and excess<Q('.02')
delta=c1-c0
maxloss=delta*(c1-x0+x1-1)
mingain=h*(c1-x1-h)*(2-3*(x1+h))
assert mingain-maxloss>excess*dmax
qbonus=excess*max(x1-x0,dmax)
for z in [Q(1,2),A]:
    assert (Q('.816')-z)*W(z)>Q(2,45)+qbonus
print('symmetric gap arithmetic ok')
# Additional exact constants used in the 365-line version of the proof.
a,b=Q('.572'),Q('.583')
assert V(a)>F(a+1/(3*a)) and V(b)>F(2*b)
assert V(a)>F(a+b)
assert W(b)<Q('.283')
assert Q(1,3)-Q(3,2)*(2*A-a-b)**2>Q('.285')
c=Q('1.1547')
assert c*c<Q(4,3) and c1-c<Q('.0114')
assert F(c)-Q(3,2)*(c-A)*(A+k-c)**2<V(b)
assert -Q(1,3)+Q(3,2)*(2*A-c)**2<-Q('.28')
assert -Q('.28')+3*(c1-A)*(A+k-c)<0
assert h*Q('.17')*k-Q('.0114')*Q('.1774')>Q('.0004')
for z in [Q(1,2),A]:
    assert (Q('.816')-z)*W(z)>Q(2,45)+Q('.005')
print('two thresholds and widths ok')
