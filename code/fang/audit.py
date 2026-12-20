"""Independent polygon test on the actual own-type square.
Optional argument is the path to the verified Fang archive for menu comparison.
No sampled check in this file is used to infer an all-types inequality."""
from pathlib import Path
from itertools import pairwise
from random import Random
from sys import argv,path
from independent import A,a,b,c,d,q,T,U,F,u,jump,lam,conditional,b0

def menu(t,r):
    # First coordinate is the rival's high item (either orientation at ties).
    rows=[(0,0,F())]
    fee=lambda x:max(F(),lam*(u-x)) if x>=c else F()
    if t<=A and t+r<=b:
        P=A
        if t<=d:
            B=A
            C=max(t+r,b0)
        else:
            if t<=d+jump: k=c
            elif t<u+q: k=(t-q-lam*u)/(1-lam)
            else: k=t-q
            C=max(F(5,6)+3*k*k/4,t+r,k+r+q+fee(r))
            B=min(A,C-k)
    elif A<t<T and r<c:
        de=F(9,16)*(T-t)*(U-t)
        beta=(3*t-2)/(3*t-2+2*de)
        P,B,C=t,d+de,t+c+de
        rows.append((1,beta,t+beta*c))
    else:
        H=max(F(),t-a,r-a,t+r-b)
        C=H+b+fee(r)
        B=C-c-max(F(),t-d)
        P=C-c-max(F(),r-d)-fee(r)
    return rows+[(1,0,P),(0,1,B),(1,1,C)]

def clip(poly,a,b,c):
    if not poly:return []
    out=[]
    for (x,y),(u,v) in pairwise(poly+[poly[0]]):
        z=a*x+b*y-c
        w=a*u+b*v-c
        if z>=0:out.append((x,y))
        if (z>=0)!=(w>=0):
            s=z/(z-w)
            out.append((x+s*(u-x),y+s*(v-y)))
    return out

def polygon_sum(rows,tau):
    scaled=[(x,y,(1-tau)*p+tau*(x+y)) for x,y,p in rows]
    covered=rev=F()
    for a,b,p in scaled:
        poly=[(F(x),F(y)) for x,y in [(0,0),(1,0),(1,1),(0,1)]]
        for x,y,z in scaled:
            poly=clip(poly,a-x,b-y,p-z)
        if poly:
            area=sum((X*v-Y*u for (X,Y),(u,v) in pairwise(poly+[poly[0]])),F())/2
            assert area>=0
            rev+=p*area
            covered+=area
    assert covered==1
    return rev

def check_source(t,r,rows):
    # Official ties call item 2 scarce. At t=r a fee is impossible.
    official,name=source.seed.menu((t,r))
    reconstructed=[]
    for price,allocation,_ in official:
        assert price.s==0 or (price.r==F(4,3) and price.s==-F(1,3) and price.w==2)
        reconstructed.append((*allocation,b0 if price.s else price.r))
    assert sorted(rows)==sorted(reconstructed)
    return name

if __name__=="__main__":
    if len(argv)>1:
        path.insert(0,str(Path(argv[1])/'certificate'/'reserve_parameter'))
        import mechanism as source
    e=F(1,10**7)
    anchors=[F(),c,u,d,d+jump,u+q,A,a,T,1-q,b,F(1)]
    anchors+=[v+h for v in anchors for h in [-e,e] if 0<=v+h<=1]
    reports={(t,r) for t in anchors for r in anchors+[b-t,1+c-t] if 0<=r<=t}
    rng=Random(412)
    for _ in range(200):
        t,r=sorted([F(rng.randrange(10**6),10**6) for _ in range(2)],reverse=True)
        reports.add((t,r))
    branches=set()
    for t,r in sorted(reports):
        rows=menu(t,r)
        if len(argv)>1:branches.add(check_source(t,r,rows))
        for tau in (F(),F(83,10000)):
            assert polygon_sum(rows,tau)==conditional(t,r,tau)
    print('Exact polygon tests passed:',2*len(reports))
    if branches:print('Source menu branches checked:',', '.join(sorted(branches)))
