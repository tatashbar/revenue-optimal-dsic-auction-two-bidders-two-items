"""Exact dual deductions for low premium tests. No solver or floating point.
From the folder containing upper, run python3 new/low_atom.py upper.
"""
from pathlib import Path
import sys
from itertools import product
sys.path.insert(0, str(Path(sys.argv[1] if len(sys.argv)>1 else "upper").resolve()))
from check_upper import unpack, raw, N, D, S, cost


def deduction(F, c, depth, gap):
    # Item whose value pair is (i,k) in cell units. Test the other
    # rival value against k+gap, and the sum of own values against c.
    saved = 0
    for k in range(depth, N):
        q = int(k == depth and depth == 24)
        for l in range(min(N, k+gap)):
            for i in range(27):
                for j in range(min(N, c-i-1)):
                    a, b = F(i,j,k,l)
                    d, e = F(k,l,i,j)
                    lower = 4*d + q*(e-d)
                    full = cost(4*a, 4*b, lower, 4*e)
                    rival = cost(0, 0, lower, 4*e)
                    saved += (4-q)*max(0, full-1-rival)
    return saved


def alternative(F,c,depth,gap):
    # Independent lower bound on E[(score-max(0,rival))_+]
    # by Jensen for the outer positive part and the trapezoid
    # inequality for the inner positive part.
    acc = 0
    for i,j,k,l in product(range(27), range(N), range(depth,N), range(N)):
        if i+j+2>c or l+1>k+gap:
            continue
        q = int(depth==24 and k==24)
        x,y = F(i,j,k,l)
        z,t = F(k,l,i,j)
        acc += (4-q)*max(0,4*(x+y)-max(0,(4-q)*z+q*t)-4*max(0,t))
    return acc


def check():
    if (N,D,S) != (36,10**8,10**10):
        raise ArithmeticError("wrong lattice")
    F = raw(unpack())
    denominator = 32*D*S*N**4
    for c,depth,gap,n,expected in [
        (43,19,3,1,67458300865447875235520),
        (45,24,-7,4,16193209651359163229640)
    ]:
        saved = deduction(F,c,depth,gap)
        if saved != expected:
            raise ArithmeticError("unexpected exact deduction")
        if 10**6*n*saved <= 1100*denominator:
            raise ArithmeticError("insufficient deduction")
        print("deduction", n*saved, "/", denominator, "> 11/10000")
        n2 = n*alternative(F,c,depth,gap)
        d2 = 64*D*N**4
        if n2*10000 <= 11*d2:
            raise ArithmeticError("independent Jensen check failed")
        print("independent Jensen bound", n2, "/", d2, "> 11/10000")


if __name__ == "__main__":
    check()
