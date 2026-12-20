"""Independent upper bound evaluator. Python 3.12.16 and NumPy 2.3.5.

Usage: python stream-audit.py path/to/stream.z [N]
A rational radial check and integer-only max integration use no optimizer.
"""
from fractions import Fraction as F
from pathlib import Path
import sys,zlib
import numpy as np

D=10**8
S=10**10

def radial(n,i,j):
    if i==0:
        return F(0)
    # Integrate over the jth transverse interval of width 1/n
    r=F(i,n)
    I=(1/r if i>j else r*n*(F(n,j)-F(n,j+1)))
    return (3*r-I)/2

def field(n,path):
    a=np.asarray([[radial(n,i,j) for j in range(n)] for i in range(n+1)],dtype=object)
    if not all(a[0,:]==0) or not all(a[n,:]==1):
        raise ArithmeticError('boundary')
    dif=n*(a[1:]-a[:-1])
    div=dif+dif.T
    div[0,0]+=n*n
    if not np.all(div==3):
        raise ArithmeticError('radial divergence')
    m=n*(n-1)
    h=np.zeros((m,m),dtype=np.int64)
    packed=np.frombuffer(zlib.decompress(Path(path).read_bytes()),dtype='<i4')
    if len(packed)!=m*(m-1)//2:
        raise ValueError('length mismatch')
    h[np.triu_indices(m,1)]=packed
    h=h-h.T
    h=h.reshape(n-1,n,n-1,n).transpose(0,2,1,3)
    b=np.zeros((n+1,n+1,n,n),dtype=np.int64)
    b[1:-1,1:-1]=h
    f=b[:,1:]-b[:,:-1]
    diff=f[1:]-f[:-1]
    if np.any(diff+diff.transpose(1,0,3,2)) or f[0].any() or f[-1].any():
        raise ArithmeticError('stream')
    # This ceil is an integration upper estimate, not a divergence claim.
    f+=np.asarray([[x.__ceil__() for x in row] for row in D*a],dtype=np.int64)[:,:,None,None]
    w=f[1:]-f[:-1]
    w[w<0]=0
    mean2=f[1:]+f[:-1]
    return [(mean2+sign*w).reshape(n*n,n*n).tolist() for sign in (-1,1)]

def K(u,v):
    if u<=0 or v<=0:
        return 0
    return u*u*(3*v-u) if u<v else v*v*(3*u-v)

def price(a,b,c,d):
    # E(max(A+,B+)) = E(A+) + E(B+) - integral of the joint survivor.
    # Inputs are integer endpoints after ironing, in units of 1/(2D).
    if a==b or c==d:
        if c==d:
            a,b,c,d=c,d,a,b
        x=max(a,0)
        if c==d:
            return S*max(x,c)
        return S*x - (-(max(0,d-x)**2-max(0,c-x)**2)*S//(2*(d-c)))
    rem=K(b,d)-K(a,d)-K(b,c)+K(a,c)
    num=(3*(d-c)*(max(0,b)**2-max(0,a)**2)
         +3*(b-a)*(max(0,d)**2-max(0,c)**2)-rem)
    return -(-num*S//(6*(b-a)*(d-c)))

def check(n,path):
    if not 2<=n<=1000:
        raise ValueError('unsupported size')
    L,R=field(n,path)
    total=sum(price(L[i][j],R[i][j],L[j][i],R[j][i])
              for i in range(n*n) for j in range(n*n))
    den=n**4*D*S
    print('upper', total,'/',den)
    print('ceiling times 1e14',-(-total*10**14//den))
    if n==36 and total!=1474642306458459716476385:
        raise ArithmeticError('unexpected total for the frozen 36-grid certificate')
    return total,den

if __name__=='__main__':
    check(int(sys.argv[2]) if len(sys.argv)>2 else 36,sys.argv[1])
