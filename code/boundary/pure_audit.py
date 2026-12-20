"""Independent verification using piecewise polynomial integration and physical
coordinate indexing throughout. CPython 3.12, no packages."""
import sys,zlib
from array import array
from pathlib import Path
from itertools import product
Q=10**6
N=36
U=10**10
cells=range(N)
V=array('i')
V.frombytes(zlib.decompress(Path(__file__).with_name('pure.z').read_bytes()))
if sys.byteorder=='big':V.byteswap()
stride=(N-1)**2*N**2
if V.itemsize!=4 or len(V)!=2*stride:raise ValueError()
def H(z,i,j,k,l):
    if 0<i<N and 0<j<N:
        return V[stride*z+N*N*((i-1)*(N-1)+(j-1))+N*k+l]
    return 0
def b(i,j):
    if i==0:return 0
    u,v=(1,i) if j<i else (i,j*(j+1))
    num=(3*i*v-N*N*u)*Q
    return (num+2*N*v-1)//(2*N*v)
B=[[b(i,j) for j in cells] for i in range(N+1)]
def segment(a,c):return (2*a,2*c) if c>=a else (a+c,a+c)
def scores(z,i,j,k,l):
    a=H(z,i,j,k,l); b=H(z,i+1,j,k,l)
    c=H(z,i,j+1,k,l); d=H(z,i+1,j+1,k,l)
    X=segment(B[i][j]+c-a,B[i+1][j]+d-b)
    Y=segment(B[j][i]+a-b,B[j+1][i]+c-d)
    return X,Y
def integrate(A,B):
    a,b=A
    c,d=B
    # Product of CDFs integrated over breakpoints using weights 1,4,1
    m=max(0,b,d)
    if m==0:return 0
    pieces=sorted({0,m,*[v for v in (a,b,c,d) if 0<v<m]})
    D=max(1,b-a)*max(1,d-c)
    v=0
    for l,r in zip(pieces,pieces[1:]):
        x,y=(max(1,b-a),)*2 if l>=b else ((0,0) if r<=a else (l-a,r-a))
        u,w=(max(1,d-c),)*2 if l>=d else ((0,0) if r<=c else (l-c,r-c))
        v+=(r-l)*(x*u+y*w+(x+y)*(u+w))
    return m*U-U*v//(6*D)
def mean(a):return U*(a[0]+a[1])//2
x=y=0
for i,j,k,l in product(cells,repeat=4):
    a,b=scores(0,i,j,k,l)
    c,d=scores(1,k,l,i,j)
    if i>=30 and i>k and k+l+2<=i+18:x+=mean(a)
    elif k>=30 and i<k and i+j+2<=k+18:x+=mean(c)
    else:
        if k>=30 and l<7 and i<k:a=(0,0)
        x+=integrate(a,c)
    if k>=30 and l<7 and j>=18:y+=mean(b)
    else:
        if k>=30 and j<18 and (l<7 or i+j+2<=k+18):b=(0,0)
        if i>=30 and l<18 and k+l+2<=i+18:d=(0,0)
        y+=integrate(b,d)
print(x,y,x+y,'/',2*N**4*Q*U)
if (x,y)!=(14722832959041787726772,14734029931794726089849):raise ValueError()
