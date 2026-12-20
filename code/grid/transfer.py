"""Exact finite transfer of Section 2.2 for symmetric grid files.
The n=4 projection with L=1/2 is m=1 of Section 3.4.
No floating point, optimization or threshold sampling.
"""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from functools import lru_cache
import json

ZERO = Q(0)
def need(ok):
    if not ok:
        raise ArithmeticError('invalid finite transfer')

def clip(poly, abc):
    """Clip a counterclockwise polygon by a*x+b*y+c >= 0."""
    if not poly:
        return []
    a,b,c = abc
    out = []
    for P,R in zip(poly,poly[1:]+poly[:1]):
        e = a*P[0]+b*P[1]+c
        f = a*R[0]+b*R[1]+c
        if e>=0:
            out.append(P)
        if (e>0>f) or (e<0<f):
            out.append(tuple((e*y-f*x)/(e-f) for x,y in zip(P,R)))
    return out

def integrals(poly):
    """Area and first moments by oriented triangles with third vertex 0."""
    area = m = n = ZERO
    for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]):
        d = x*v-y*u
        area += d/2
        m += d*(x+u)/6
        n += d*(y+v)/6
    need(area>=0)
    return area,m,n

def build(file, L='1/2', mode='projection'):
    """Use a preverified symmetric witness (check.py). Return the report rule."""
    data=json.loads(Path(file).read_text())
    n=data['n']
    L=Q(L)
    need(0<L<1)
    a,c=1-L,1+Q(2,n)/L
    vals=dict(zip(map(tuple,data['variables']),map(Q,data[mode]['primal']),strict=True))
    types=list(product(range(1,n+1),repeat=2))
    def menu(w):
        planes={(ZERO,ZERO,ZERO)}
        for t in types:
            i=t+w
            j=i[1],i[0],i[3],i[2]
            x,y=vals['x',*i],vals['x',*j]
            u=vals['u',*min(i,j)]
            planes.add((x,y,u-(x*t[0]+y*t[1])/n))
        return sorted(planes)
    menus={w:menu(w) for w in types}
    @lru_cache(maxsize=4096)
    def average(v,w):
        X,Y=(a*s for s in v)
        box=[(X,Y),(X+L,Y),(X+L,Y+L),(X,Y+L)]
        mass = bx = by = H = ZERO
        for p in menus[w]:
            poly=box
            for q in menus[w]:
                if p!=q:
                    poly=clip(poly,tuple(i-j for i,j in zip(p,q)))
                    if not poly:
                        break
            A,M,N=integrals(poly)
            x,y,b=p
            mass += A
            bx += A*x
            by += A*y
            H += M*x+N*y+A*b
        need(mass==L*L)
        return bx/mass,by/mass,H/mass

    def overlaps(z,i):
        return max(ZERO,min(a*z+L,Q(i,n))-max(a*z,Q(i-1,n)))/L

    @lru_cache(maxsize=4096)
    def own(v,z):
        x = y = u = mass = ZERO
        for w in types:
            r = overlaps(z[0],w[0])*overlaps(z[1],w[1])
            if not r:
                continue
            b1,b2,H=average(v,w)
            x += r*b1/c
            y += r*b2/c
            u += r*(H-average((ZERO,ZERO),w)[2])/(a*c)
            mass += r
        p = v[0]*x+v[1]*y-u
        need(mass==1 and 0<=x<=1 and 0<=y<=1 and min(u,p)>=0)
        return x,y,p

    def auction(v,z):
        v,z=tuple(map(Q,v)),tuple(map(Q,z))
        need(len(v)==len(z)==2 and all(0<=t<=1 for t in v+z))
        b,d=own(v,z),own(z,v)
        need(all(b[j]+d[j]<=1 for j in range(2)))
        return b,d
    return auction

def realize(v,z,rows,seeds):
    """Section 1. Take independent uniforms on [0,1) as seeds."""
    v,z,seeds=[tuple(map(Q,p)) for p in (v,z,seeds)]
    need(len(seeds)==2 and all(0<=s<1 for s in seeds))
    out=[]
    for i,(t,row) in enumerate(zip((v,z),rows)):
        wins=tuple(int((0 if not i else rows[0][j])<=s<
                       (rows[0][j] if not i else rows[0][j]+rows[1][j]))
                   for j,s in enumerate(seeds))
        W=sum(t[j]*row[j] for j in (0,1))
        cash=ZERO if not W else row[2]*sum(t[j]*wins[j] for j in (0,1))/W
        need(0<=cash<=sum(t[j]*wins[j] for j in (0,1)))
        out.append((*wins,cash))
    return tuple(out)

def test():
    types=[(ZERO,ZERO),(ZERO,Q(1)),(Q(1),ZERO),(Q(1),Q(1)),
           (Q(1,2),Q(1,2)),(Q(1,5),Q(4,5)),(Q(4,5),Q(1,5))]
    for mode in ('projection','max'):
        rule=build(Path(__file__).with_name('grid4.json'),mode=mode)
        for z in types:
            for v in types:
                pair=rule(v,z)
                x,y,p=pair[0]
                for r in types:
                    X,Y,P=rule(r,z)[0]
                    need(v[0]*(x-X)+v[1]*(y-Y)>=p-P)
                def intervals(j):
                    A=pair[0][j]
                    B=A+pair[1][j]
                    return [(ZERO,A),(A,B-A),(B,1-B)]
                mean=[[ZERO]*3 for i in (0,1)]
                for (s,a),(t,b) in product(intervals(0),intervals(1)):
                    if not a*b:
                        continue
                    sample=realize(v,z,pair,(s,t))
                    for i in (0,1):
                        for j in range(3):
                            mean[i][j]+=a*b*sample[i][j]
                need(tuple(map(tuple,mean))==pair)
        print('Finite transfer and realization checked',mode,len(types)**2,'profiles')
if __name__=='__main__':
    test()
