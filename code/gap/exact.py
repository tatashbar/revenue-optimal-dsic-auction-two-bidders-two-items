"""Small rational checks for the price changes. Uses only the standard library."""
from fractions import Fraction as Q
A, half = Q(2,3), Q(1,2)
def check(test):
    if not test:
        raise ArithmeticError("identity or strict margin failed")

# Evaluate the area inequality at s=A, isolating constant and slope.
joint=2*A-1+Q(1,16)
intercept=half*(2*A-1)/joint-(A-half)
slope=1/joint
check((intercept,slope)==(Q(29,114),Q(48,19)))
print("Propagation intercept and slope",intercept,slope)

# d <= 1/3, L > 19/100 by squaring
check((2-3*Q(19,100))**2>2)
check(Q(3,2)*Q(19,100)-5*Q(1,40)>0)
check((Q(1,3)-Q(1,120))/12 > Q(1,72))
check(Q(22,100)+Q(2,15)<half)
check((2-3*Q(1,5))**2<2)
check(Q(21,100)-Q(1,5)>=Q(1,100))
print("Strip and limiting surplus margins passed")

# Premium exclusion polynomials, with continuity at their common endpoint
p=Q(17,60)
def first(k):
    return -Q(1,3)-3*k*k/2+Q(51,32)*k
def second(k):
    return (2-3*k)*Q(19,20)-Q(5,3)+3*k*k/2+Q(51,32)*k
check(Q(51,32)-3*p>0)
check(first(p)==second(p)==-Q(7,3200))
check(second(Q(9,20))==-Q(271,9600))
print("Premium exclusion endpoints", first(p),second(Q(9,20)))

# A concrete nonzero gap allowed by the schedule conditions alone
c=Q(5,6)
def q(x):
    return x+(x-A)*(1-x)
def derivative(x):
    return 2+A-2*x
d=q(c)-c
check(q(A)==A and q(Q(1))==1 and derivative(Q(1))>0)
check(derivative(c)==1 and d==Q(1,36)<Q(2,15))
print("Schedule-only test, maximum", d)

# Isolate the conditional tie and check the revenue difference independently.
P,B=Q(9,10),Q(2,5)
def tie(z):
    return z*(1-3*P*B)-3*(P+B)*z*z/2-z**3+(half-B-z)**2
def premium(z):
    x,y=P+z,B+z
    return (P*((1-P)*y-z*z/2)+B*((1-B)*x-z*z/2)
            +(P+B+z)*(1-x)*(1-y))
def separate(z):
    return (P+z)*(1-P-z)+Q(1,4)
# Each side is cubic or lower, so four values suffice.
for z in map(Q,['0','1/40','1/20','1/10']):
    check(separate(z)-premium(z)==tie(z))
a,b=Q(0),Q(1,10)
check(tie(a)>0>tie(b) and P*B>Q(1,3))
for _ in range(50):
    m=(a+b)/2
    if tie(m)>0: a=m
    else: b=m
check(tie(a)>0>=tie(b))
print('Conditional tie between',a,b)
