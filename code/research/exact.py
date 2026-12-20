"""Exact identities for the auctions in the continuation from Section 57."""
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")
a=s.Rational(2,3)
L=(2-s.sqrt(2))/3
q=a+L
def zero(x):
    assert s.simplify(x)==0,x
zero(a*a-(2*a-q)**2/2-s.Rational(1,3))
assert 3*(q-s.sqrt(a))<s.sqrt(a)-a
assert s.sqrt(s.Rational(5,3)-(a+s.Rational(19,327))**2)-1>s.Rational(1,15)
assert s.Rational(15,16)>q
print('Exclusion area and strip constants passed')
p,b,c,y,h,w,l,e,f=s.symbols("p b c y h w l e f", real=True)
for P,B,C,M,mean in (
 (p,b,c,0,p*(c-p)+c*(1-c+p)),
 (1,b,c,c-1,c*(2-c)),
 (p,b,1+b,p-b,p*(1+b-p)+b*(p-b)),
 (1,b,1+b,1,b*(1-b))):
    zero(C-(C-P)**2-M-mean)
print('Four limiting payment formulas passed')
z=1-p
zero((2*p-1)*z+(2-3*p-z)*z*z/2-(2*p-1)*z*(1-z/2))
zero(s.integrate((3*(a+y)-2)*(l-y),(y,0,e))-s.Rational(3,2)*e**2*(l-2*e/3))
def F(P,B,C):
    # three cells for discount, direct payment formula
    return P*(1-P)*(C-P)+B*(1-B)*(C-B)+C*((1-C+B)*(1-C+P)-(P+B-C)**2/2)
zero(s.diff(F(p,b,c),p)-(2-3*p)*(c-p))
zero(s.diff(F(a,a-f,c)-F(a,a,c),c)+3*f**2/2)
zero(F(a,a,q)-F(a,a,q+h)-h**2*(3*(a-L)/2-h/2))
print('Discounted revenue derivatives and boundary premium variation passed')
# First variation of the tilted X row in f and exact value of adding
# the last row. The latter changes the horizontal integral by a
# rectangle plus a triangle, with the triangle retained here.
d=s.symbols('delta', positive=True)
k=d*(l-y)
zero(s.integrate(-k+3*((1-a)*k-k*k/2),(y,0,l))+d**2*l**3/2)
g=d*(w-y)
gain=s.integrate(g-3*((1-p)*g+g*g/2),(y,0,w))
zero(gain-((3*p-2)*d*w*w/2-d*d*w**3/2))
zero(gain.subs(p,1)-d*w*w*(1-d*w)/2)
print('First singleton tilt and exact recovery by the full first allocation passed')
# Check the dual field in the upper triangle in both smooth regions.
A,B,X,Y=s.symbols('a1 b1 a2 b2', positive=True)
def div(t):
    return -s.diff(1-3*A*X/t,A)-s.diff(1-3*B*Y/t,B)
zero(div(X+Y)-3)
zero(div(A+B)-3*(B*X+A*Y)/(A+B)**2)
s0=s.symbols("s0",positive=True)
zero(s.integrate((l-y)*(3*p-2),(y,0,l))+s.integrate(3*(l-y)*(y-l+s0),(y,l-s0,l))-((3*p-2)*l*l+s0**3)/2)
print("Premium comparison derivative passed")
print('Two divergences in the triangle passed')
