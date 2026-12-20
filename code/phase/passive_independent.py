"""Independent finite arithmetic for the exclusion test.
CPython 3.12.16 + NumPy 2.3.5. Invoke with stream.z as the sole argument.
Rebuild the packed field, use full prefix and suffix sums for a row, and
compute the indivisible boundary cell directly from the positive triangle.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys,zlib
import numpy as np
N=36
D=10**8
K=32
R=16

def scores(path):
    p=np.frombuffer(zlib.decompress(path.read_bytes()),dtype='<i4')
    m=N*(N-1)
    if len(p)!=m*(m-1)//2: raise ValueError('length')
    mat=np.zeros((m,m),dtype=np.int64)
    mat[np.triu_indices(m,1)]=p
    H=np.zeros((N+1,N+1,N,N),dtype=np.int64)
    H[1:-1,1:-1]=(mat-mat.T).reshape(N-1,N,N-1,N).transpose(0,2,1,3)
    F=np.diff(H,axis=1)
    for i in range(1,N+1):
        for j in range(N):
            v=Q(3*i,2*N)-(Q(N,2*i) if i>j else Q(N*i,2*j*(j+1)))
            F[i,j]+=-(-D*v//1)
    mu=F[1:]+F[:-1]
    width=np.maximum(0,F[1:]-F[:-1])
    return mu-width,mu+width

def verify(path):
    L,U=scores(path)
    a,b=K*L,K*U
    # The signed endpoint size is less than 2^34 by the int32 source
    # and radial formula. Within-row sums before multiplication by R^2
    # have absolute value below 2^42. No fixed-width array ever sums
    # across rows, and all interval-square formulas use Python integers.
    after=np.cumsum((a+b)[::-1],axis=0)[::-1]-a-b
    total=0
    for t in range(K+1):
        v=np.maximum(0,((K-t)*L+t*U).transpose(2,3,0,1))
        before=2*(np.cumsum(v,axis=0)-v)
        full=np.maximum(2*v,a+b)
        u=np.where((a<v)&(v<b))
        gap=(b[u]-v[u]).astype(object)
        full[u]=2*v[u]-(-gap*gap//(b[u]-a[u]))
        # Every entry is the optimal value conditional on the pivot cell.
        pivot=before+after+full
        acc=0
        for j in range(N):
            # Integer part of the ceiling on the excluded region in
            # cell units, with the remaining fraction varying in s/R.
            if j>=24 or j<=6:
                first=0 if j>=24 else 24
                best=pivot[first:,j].max(0)
                acc+=sum(map(int,best.flat))*R**3
                continue
            i=30-j
            best=pivot[i+1:,j].max(0)*R**2
            e,f,y=a[i,j],b[i,j],v[i,j]
            fixed=(before[i,j]+after[i,j]+2*y)*R**2
            for s in range(1,R+1):
                # Left endpoint of the permitted tail in units 1/(2DKR).
                left=(R-s)*f+s*e
                gain=np.zeros_like(y)
                whole=(R*y<=left)
                gain[whole]=(left+R*f-2*R*y)[whole]*s
                mixed=(left<R*y)&(y<f)
                d=(f[mixed]-y[mixed]).astype(object)*R
                gain[mixed]=-(-d*d//(f[mixed]-e[mixed]))
                z=np.maximum(best,fixed+gain)
                acc+=sum(map(int,z.flat))
        total+=acc*(1 if t in (0,K) else 2)
    den=4*D*K*K*N**4*R**3
    print('Exclusion bound:',total,'/',den)
    if (total,den)!=(2471232742860947496173,2817928042905600000000):
        raise ValueError('unexpected result')

if __name__=='__main__':verify(Path(sys.argv[1]))
