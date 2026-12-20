"""Exact polynomial checks for the continuation after Section 51."""
import sys
import sympy as s
assert __debug__
print("Python",sys.version.split()[0],"SymPy",s.__version__)
def equal(a,b=0):
    d=s.cancel(a-b)
    assert not d,d
R=s.Rational
p,t,y,b,c,h,w,z,a,d,e,f,g=s.symbols("p t y b c h w z a d e f g")
A=R(2,3)
# The shift proof. Compare revenues of one unit of a hinge on both branches.
u=(p-h)/(1-h)
v=(p+h)/(1+h)
revenue=lambda x:x*(1-x)
equal(s.diff(revenue(u)-revenue(v),h).subs(h,0)/2,(1-p)*(2*p-1))
equal(2*(t-p)-(2*t-1),1-2*p)
equal((1-h)*(1+h)/4,(1-h*h)/4)
print("Paired variation and deterministic specialization passed.")
k,l=p-d,b-d
# Conditional revenues computed from allocation polygons in both price regimes.
# d=P+B-C. A premium has d<0.
xd=(1-p)*l
yd=(1-b)*k
both=(1-k)*(1-l)-d*d/2
xp=(1-p)*l-d*d/2
yp=(1-b)*k-d*d/2
bothp=(1-k)*(1-l)
F=p*xd+b*yd+(p+b-d)*both
S=xd+both
equal(S,xp+bothp)
equal(S,1-p+d*(1-b)+d*d/2)
equal(-k-2*S+revenue(b),p+l-l*l-2)
for sign,x,y0,both0 in [(1,xd,yd,both),(-1,xp,yp,bothp)]:
    cost=-(p*x+b*y0+c*both0).subs(d,p+b-c)
    L,K=c-p,c-b
    discount=p+b-c
    dp=R(3,2)*discount**2 if sign<0 else 0
    dc=R(3,2)*discount**2 if sign>0 else 0
    equal(s.diff(cost,p),(3*p-2)*L+dp)
    equal(s.diff(cost,b),(3*b-2)*K+dp)
    equal(s.diff(cost,c),2*(K+L)-1-3*K*L+dc)
    grad=sum(s.diff(cost,x0)*v0 for x0,v0 in zip((p,b,c),(e,f,g)))
    equal(grad+e+f-(g-f)*(2*K-1)-(g-e)*(2*L-1),
          3*p*L*e+3*b*K*f+(1-3*K*L)*g+dc*g+dp*(e+f))
print("Ordered charge and signed-discount formulas passed.")
equal((F-revenue(b)-S).subs(p,1-a),
      -a*a-R(3,2)*a*d*d-d**3/2+(3*b-2)*(a*d+d*d/2))
equal((p*l+(p+b-d)*(1-l)),(p+b-d)-l*l)
equal((F.subs(d,p+b-c)).diff(p),(2-3*p)*(c-p))
equal(s.integrate((3*w-2)*h,(w,p,p+d)),d*h*(3*p+3*d/2-2))
equal(s.integrate((1-3*t)*t,(t,0,h)),h*h/2-h**3)
print("Upper response, crossing and corner variation formulas passed.")
# Re-integrate the conditional example directly with rational polynomials.
m=R(1,2)
# On successive strips b=utility if X absent, a=utility if present minus x.
# The supporting payment for either branch is y*g'(y)-g(y).
rows=[(0,m,s.Integer(0),-1+y/2),(m,A,(y-m)/2,y-R(5,4)),
      (A,1,y-R(7,12),y-R(5,4))]
Fcap=0
for left,right,lo,hi in rows:
    threshold=lo-hi
    equal(threshold,1-y/2 if left<A else A)
    paid=lambda g0:y*s.diff(g0,y)-g0
    Fcap+=s.integrate(threshold*paid(lo)+(1-threshold)*paid(hi),(y,left,right))
loss=s.integrate((1-y/2-A)**2,(y,0,m))+s.integrate((1-y/2)**2,(y,m,A))
equal(Fcap,R(7,12)-R(3,2)*loss)
print("Binary-cap lottery revenue by two formulas:", Fcap)
# Threshold law variance and upper-edge cancellation
L=lambda x:1-x-R(3,2)*(1-x)**2
equal(L((a+b)/2)-(L(a)+L(b))/2,R(3,8)*(a-b)**2)
equal(3*(1-A),1)
L0=1-3*t
I=s.integrate(L0*(1-h)+3*t**2,(t,0,w))
equal(I,w*(1-h)-R(3,2)*(1-h)*w**2+w**3)
equal(F.subs({p:1,d:w,b:h+w})-revenue(h+w),I)
layer=h*(L0*(1-h)+3*t**2)+s.integrate(L0*(1-z)+3*t**2,(z,h,1-t))
equal(layer-((1-t)**2-h*h)/2,t*(1-t)*(3*t-1)/2+R(3,2)*t*h**2)
equal(s.integrate(t*(1-t)*(1-3*t)/2,(t,0,w)),w**2/4-2*w**3/3+3*w**4/8)
print("Price-one layer bound passed.")
cubic=432*p**3-972*p**2+864*p-307
equal(F.subs({b:A,d:p+A-R(3,2)})-revenue(p)-R(1,4),cubic/432)
ell=R(3,2)-p
J=(b-ell)**3/2+R(3,2)*(A-b)*(b-ell)**2
equal(J,R(3,2)*(s.integrate((y-ell)**2,(y,ell,b))+(A-b)*(b-ell)**2))
equal(s.diff(F.subs(d,b-ell)-J,b),3*(A-b)*(R(3,2)-2*b+ell))
equal(432*J.subs(b,A),216*(p-R(5,6))**3)
assert s.discriminant(cubic.diff(p),p)<0 and cubic.diff(p).subs(p,0)>0
assert cubic.subs(p,R(91,100))<0<cubic.subs(p,1)
print("Endpoint cubic passed.")
print("All extension checks passed.")
