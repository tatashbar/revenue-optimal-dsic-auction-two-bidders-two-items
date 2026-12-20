"""Exact check of the excluded endpoint M=2/3.
Pass the directory containing check_upper.py and its original stream.z.
The endpoint scores are four times the old units on each subrectangle.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(sys.argv[1] if len(sys.argv)>1 else 'upper').resolve()))
from check_upper import raw,unpack,N,D,S,cost
from itertools import product
def test():
    f=raw(unpack())
    assert N==36
    full=0
    deleted=0
    for i,j,k,l in product(range(N),repeat=4):
        a,b=f(i,j,k,l)
        c,d=f(k,l,i,j)
        Z=cost(a,b,c,d)
        full+=Z
        if b<=max(c,0): continue
        W=0
        if i<max(24,k):
            if l>=24 and k<7 and i>=18:continue
            if l>=24 and k==7 and i>=18: W=1
            excess=i+j+2-max(24,k,l)-7
            if excess>1:continue
            for Y in range(1,5):
                U=4 if excess<1 else 4-Y
                if U:
                    aa,bb,cc,dd=4*a,4*a+U*(b-a),4*c+W*(d-c),4*d
                    loss=cost(aa,bb,cc,dd)-cost(0,0,cc,dd)-1
                    deleted+=max(0,loss)*U*(4-W)
    den=D*S*N**4*256
    num=full*256-2*deleted
    if full!=1474642306458459716476385 or deleted!=227399388307041859389571:
        raise ArithmeticError("wrong component sum")
    if 10**6*num>=876907*den:
        raise ArithmeticError("endpoint not excluded")
    print("M = 2/3 excluded", num, den)
test()
