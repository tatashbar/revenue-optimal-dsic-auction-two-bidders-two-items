"""Exact polynomial and endpoint checks for the asymmetric projection.
Run with Python 3, without -O. Only the standard library is used.
This script does not check the incentive or measure arguments.
"""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run without Python optimization")
A = F(2, 3)
half = F(1, 2)
c = F(3, 2)
points = [F(i, 7) for i in range(6)]


def separate(p, b):
    return p * (1 - p) + b * (1 - b)


def J(p, b):
    return 2 * (p + b) - 1 - 3 * p * b


def premium(p, b, s):
    # Areas of X, Y and XY respectively.
    return (p * ((1 - p) * (b + s) - s**2 / 2)
            + b * ((1 - b) * (p + s) - s**2 / 2)
            + (p + b + s) * (1 - p - s) * (1 - b - s))


def discount(p, b, h):
    return (p * (1 - p) * (b - h) + b * (1 - b) * (p - h)
            + (p + b - h) * ((1 - p + h) * (1 - b + h) - h**2 / 2))


# These identities are polynomial, each variable has degree <= 5.
# Success at six distinct nodes per variable proves the identities
# by repeated univariate interpolation. Nodes need not be legal menus.
for p, b, h in product(points, repeat=3):
    assert J(p, b) == F(1, 3) - 3 * (A - p) * (A - b)
    q = (2 - c * (p + b)) * h**2
    assert premium(p, b, h) == separate(p, b) - J(p, b)*h - q + h**3
    assert discount(p, b, h) == separate(p, b) + J(p, b)*h - q - h**3/2
    assert premium(p, b, h) - separate(p+h, b+h) == (
        (3*p*b - 1)*h + c*(p+b)*h**2 + h**3)
    assert discount(A, A, h) == F(4, 9) + h/3 - h**3/2


def loss_bound(p, r, z, d):
    return ((2*p-1)*z - 3*p*(A-r)
            + (1 - 3*p + z*z + (1-2*z)**2/4)*d)


for p, r, z, d in product(points, repeat=4):
    b = r - d
    assert loss_bound(p, r, z, d) == (
        (2*p-1+z*d)*z + 2*b-1+d - J(p, b) + (1-2*z)**2*d/4)
    assert loss_bound(A-z*d, r, z, d) == (
        z/3 - 2*(A-r) - (1 + z*z - (1-2*z)**2/4 - 3*z*(A-b))*d)
    lhs = (3*p*r - 1 + c*(r-p)*d - d*d/2
           - (2*p-1)*(1-z) - (1-z*z)*d)
    upper = ((2*(p+(2*z-1)*d)-1)*z - 3*p*(A-r)
             + (-3*z*z+2*z-F(3, 4))*d - d*d/2)
    assert upper - lhs == c*(F(1, 6)-r+p)*d

assert F(7, 2)**2 < 4*F(409, 100)*F(3, 4)
assert F(166, 1000) < F(1, 6)


def V(x):
    g = F(5, 6) + F(3, 4)*x*x
    return discount(A, g-x, A-x)


def W(x):
    return x*(half-F(9, 4)*(A-x)**2)


delta = F(583, 1000)
left = F(57, 100)
for x in points:
    assert V(x) == (243*x**4 - 432*x**3 + 108*x*x + 236)/432
    assert W(x) == -(972*x**3 - 1296*x**2 + 216*x)/432
    h = 2*A-delta-x
    assert ((2916*x*x - 2592*x + 216)/432 + 3*h
            == -half + 3*(A-delta) + F(27, 4)*(A-x)**2)
assert -half + 3*(A-delta) + F(27, 4)*(A-left)**2 < 0
for x, target in [(left, F(17814899, 216000000000)),
                  (A, F(9813251, 54000000000))]:
    assert V(x)-discount(A, A, 2*A-delta-x) == target > 0
assert 1/(3*left) > delta
root_lower = F(8164, 10000)
assert root_lower**2 < F(2, 3)
credit = F(49, 1000)
assert min((root_lower-x)*W(x) for x in [half, A]) > credit
assert F(1, 36) + 2*F(166, 1000)**2/3 < credit

p, b, s, r, x = map(F, ['.57', '.59', '.07', '.65', '.58'])
p2, b2, c2 = map(F, ['.55', '.68', '1.205'])
old = premium(p, b, s) + discount(p2, b2, p2+b2-c2)
new = separate(p+s, r) + discount(x, b2, x+b2-c2)
assert new-old == -F(2117, 4000000)
print('Asymmetric projection polynomial identities and endpoints verified.')
