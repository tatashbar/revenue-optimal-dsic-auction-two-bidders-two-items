"""Independent all-cell check of the unconditional M=A exclusion.
Run from the archive root with numpy==2.3.5. No bidder symmetry shortcut.
"""
import runpy
from itertools import product
from pathlib import Path
u = runpy.run_path(str(Path("upper")/"stream-audit.py"))
L,R = u['field'](36, "upper/stream.z")
cost,D,S = (u[k] for k in ('price','D','S'))
N = 36
def eligible(x,t,r):
    if x>=24:
        return True
    if t>=8 and t+r>=32:
        return False
    if r<24 and t+r<=27:
        return False
    return True
total=credit=0
for i,j,k,l in product(range(N),repeat=4):
    I,J,K,M = i*N+j,j*N+i,k*N+l,l*N+k
    v=(L[I][K],R[I][K])
    w=(L[J][M],R[J][M])
    x=(L[K][I],R[K][I])
    y=(L[M][J],R[M][J])
    z=cost(*v,*x)+cost(*w,*y)
    total+=z
    a,b,c,d = [sum(t) for t in (v,w,x,y)]
    e1,e2,e3,e4 = eligible(i,k,l),eligible(j,l,k),eligible(k,i,j),eligible(l,j,i)
    # Enumerate all nine assignments including each withholding choice.
    def best(a,b,c,d):
        return max(0,a*e1,b*e2,c*e3,d*e4,(a+d)*(e1 and e4),
                   (b+c)*(e2 and e3),(a+b)*(i+j>=28),(c+d)*(k+l>=28))
    if best(a,b,c,d) < max(0,a,c)+max(0,b,d):
        credit+=max(0,16*(z-2)-S*sum(best(*vals) for vals in product(v,w,x,y)))
if (16*total-credit,32*D*S*N**4)!=(47131748698677304253780768,53747712000000000000000000):
    raise ArithmeticError((total,credit))
print('Independent nine-assignment enumeration verifies the M = 2/3 exclusion.')
