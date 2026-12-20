"""Independent arithmetic for Section 29, rational calculations only."""
from fractions import Fraction as F
from itertools import product
A=F(2,3)
R=F(74,125)
half=F(1,2)
g=F(21,25)
def check(test):
    if not test:
        raise ArithmeticError("comparison failed")
def W(z):
    return z*(half-F(9,4)*(A-z)**2)
def margin(T,z):
    return W(z)/2-2*(2*z-1)*(F(1,6)+1-T)-(T-A)**2/2
for T,z in product((F(5,6),F(1)),(half,R)):
    print("diagonal test",T,z,margin(T,z))
    check(margin(T,z)>F(7,1000))
# R > 1/2 + 1/(6+6 sqrt(2/3)), L > 39/200.
check((1/(6*(R-half))-1)**2<A)
L0=F(39,200)
check((2-3*L0)**2>2)
res=(R-half)*(g-L0)/2+(g-R)*(g-L0)/4
check(res<F(7,100)<(1-g)/2)
print("ramp residual ceiling",res)

# Discounted revenue from three disjoint areas, extended as a polynomial
def rev(P,B,C):
    k,l=C-B,C-P
    X=(1-P)*l
    Y=(1-B)*k
    XY=(1-k)*(1-l)-(P+B-C)**2/2
    return P*X+B*Y+C*XY
def cost(T,Q,d):
    return (2*T-1-(3*T-2)*Q)*d+F(3,2)*(T+Q-2*A)*d*d-d**3/2
def derivative(f):
    return (8*(f(1)-f(-1))-(f(2)-f(-2)))/12
# Cubic identities characterized by four nodes per variable
nodes=[F(k,3) for k in range(4)]
for p,q,d in product(nodes,repeat=3):
    c=p+q-d
    check(rev(p,q,c)-rev(p,q,p+q)==cost(p,q,d))
    check(-derivative(lambda e:rev(p,q,c+e))==
        2*(q-d)-1+(2-3*(q-d))*(p-d)+F(3,2)*d*d)
    check(-derivative(lambda e:rev(p,q+e,c+e))==
        2*q-1+(3*p-2)*d-F(3,2)*d*d)
    check(derivative(lambda e:rev(p+e,q,c))==(2-3*p)*(q-d))
# The high-barrier polynomial and its tangent minorant
tangent=F(2,25)
for d in nodes:
    Q=g+d
    test=(Q-F(3,5))**3/2-cost(Q,Q,d)
    check(test==F(".006912")-F(".1568")*d+F(".88")*d*d+d**3)
    check(test-(d-tangent)**2*(d+2*tangent)==
          F(".005888")-F(".1376")*d+F(".88")*d*d)
check(F(".1376")**2<4*F(".005888")*F(".88"))
check(2-3*g<0)
# Integral of 3z(b-z) from zero to b is b^3/2.
check(3*(half-F(1,3))==half)
print("Cubic identities, transfer constant and high-barrier sign passed.")

