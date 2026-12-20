"""Independent reconstruction of the upper bound from a packed antisymmetric
potential. Usage: python3 second.py /path/to/stream.z [N] [potential_scale].
CPython 3.12.16, NumPy 2.3.5. No optimizer required.
"""
import hashlib, math, sys, zlib
from itertools import product
from pathlib import Path
import numpy as np

def require(x):
    if not x:
        raise ValueError('failed arithmetic test')

def max_up(a,b,c,d):
    # Exact CDF polynomial integration. Degenerate intervals allowed.
    # All four endpoints are on the same integer lattice.
    # Return an upper integer on that lattice.
    A=max(1,b-a)
    B=max(1,d-c)
    bp=sorted({0,a,b,c,d})
    area=0
    for i in range(bp.index(0),len(bp)-1):
        l,r=bp[i:i+2]
        if l>=b:
            x=y=A
        elif r<=a:
            x=y=0
        else:
            x,y=l-a,r-a
        if l>=d:
            v=w=B
        elif r<=c:
            v=w=0
        else:
            v,w=l-c,r-c
        area+=(r-l)*(2*x*v+x*w+y*v+2*y*w)
    return bp[-1]-area//(6*A*B)

def audit(p,n,D):
    data=p.read_bytes()
    print('File SHA-256:', hashlib.sha256(data).hexdigest())
    # Rebuild the whole potential, with explicit zero boundary rows.
    M=n*(n-1)
    upper=np.frombuffer(zlib.decompress(data),dtype='<i4')
    require(len(upper)==M*(M-1)//2)
    mat=np.zeros((M,M),dtype=np.int64)
    mat[np.triu_indices(M,1)]=upper
    mat-=mat.T.copy()
    H=np.zeros((n+1,n+1,n,n),dtype=np.int64)
    H[1:n,1:n]=mat.reshape(n-1,n,n-1,n).transpose(0,2,1,3)
    diff=np.diff(H,axis=1)
    del H,mat
    require(diff.min()>=-2**32 and diff.max()<=2**32)
    # All radial face means are exact. Compute the second component
    # by swapping goods, then check the full finite-volume inequalities.
    Q=math.lcm(D,2*n,*[2*n*j*(j+1) for j in range(1,n)])
    G=diff.astype(object)*(Q//D)
    for i in range(1,n+1):
        for j in range(n):
            s=i*3*(Q//(2*n))
            if i>j:
                s-=n*(Q//(2*i))
            else:
                s-=n*i*(Q//(2*j*(j+1)))
            G[i,j]+=s
    require((G[0]==0).all() and (G[n]==Q).all())
    inc=np.diff(G,axis=0)
    target=3*(Q//n)
    div=inc+inc.transpose(1,0,3,2)
    require((div[0,0]==target-n*Q).all())
    div[0,0]+=n*Q
    require((div==target).all())
    del div,inc
    # Fold negative derivatives into the midpoint. Operate on every
    # ordered pair, so no bidder-diagonal multiplicity convention is used.
    lo=G[:-1].reshape(n*n,n*n)
    hi=G[1:].reshape(n*n,n*n)
    total=0
    decreasing=0
    for a,b in product(range(n*n),repeat=2):
        x,y=lo[a,b],hi[a,b]
        z,w=lo[b,a],hi[b,a]
        decreasing+=int(y<x)
        u,v=(x+y,x+y) if y<x else (2*x,2*y)
        r,s=(z+w,z+w) if w<z else (2*z,2*w)
        total+=max_up(u,v,r,s)
    denom=Q*n**4
    print('Positive divergence deficits:',n*n,'decreasing first-coordinate segments:',decreasing)
    print('Bound:',total,'/',denom)
    print('Ceiling in units of 10^-14:',-(-10**14*total//denom))
    return total,denom
if __name__=='__main__':
    audit(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 36,int(sys.argv[3]) if len(sys.argv)>3 else 10**8)
