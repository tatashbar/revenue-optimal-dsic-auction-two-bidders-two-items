"""A separate exact check for two complementary structural restrictions.
Requires only check_upper.py and the same packed field.  No floating point.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'upper'))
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
        # Round the maximum up and the rival alone up in the same units.
        # If both forbidden, the joint saving is at least the sum:
        # max(A,B,0) <= max(A,0)+max(B,0), also after integer ceilings.
        if i<24 and i+j+2<=29 and l>=24 and k<12:
            loss=Z-cost(0,0,c,d)
            deleted+=loss
    den=D*S*N**4
    if (full,deleted)!=(1474642306458459716476385,851475717617948881703):
        raise ValueError("Incorrect comparison sum.")
    if (full-2*deleted)*10**20>=87697507707142297244*den:
        raise ValueError("Failed comparison.")
    print("Unrestricted cell sum",full,"deleted score saving",deleted)
if __name__=='__main__':test()
