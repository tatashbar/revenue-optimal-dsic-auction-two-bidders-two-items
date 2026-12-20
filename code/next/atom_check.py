"""Exact Bernstein checks on the final two polynomials. Standard library."""
from fractions import Fraction as F
from math import comb

def bernstein(p, a, b):
    # p in increasing powers. Substitute a + (b-a)*s and expand into
    # B_{k,n}(s) = C(n,k) s^k (1-s)^(n-k), 0<=s<=1.
    n = len(p)-1
    w = [sum(p[i]*comb(i,j)*a**(i-j)*(b-a)**j
             for i in range(j,n+1)) for j in range(n+1)]
    return [sum(F(comb(k,j),comb(n,j))*w[j]
                for j in range(k+1)) for k in range(n+1)]

U = F(472,1000)
L0 = F(195,1000)
A = F(2,3)
poly = [-F(39,1000),-F(13,200),F(201,200),-2,F(9,8)]
assert max(bernstein(poly,F(0),U)) < 0
# d^2 (-1/4 + 3(A-d)^2/4 + 2d/3 - 3d^2/8) - L0/36
I = [-L0/36,0,F(1,12),-F(1,3),F(3,8)]

def tail(d):
    # z*(1-z - 3/2*((1-z)^2-l^2)) -
    # (l+z-U)*(z+(1-3z)*(1-z-l))
    l = A-d
    w = l-U
    return [-w*(1-l),
            -F(1,2)+F(3,2)*l*l-(1-l)+3*w*(1-l),
            2+3*(1-l)-3*w,
            -F(9,2)]

n, m = 24, 32
best = -1
for k in range(n):
    a = F(1,15)+(U-F(1,15))*k/n
    b = F(1,15)+(U-F(1,15))*(k+1)/n
    bound = max(bernstein(I,a,b))
    for j in range(m):
        x = a+(U-a)*j/m
        y = a+(U-a)*(j+1)/m
        u = bernstein(tail(a),x,y)
        v = bernstein(tail(b),x,y)
        bound += (y-x)*sum(max(0,r,s) for r,s in zip(u,v))/4
    best = max(best,bound)
print('upper bound', best, float(best))
assert best < -F(3,10000)
