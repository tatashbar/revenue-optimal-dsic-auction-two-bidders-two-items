"""Alternative check via integer prefix and suffix arrays. Pass path to stream.z.
Python 3.12.16, NumPy 2.3.5. No floating point or optimizer.
"""
from fractions import Fraction as Q
import sys, zlib
from pathlib import Path
import numpy as np

N=36
D=10**8
K=32

def verify(p):
    packed = np.frombuffer(zlib.decompress(p.read_bytes()), dtype='<i4')
    n=N*(N-1)
    if len(packed)!=n*(n-1)//2:
        raise ValueError('size')
    mat=np.zeros((n,n),dtype=np.int64)
    mat[np.triu_indices(n,1)]=packed
    full=np.zeros((N+1,N+1,N,N),dtype=np.int64)
    full[1:-1,1:-1]=(mat-mat.T).reshape(N-1,N,N-1,N).transpose(0,2,1,3)
    F=np.diff(full,axis=1)
    for i in range(1,N+1):
        for j in range(N):
            w=Q(3*i,2*N) - (Q(N,2*i) if j<i else Q(N*i,2*j*(j+1)))
            F[i,j]+=-(-D*w//1)
    # F is an int32 difference plus a radial term of size at most 2*10^9.
    # Endpoints after flattening have magnitude below 2^34. The largest
    # integer cumulative sum is bounded by 2^34 * K * 2 * N^4 * 2K < 2^67,
    # so accumulate only over i,k,s on fixed-width arrays. Use unbounded
    # integers for final sums over j,l and for quadratic gains.
    mean=F[1:]+F[:-1]
    radius=np.maximum(0,F[1:]-F[:-1])
    left=mean-radius
    right=mean+radius
    a,b=K*left,K*right
    suffix=np.cumsum(a[::-1]+b[::-1],axis=0)[::-1]-a-b
    scores=np.zeros((N,N),dtype=np.int64)
    for r in range(K+1):
        v=np.maximum(0,((K-r)*left+r*right).transpose(2,3,0,1))
        prefix=2*(np.cumsum(v,axis=0)-v)
        mid=np.maximum(2*v,a+b)
        where=np.where((a<v)&(v<b))
        gap=(b[where]-v[where]).astype(object)
        mid[where]=2*v[where]-(-gap**2//(b[where]-a[where]))
        M=(prefix+mid+suffix).max(axis=0).sum(axis=1)
        scores+=M*(1 if r in (0,K) else 2)
    total=sum(map(int,np.minimum(scores,scores.T).flat))
    print('Unidirectional',sum(map(int,scores.flat)))
    print('Bidirectional',total,'/',4*D*K*K*N**4)
    if total!=603986813144257826: raise ValueError('different numerator')
if __name__=='__main__':
    verify(Path(sys.argv[1]))
