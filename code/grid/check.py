"""Check exact tiny-grid revenue and norm certificates. No solver imports."""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def require(flag, message):
    if not flag:
        raise ValueError(message)


def check(path):
    data = json.loads(Path(path).read_text())
    n = data['n']
    B = F(data['target'])
    require(type(n) is int and n > 0 and B == F(5, 6), 'unexpected inputs')
    index = {tuple(name): j for j,name in enumerate(data['variables'])}
    d = len(index)
    require(d == len(data['variables']), 'duplicate variable names')
    weights, revenue = [0]*d, [0]*d
    inequalities = set()

    def record(terms, rhs=0):
        coefficients = {}
        for j,value in terms:
            coefficients[j] = coefficients.get(j, 0)+value
        inequalities.add((tuple(sorted((j,v) for j,v in coefficients.items() if v)),
                          rhs))

    # Generate all joint profiles and both bidders explicitly, then identify
    # equal variables under simultaneous item permutation and bidder swaps.
    def variables(t, w):
        a = t+w
        b = (t[1],t[0],w[1],w[0])
        return (index[('x',)+a], index[('x',)+b], index[('u',)+min(a,b)])

    T = list(product(range(1,n+1),repeat=2))
    for first,second in product(T,repeat=2):
        sides = [(first,second),(second,first)]
        for j in (0,1):
            record([(variables(t,w)[j],1) for t,w in sides], 1)
        for t,w in sides:
            x,y,u = variables(t,w)
            for key, coeff in zip((x,y,u), (*t,-n)):
                weights[key] += 1
                revenue[key] += coeff
                record([(key,-1)])
            record([(x,-t[0]), (y,-t[1]), (u,n)])
            for r in T:
                f,g,h = variables(r,w)
                record([(u,-n),(h,n),(f,t[0]-r[0]),(g,t[1]-r[1])])
    require(all(weights), 'nonexistent variable')
    for label in ('max','projection'):
        if label == 'projection':
            record([(j,-c) for j,c in enumerate(revenue)], -B*n**5)
        primal = list(map(F, data[label]['primal']))
        require(len(primal)==d, 'wrong length')
        for row,b in inequalities:
            require(sum(c*primal[j] for j,c in row) <= b, 'primal infeasibility')
        total = sum(c*v for c,v in zip(revenue,primal))/n**5
        target = list(revenue) if label == 'max' else [
            -v*w for v,w in zip(primal,weights)]
        for price,b,row in data[label]['dual']:
            a = tuple((j,F(c)) for j,c in row)
            lam = F(price)
            require(lam >= 0 and (a,F(b)) in inequalities, 'invalid dual row')
            require(sum(c*primal[j] for j,c in a)==F(b), 'inactive dual row')
            for j,c in a:
                target[j] -= lam*c
        require(all(c==0 for c in target), 'stationarity failed')
        if label == 'max':
            optimum = total
        else:
            norm = sum(v*v*w for v,w in zip(primal,weights))/n**4
    print('verified n =', n, 'G_n =', optimum, 'B =', B,
          'minimum squared norm =', norm)


if __name__ == '__main__':
    for name in sys.argv[1:] or sorted(Path('.').glob('grid*.json')):
        check(name)
