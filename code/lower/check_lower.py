"""Exact integral of the deterministic menu. Python 3, standard library only.

All prices are in untransformed units. At strip endpoints, the interpolated
polynomial is its one-sided extension. Adjacent extensions can differ at t=d.
No samples of report profiles are used to infer feasibility or IC.
"""
from fractions import Fraction as Q
from functools import lru_cache

A, kappa, q, b0 = map(Q, ['2/3', '.442812', '.189791', '.861929'])


def G(x):
    return Q(5, 6) + Q(3, 4)*x*x


d = G(kappa)-kappa
c, T, u = d-q, kappa+q, 1-q
b = A+c


def check(condition):
    if not condition:
        raise ValueError('exact check failed')


check(0 < c < kappa < d < T < A < u < b0 < 1 < b < 2*d)
check(G(c) < 2*d and G(A-q) < b and G(1-q) < 1+c)
check(G(T-q) == T+c and 0 < q < d and A-q < d)
check(d+q < 1 and b0 < 2*A and d+q < 2*d)


@lru_cache(None)
def quadrature(n):
    # Integrals of Lagrange basis polynomials at j/n, j=0,...,n.
    x = [Q(j, n) for j in range(n+1)]
    weights = []
    for t in x:
        p = [Q(1)]
        for s in x:
            if s != t:
                p = [(a-s*b)/(t-s) for a, b in zip([0]+p, p+[0])]
        weights.append(sum(a/(j+1) for j, a in enumerate(p)))
    rule = list(zip(x, weights))
    for k in range(n+1):
        check(sum(w*t**k for t, w in rule) == Q(1, k+1))
    return rule


def J(a, b, f, degree=4):
    check(a <= b)
    return (b-a)*sum(w*f(a+(b-a)*t) for t, w in quadrature(degree))


def R(P, B, C):
    # Singleton and bundle demand areas from their utility comparisons.
    check(0 <= P <= 1 and 0 <= B <= 1 and max(P, B) <= C <= P+B)
    return (P*(1-P)*(C-P) + B*(1-B)*(C-B)
            + C*((1-C+P)*(1-C+B)-(P+B-C)**2/2))


def low(z):
    price = max(A, z-c)
    return min(z, 2*d-z)*R(price, price, max(b0, z))/2


def middle(t):
    m, r = max(c, G(t-q)-t), b-t
    check(0 < m <= r <= d <= t)
    return (m*R(A, m+q, t+m)
            + J(m, r, lambda y: R(A, y+q, t+y))
            + J(r, d, lambda y: R(t+y-c, y+q, t+y))
            + J(d, t, lambda y: R(t+q, y+q, t+y)))


def high(t):
    r, l = min(d, 1+c-t), min(t, u)
    check(c <= r <= d <= l <= t)
    return (c*R(t, d, t+c)
            + J(c, r, lambda y: R(t+y-c, y+q, t+y))
            + J(r, d, lambda y: R(1, y+q, t+y))
            + J(d, l, lambda y: R(l+q, y+q, t+y))
            + J(l, t, lambda y: R(1, 1, t+y)))


def revenue(n):
    cuts = [Q(0), d, b0, b, 2*d]
    return 4*(sum(J(a, e, low, n) for a, e in zip(cuts, cuts[1:]))
              + J(d, T, middle, n) + J(T, A, middle, n)
              + J(A, u, high, n) + J(u, Q(1), high, n))


if __name__ == '__main__':
    value = revenue(8)
    check(value == revenue(10))
    print('d, c, b =', d, c, b)
    print('revenue =', value)
    scale = 10**20
    print('floor(10^20 * revenue) =', value*scale//1)
    check(value*scale//1 == 87697507707142297244 and value*scale % 1 != 0)
    check(Q('.876975077071') < value < Q('.876975077072'))
