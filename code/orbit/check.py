"""Exact algebra checks, no empirical fitting. Run with assertions enabled."""
import sys
from itertools import product
import sympy as s

assert __debug__
print(sys.version.split()[0], s.__version__)
x,y,t,r,h,p,b,c,P,B,C = s.symbols("x y t r h p b c P B C")
A = s.Rational(2,3)
def eq(a,b=0):
    assert s.cancel(a-b)==0, (a,b)

# Coefficients after two-sided joint dilation
Rj,Ri,aj,H,D,E,Y,U,F=s.symbols('Rj Ri aj H D E Y U F')
R=Rj+Ri
shift=Rj-h*(aj+H)+h*h*D-F+(1-h)*(Ri-h*Y+h*h*U+E)-(1-h)**3*R
eq(shift,h*(3*Rj+2*Ri-aj-H-Y)+h*h*(D+Y+U-3*R)+h**3*(R-U)+(1-h)*E-F)
eq(
   s.expand(s.integrate(-h*(1-b)+(b-2*h)*t,(t,0,h))).coeff(h,2),3*b/2-1)

# One-axis coefficient and utility volume identity, on unbounded symbolic powers
m,n=s.symbols('m n', positive=True,integer=True)
eq(s.diff((Rj-h*(aj+H)+Ri-h*Y)/(1-h),h).subs(h,0),R-aj-H-Y)
# d(t)=t^n
eq((n-1)/(n+1)-1, -2/(n+1))
# f=t^m r^n, both exponents positive. Axis terms are zero.
eq(1/(m+1)+1/(n+1)-(m+n-1)/((m+1)*(n+1)),3/((m+1)*(n+1)))
# f=t^m or r^m, H equals revenue
eq(s.integrate(m*t**(m-1),(t,0,1)),1)

# Fixed outside menus: compare optimal asymmetric and common first prices
eq(s.integrate((2*t-1)**2*(2*(t-s.Rational(1,2))**2-(A-s.Rational(1,2))**2),
               (t,s.Rational(1,2),A)),s.Rational(4,15)*(A-s.Rational(1,2))**5)
# Sorting both partial derivatives independently need not preserve convexity
f=(t+r)**2/8
g=t**2/4+t*r/4+r**2/16
eq(s.diff(f-g,t,r))
for u in [f,g]:
    M=s.hessian(u,(t,r))
    assert M.det()>=0 and M[0,0]>=0 and M[1,1]>=0
bad=s.Matrix([s.diff(f,t),s.diff(g,r)]).jacobian([t,r])
eq(bad.det(),-s.Rational(1,32))
# First sale probability on a discount and upper-edge payment
ax=1-p+s.integrate(1-c+x,(x,c-b,p))
z=ax+b*(1-b)-c+(c-p)**2
eq(s.diff(z,p),-3*(c-p))
eq(s.diff(z,b),2-3*b)
eq(s.diff(z,c),3*(c-p)-2)
eq(p*(c-p)+c*(1-c+p),c-(c-p)**2)
# Revenue increasing-coupling comparison with B fixed
G=lambda a,d: d*(2*a-3*a**2/2)
eq(G(p,c)+G(P,C)-G(p,C)-G(P,c),(C-c)*(P-p)*(2-3*(P+p)/2))
# Binary case split of the sorting argument, also tested on fractional inputs
for a,aa,d,dd in product([s.Rational(i,4) for i in range(5)],repeat=4):
    if a+d<=1 and aa+dd<=1:
        assert max(a,aa)+min(d,dd)<=1 and min(a,aa)+max(d,dd)<=1
print("Dilation, projection, counterexamples and price algebra passed.")
