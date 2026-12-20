"""Tiny exact checks by enumerating every possible row threshold on signed grids.
Run next to path.so and path-audit.so. Python 3.12, no external packages.
"""
from itertools import product
from ctypes import CDLL,c_int64,c_int,POINTER
from pathlib import Path
from random import Random

def impl(name):
    lib=CDLL(str(Path(__file__).resolve().with_name(name+'.so')))
    lib.path.argtypes=[c_int]*4+[POINTER(c_int64)]
    lib.path.restype=c_int64
    return lib.path

def brute(n,k,a,b,data):
    # Independent enumeration, no path theorem or dynamic programming.
    m=n*k
    A,B={},{}
    for x,y in product(range(m),repeat=2):
        f,g,h,i=data[4*(x//k*n+y//k):][:4]
        A[x,y]=f*(k-(x%k+a))+g*(x%k+a)
        B[x,y]=h*(k-(y%k+b))+i*(y%k+b)
    out=0
    for starts in product(range(m+1), repeat=m):
        row=sum(A[x,y] for (x,y) in A if x>=starts[y])
        col=0
        for x in range(m):
            first=1+max((y for y in range(m) if x>=starts[y]),default=-1)
            col+=max(sum(B[x,y] for y in range(r,m)) for r in range(first,m+1))
        out=max(out,row+col)
    return out

if __name__=='__main__':
    f,g=impl('path'),impl('path-audit')
    def trial(n,k,a,b,data):
        arr=(c_int64*len(data))(*data)
        vals=brute(n,k,a,b,data),f(n,k,a,b,arr),g(n,k,a,b,arr)
        if len(set(vals))!=1:
            raise ArithmeticError((n,k,a,b,data,vals))
    for signs in product((-1,1),repeat=8):
        trial(2,1,0,0,[z for v in signs for z in (v,v)])
    print('All 256 signed 2 by 2 cases passed')
    rng=Random(20261219)
    for n,k in ((3,1),(1,3),(4,1),(2,2)):
        for _ in range(16):
            data=[rng.randrange(-10,11) for _ in range(4*n*n)]
            for a,b in product((0,1),repeat=2):
                trial(n,k,a,b,data)
    print('256 additional arrays and offset choices passed')
