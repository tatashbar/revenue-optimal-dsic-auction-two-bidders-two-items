"""Diagnostic only. Deterministic low rule and ironed score at all N^4 centers."""
from check_upper import N,D,unpack,raw
from fractions import Fraction as F
from math import lcm
from itertools import product
import numpy as np
A,K,q,B0=map(F,['2/3','.442812','.189791','.861929'])
G=lambda x:F(5,6)+F(3,4)*x*x
d=G(K)-K
c=d-q
def prices(x,y):
    t,r=max(x,y),min(x,y)
    if t<=d:
        P=B=max(A,t+r-c)
        C=max(B0,t+r)
    else:
        P=max(A,t+min(q,max(0,r-c)))
        C=max(t+r,t+c,G(t-q))
        B=C-t+q
    return [0,P,B,C] if x>y else [0,B,P,C]
cells=list(product(range(N),repeat=2))
n=len(cells)
u=[F(2*i+1,2*N) for i in range(N)]
menus=[prices(u[i],u[j]) for i,j in cells]
L=lcm(2*N,*(v.denominator for r in menus for v in r))
if 4*L>=2**62:raise ValueError('precision')
P=np.array([[int(L*w) for w in r] for r in menus],dtype=np.int64)
V=np.array([[0,int(L*u[i]),int(L*u[j]),int(L*(u[i]+u[j]))] for i,j in cells],dtype=np.int64)
U=V[:,None,:]-P[None,:,:]
b=U.max(axis=2)
keep=np.where((b==0)[:,:,None],np.arange(4)==0,U==b[:,:,None])
chosen=np.full((n,n),-1,dtype=np.int8)
other=chosen.copy()
for a,f in product(range(4),repeat=2):
    if a&f:continue
    hit=(chosen==-1)&keep[:,:,a]&keep[:,:,f].T
    chosen[hit]=a; other[hit]=f
if chosen.min()<0:raise ValueError('capacity')
score=raw(unpack())
M=np.array([sum(score(i,j,k,l)) for i,j in cells for k,l in cells],dtype=np.int64).reshape(n,n)
for good,g in enumerate((M,M.reshape(N,N,N,N).transpose(1,0,3,2).reshape(n,n))):
    x=(chosen>>good)&1; y=(other>>good)&1
    tau=np.maximum(0,np.maximum(g,g.T))
    print('Good',good+1,'center counts in order: unused costly, sold at negative, sold below rival (nonnegative), exact best')
    paid=x*g+y*g.T
    masks=[(x+y==0)&(tau>0),paid<0,(x+y>0)&(paid>=0)&(paid<tau),paid==tau]
    print([int(np.count_nonzero(mask)) for mask in masks])
    print('total missed score units', [int(np.sum((tau-paid)[mask])) for mask in masks], 'unit 1/',4*D)
    if not np.all(sum(masks)==1):raise ValueError('slack')
print('zero utility count bidder 1:',int((b==0).sum()),'positive utility ties:',int((keep.sum(axis=2)>1).sum()))
# A violation with strict first-score comparisons on a single own line.
margin=M-np.maximum(0,M.T)
best=-1
for a in range(N-1):
    for b in range(a+1,N):
        gain=np.minimum(margin[a*N:(a+1)*N],-margin[b*N:(b+1)*N])
        if gain.max()>best:
            best=gain.max()
            j,w=np.unravel_index(gain.argmax(), gain.shape)
            found=(a,b,int(j),cells[w],M[a*N+j,w],M[w,a*N+j],M[b*N+j,w],M[w,b*N+j])
print('first-coordinate reversal with scores in units 1/',4*D)
print('low high other rival lowown lowopp highown highopp')
print(*found)
if best<=0: raise ValueError('no reversal')
