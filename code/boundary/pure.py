"""Exact stream certificate excluding a high price barrier. Standard library only."""
import zlib,sys
from pathlib import Path
from itertools import product
from array import array
N=36
K=30
S=10**10
D=10**6

def read():
    a=array('i')
    a.frombytes(zlib.decompress(Path(__file__).with_name("pure.z").read_bytes()))
    if sys.byteorder!='little':a.byteswap()
    if a.itemsize!=4 or len(a)!=2*(N-1)**2*N**2:raise ValueError('wrong shape')
    def field(z,i,j,k,l):
        if i in (0,N) or j in (0,N):return 0
        return a[z*(N-1)**2*N**2+(((i-1)*(N-1)+j-1)*N+k)*N+l]
    return field

def base(i,j):
    if i==0:return 0
    p,q=(1,i) if i>j else (i,j*(j+1))
    return -((N*N*p-3*i*q)*D//(2*N*q))

def endpoints(h):
    b=[[base(i,j) for j in range(N)] for i in range(N+1)]
    def pair(i,j,k,l):
        a=b[i][j]+h(i,j+1,k,l)-h(i,j,k,l)
        c=b[i+1][j]+h(i+1,j+1,k,l)-h(i+1,j,k,l)
        return (a+c,a+c) if c<a else (2*a,2*c)
    return pair

def upper(a,b,c,d):
    # Integral of the product of two affine CDFs on the positive half-axis.
    if b<d:a,b,c,d=c,d,a,b
    if b<=0:return 0
    l=max(0,a,c)
    if l>=b:return b*S
    t=max(l,d)
    num=(b-t)*(b+t-2*a)
    den=2*(b-a)
    if l<d:
        w=d-l
        num=3*(d-c)*num+w*(6*(l-a)*(l-c)+3*w*(l-a+l-c)+2*w*w)
        den*=3*(d-c)
    return b*S-S*num//den

def status(i,j,k,l,Y,bidder):
    # Bidder 0 has the separate menu at high first and low second rival values.
    if bidder==0 and not Y and k>=K and l<7 and i<k:return -1
    if bidder==0 and Y and l>=K and k<7:return 1 if i>=18 else -1
    if not Y and i>=K and i>k and k+l+2<=i+18:return 1
    if not Y and k>=K and i<k and i+j+2<=k+18:return -1
    if Y and l>=K and i<18 and i+j+2<=l+18:return -1
    return 0

def total(h,Y):
    z=0
    F=endpoints(lambda i,j,k,l:h(0,i,j,k,l))
    G=endpoints(lambda i,j,k,l:h(1,i,j,k,l))
    for i,j,k,l in product(range(N),repeat=4):
        u=status(i,j,k,l,Y,0)
        v=status(k,l,i,j,Y,1)
        if u==v==1:raise ValueError('both awards')
        if u==1:z+=S*sum(F(i,j,k,l))//2
        elif v==1:z+=S*sum(G(k,l,i,j))//2
        else:
            a,b=F(i,j,k,l) if u==0 else (0,0)
            c,d=G(k,l,i,j) if v==0 else (0,0)
            z+=upper(a,b,c,d)
    return z

if __name__=='__main__':
    H=read()
    x=total(H,False)
    y=total(lambda z,i,j,k,l:-H(z,j,i,l,k),True)
    den=2*N**4*S*D
    print('numerators:',x,y)
    print('total:',x+y,'/',den, 'ceiling in 10^-14 units:',-(-(x+y)*10**14//den))
    if 10**14*(x+y)>=87697648305164*den:raise ValueError('certificate insufficient')
