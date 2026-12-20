"""Exact M=A contradiction with no discount or dominance hypotheses.

Standard library. Run python3 step/test_threshold.py upper from
the directory containing upper/check_upper.py and upper/stream.z.
"""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1] if len(sys.argv)>1 else 'upper').resolve()))
from check_upper import raw, unpack, N, D, S, cost


def singleton(i, j, k, l):
    # Item in the first physical coordinate for bidder (i,j) against (k,l).
    return int(i >= 24 or (
        (k < 8 or k+l < 32)
        and (l >= 24 or k+l+2 > 29)
    ))


def threshold():
    if (N,D,S) != (36,10**8,10**10):
        raise ArithmeticError("wrong lattice")
    F = raw(unpack())
    total = saved = selected = 0
    for i,j,k,l in product(range(N),repeat=4):
        if (i,j) > (k,l):
            continue
        mult = 1 if (i,j) == (k,l) else 2
        a,b,c,d = F(i,j,k,l),F(j,i,l,k),F(k,l,i,j),F(l,k,j,i)
        whole = cost(*a,*c) + cost(*b,*d)
        total += mult*whole
        x,y = singleton(i,j,k,l),singleton(j,i,l,k)
        u,v = singleton(k,l,i,j),singleton(l,k,j,i)
        r,s = int(i+j+2>29),int(k+l+2>29)

        def coupled(A,B,C,E):
            return max(max(0,x*A)+max(0,v*E),
                       max(0,y*B)+max(0,u*C),
                       r*(A+B),s*(C+E))

        A,B,C,E = sum(a),sum(b),sum(c),sum(d)
        if max(0,A,C)+max(0,B,E) > coupled(A,B,C,E):
            selected += 1
            bound = S*sum(coupled(*z) for z in product(a,b,c,d))
            saved += mult*max(0,16*(whole-2)-bound)
    if (total,selected,saved) != (
            2949284612916919432952770,19223,56805107993406673463552):
        raise ArithmeticError("unexpected exact component")
    numerator = 16*total-saved
    denominator = 32*D*S*N**4
    if 10**6*numerator >= 876908*denominator:
        raise ArithmeticError("endpoint not excluded")
    print("M = 2/3 excluded:",numerator,"/",denominator)


if __name__ == '__main__':
    threshold()
