"""Exact report-level deterministic auction and adversarial regression cases.

Run with check_lower.py and check_patch.py in the same directory. Coordinates
must be fractions, integers, or decimal strings for exact input. A pair of
rows returns each bidder's two 0/1 allocations and payment, in that order.
"""
from check_lower import A, b0, c, d, b, q, T, G, Q, check
from check_patch import E, L, W

EMPTY = (0, 0, Q(0))


def h(t):
    return t+c-E*max(0,1-(t-A)/W)


def inverse(z):
    if z <= h(A):
        return A
    if z >= A+W+c:
        return z-c
    return A+(z-h(A))*W/(W+E)


def menu(w, reciprocal=True):
    t, r, z = max(w), min(w), sum(w)
    safe = 1 if w[0] > w[1] else 0
    if t <= d:
        C = max(b0,z)
    elif t > A and r < L:
        C = h(t)
    else:
        C = max(z,t+c,G(t-q))
    jprice = inverse(z) if reciprocal else max(A,z-c)
    P = [max(A,x,min(x+q,jprice)) for x in w]
    if t > d:
        P[safe] = C-t+q
    return [EMPTY, (1,0,P[0]), (0,1,P[1]), (1,1,C)]


def utility(v, row):
    x,y,p = row
    return v[0]*x+v[1]*y-p


def retained(v,w,reciprocal=True):
    rows = menu(w, reciprocal)
    best = max(utility(v,row) for row in rows)
    return [EMPTY] if best==0 else [row for row in rows if utility(v,row)==best]


def auction(v,w):
    v,w = tuple(map(Q,v)),tuple(map(Q,w))
    check(len(v)==len(w)==2 and all(0<=x<=1 for x in v+w))
    for a in retained(v,w):
        for b_ in retained(w,v):
            if all(a[j]+b_[j]<=1 for j in (0,1)):
                return a,b_
    raise ValueError('no compatible selection')


def tests():
    v = Q('.56'),Q('.46')
    w = Q('.678'),Q('.1')
    check(retained(v,w,False)==[(1,1,h(w[0]))])
    check(retained(w,v,False)==[(1,0,sum(v)-c)])
    check(auction(v,w)==((1,1,h(w[0])),EMPTY))
    print('Without reciprocal raises:',retained(v,w,False),retained(w,v,False))
    print('Patched:',auction(v,w))

    vals=[Q(0),L,c,d,T,A,A+W,1-q,Q(1)]
    reports=[(x,y) for x in vals for y in vals]
    reports += [v,w,(d,b-d),(d,b0-d),(A,c-E),(A+W,c),(T,c)]
    reports += [(y,x) for x,y in reports[-7:]]
    # Fixed opponent. Check every sampled truth against every sampled report
    # using all distinct realized options, then sum around a nonlocal cycle.
    count = 0
    for w in reports:
        outcomes = []
        for v in reports:
            a,b_ = auction(v,w)
            check(utility(v,a)>=0 and utility(w,b_)>=0 and min(a[2],b_[2])>=0)
            check(auction(w,v)==(b_,a))
            outcomes.append(a)
            count += 1
        distinct=set(outcomes)
        check(all(utility(v,a)>=utility(v,r) for v,a in zip(reports,outcomes)
                  for r in distinct))
        cycle = [0,80,8,72,40,49,21,1]
        check(sum(utility(reports[i],outcomes[i])-utility(reports[i],outcomes[j])
                  for i,j in zip(cycle,cycle[1:]+cycle[:1]))>=0)
    print(count,'exact ordered profiles, menu deviations and cycle checks passed')


if __name__ == '__main__':
    tests()
