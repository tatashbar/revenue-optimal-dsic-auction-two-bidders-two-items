"""Exact rational report evaluator for the 64-section deterministic lower bound.
It does not evaluate the infinite limiting optimum. Use pairs of fractions,
integers or decimal strings in [0,1]. The two returned triples give allocation
of each item and payment for each of the two bidders.
"""
from profile import A, c, d, q, b0, L, knots, heights, height, Q, check
from check_lower import G
from menu_test import EMPTY, utility
from bisect import bisect_left
edges=[A+x+c-e for x,e in zip(knots,heights)]
check(all(a<b for a,b in zip(edges,edges[1:])))
def pi(z):
    if z<=edges[0]:return A
    if z>=edges[-1]:return z-c
    i=bisect_left(edges,z)-1
    return A+knots[i]+(z-edges[i])*(knots[i+1]-knots[i])/(edges[i+1]-edges[i])
def menu(z):
    t,r,s=max(z),min(z),sum(z)
    base=pi(s)
    P=[max(A,x,min(x+q,base)) for x in z]
    if t<=d:
        C=max(b0,s)
    else:
        C=t+c-height(t-A) if t>A and r<L else max(s,t+c,G(t-q))
        P[1 if z[0]>z[1] else 0]=C-t+q
    return [EMPTY,(1,0,P[0]),(0,1,P[1]),(1,1,C)]
def choices(v,z):
    rows=menu(z)
    best=max(utility(v,row) for row in rows)
    return [EMPTY] if best==0 else [row for row in rows if utility(v,row)==best]
def auction(v,z):
    v,z=tuple(map(Q,v)),tuple(map(Q,z))
    check(len(v)==len(z)==2 and all(0<=x<=1 for x in v+z))
    for a in choices(v,z):
        for b in choices(z,v):
            if a[0]+b[0]<=1 and a[1]+b[1]<=1:return a,b
    raise ValueError('incompatible menus')
if __name__=='__main__':
    for x,z in zip(knots,edges):
        check(pi(z)==A+x)
    types=[(Q(i,5),Q(j,5)) for i in range(6) for j in range(6)]
    types+=[(A+x,y) for x in knots[::4] for y in [Q(0),L,c]]
    types+=[(d,d),(d,L),(A,c),(A,d),(c,A),(1-q,1),(Q('.56'),Q('.46')),(Q('.678'),Q('.1'))]
    for z in types:
        pairs=[auction(v,z) for v in types]
        offered={a for a,_ in pairs}
        for v,(a,b) in zip(types,pairs):
            check(min(utility(v,a),utility(z,b),a[2],b[2])>=0)
            check(all(utility(v,a)>=utility(v,x) for x in offered))
    print(len(types)**2,'ordered profiles and all induced nonlocal deviations passed')
    print('Example',auction(('.56','.46'),('.678','.1')))
