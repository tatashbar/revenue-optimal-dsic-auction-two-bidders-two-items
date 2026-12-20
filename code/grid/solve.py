"""Small exact grids, with a pure-Python primal simplex and dual projection.
Usage: python3 solve.py 1 2 3. Each file has exact rational witnesses.
No claim of practical scalability is made.
"""
from fractions import Fraction as F
from itertools import product
import json
import sys
from pathlib import Path


def add_scaled(dest, src, factor=F(1)):
    for j, c in src.items():
        new = dest.get(j, 0) + factor*c
        if new:
            dest[j] = new
        else:
            dest.pop(j, None)


def dot(a, b):
    return sum(c*b[j] for j, c in a.items())


def model(n):
    # Coordinates are integers 1..n, actual values are those integers over n.
    # Use own-report-first indexing for both bidders. Item symmetry stores
    # x_2(t,w) as x_1(reverse(t),reverse(w)). u is invariant under this swap.
    ids, weight, cost = {}, {}, {}
    rows = {}

    def index(t, w, j):
        if j == 1 or (j == 2 and (t, w) > (t[::-1], w[::-1])):
            t, w = t[::-1], w[::-1]
        k = ('u' if j == 2 else 'x', *t, *w)
        return ids.setdefault(k, len(ids))

    def constraint(terms, b=0):
        r = {}
        for j, c in terms:
            if c:
                add_scaled(r, {j: F(c)})
        if r:
            rows[tuple(sorted(r.items()))] = F(b)

    types = list(product(range(1, n+1), repeat=2))
    for t, w in product(types, repeat=2):
        u = index(t, w, 2)
        x, y = index(t, w, 0), index(t, w, 1)
        for k, c in [(x, t[0]), (y, t[1]), (u, -n)]:
            weight[k] = weight.get(k, 0) + 2
            cost[k] = F(cost.get(k, 0) + 2*c)
        constraint([(u, n), (x, -t[0]), (y, -t[1])])
        constraint([(x, 1), (index(w, t, 0), 1)], 1)
        for s in types:
            constraint([(u, n), (index(s, w, 2), -n),
                        (x, s[0]-t[0]), (y, s[1]-t[1])])
    return list(ids), [weight[j] for j in range(len(ids))], cost, [
        (dict(a), b) for a, b in rows.items()]


def simplex(cost, rows):
    # Rows are basic = rhs - sum(coefficient * nonbasic).
    # Bland's rule handles the large number of zero RHS constraints.
    d = len(cost)
    basis = {d+i: (a.copy(), b) for i, (a, b) in enumerate(rows)}
    objective = cost.copy()
    while any(v > 0 for v in objective.values()):
        e = min(j for j, v in objective.items() if v > 0)
        _, i = min((b/a[e], i) for i, (a, b) in basis.items()
                   if a.get(e, 0) > 0)
        row, rhs = basis.pop(i)
        pivot = row.pop(e)
        row[i] = 1
        row = {k: c/pivot for k, c in row.items()}
        rhs /= pivot
        for j, (a, b) in basis.items():
            if e in a:
                coeff = a.pop(e)
                add_scaled(a, row, -coeff)
                basis[j] = a, b - coeff * rhs
        basis[e] = row, rhs
        add_scaled(objective, row, -objective.pop(e))
    x = [basis[j][1] if j in basis else F(0) for j in range(d)]
    # For an original variable with nonpositive reduced cost, that slack
    # is the multiplier of -x_j<=0. For a slack variable use its original row.
    dual = [(rows[j-d] if j >= d else ({j: F(-1)}, F(0)), -v)
            for j, v in sorted(objective.items()) if v]
    return x, dual


def least_norm(weight, cost, rows, target):
    """Minimize sum(weight[i]*x[i]^2)/2 with revenue numerator >= target."""
    rows = rows + [({j: F(-1)}, F(0)) for j in range(len(weight))]
    rows += [({j: -v for j,v in cost.items()}, -target)]
    # Active-set ascent on the dual. H is the inverse of the active
    # weighted Gram matrix and mu lists the active multipliers.
    active, mu, H = [], [], []
    while True:
        x = [F(0) for _ in weight]
        for j, lam in zip(active, mu):
            for k, c in rows[j][0].items():
                x[k] -= lam*c/weight[k]
        violation, new = max((dot(a, x)-b, j)
                             for j, (a,b) in enumerate(rows))
        if violation <= 0:
            return x, [(rows[j], t) for j, t in zip(active,mu) if t]
        a_new, b_new = rows[new]
        while True:
            # Increase the new multiplier while preserving old equalities.
            g = [sum(c*a_new.get(k, 0)/weight[k] for k,c in rows[j][0].items())
                 for j in active]
            d = [-sum(v*u for v,u in zip(row, g)) for row in H]
            schur = sum(c*c/weight[k] for k,c in a_new.items()) + sum(
                v*u for v,u in zip(d,g))
            if schur < 0:
                raise ArithmeticError('negative Schur complement')
            # mu_new is carried over after each blocking pivot.
            if len(mu) == len(active):
                mu.append(F(0))
            blockers = [(mu[i]/(-v), i) for i,v in enumerate(d) if v < 0]
            hit = violation/schur if schur else None
            if hit is not None and (not blockers or hit <= min(blockers)[0]):
                step = hit
                remove = None
            elif blockers:
                step, remove = min(blockers)
            else:
                raise ValueError('infeasible norm problem')
            for i,v in enumerate(d):
                mu[i] += v*step
            mu[-1] += step
            violation -= schur*step
            if remove is None:
                active.append(new)
                v = d + [F(1)]
                H = [r + [F(0)] for r in H] + [[F(0)]*len(v)]
                H = [[c+v[i]*v[j]/schur for j,c in enumerate(r)]
                     for i,r in enumerate(H)]
                break
            # A binding earlier row goes slack, retaining the new multiplier.
            t = remove
            H = [[c-r[t]*H[t][j]/H[t][t] for j,c in enumerate(r) if j!=t]
                 for i,r in enumerate(H) if i!=t]
            active.pop(t)
            mu.pop(t)


def serialize(x, dual):
    return {'primal': list(map(str,x)), 'dual': [
        [str(lam), str(rhs), [[j,str(c)] for j,c in sorted(a.items())]]
        for (a,rhs), lam in dual]}


def run(n, B):
    keys, weight, cost, rows = model(n)
    sol, dual = simplex(cost, rows)
    revenue = dot(cost, sol)/n**5
    if B > revenue:
        raise ValueError('target above grid maximum')
    proj, price = least_norm(weight, cost, rows, B*n**5)
    norm = sum(w*x*x for w,x in zip(weight,proj))/n**4
    data = {'n': n, 'target':str(B), 'variables':keys,
            'max':serialize(sol,dual), 'projection':serialize(proj,price)}
    Path(f'grid{n}.json').write_text(json.dumps(data, separators=(',', ':'))+'\n')
    print('n =', n, 'G_n =', revenue, 'B =', B, 'minimum squared norm =', norm,
          flush=True)


if __name__ == '__main__':
    for n in map(int,sys.argv[1:] or ['1','2']):
        run(n,F(5,6))
