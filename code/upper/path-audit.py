from check_upper import N,D,unpack,raw
from ctypes import CDLL,c_int,c_int64,POINTER
from pathlib import Path
from itertools import product
from array import array
import sys

lib=CDLL(str(Path(__file__).resolve().with_name("path-audit.so")))
lib.path.argtypes=[c_int]*4+[POINTER(c_int64)]
lib.path.restype=c_int64

def prepare():
    score=raw(unpack())
    rows=[]
    maximum=0
    for j in range(N):
        for l in range(j,N):
            block=array('q')
            for i,k in product(range(N),repeat=2):
                block.extend(score(i,j,k,l))
                block.extend(score(k,l,i,j))
            maximum=max(maximum,max(block),-min(block))
            rows.append((1 if j==l else 2,block))
    return rows,maximum

def joint(rows,maximum,K):
    if not 1<=K<=512 or 2*maximum*K*(N*K)**2>=2**63:
        raise ValueError('overflow risk')
    total=0
    for weight,row in rows:
        arr=(c_int64*len(row)).from_buffer(row)
        total+=weight*sum(lib.path(N,K,a,b,arr) for a,b in product(range(2),repeat=2))
    den=4*D*N**4*K**3
    if K == 64 and (total,den) != (154619366160837650896,176120502681600000000):
        raise ArithmeticError('unexpected joint bound')
    print(K,total,den,-(-total*10**14//den),flush=True)

if __name__=='__main__':
    r,m=prepare()
    for K in map(int, sys.argv[1:] or ['64']):
        joint(r,m,K)
