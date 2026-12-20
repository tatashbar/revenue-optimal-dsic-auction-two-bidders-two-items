"""Check the loss of first-item score on a measurable subset of rival types."""
import sys
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'upper'))
import check_upper as u

N,D,S=u.N,u.D,u.S
if (N,D,S)!=(36,10**8,10**10): raise ArithmeticError("wrong scale")
F=u.raw(u.unpack())
den=2*D*S*N**4
loss=0
worst=0
for k in range(24,36):
    local=0
    for l in range(24):
        for i in range(k):
            for j in range(N):
                a,b=F(i,j,k,l)
                c,d=F(k,l,i,j)
                # Both costs rounded up on the 1/S lattice in endpoint units.
                loss+=u.cost(a,b,c,d)-1-u.cost(0,0,c,d)
                # Fixed first score of the other bidder at its minimum.
                local+=u.cost(a,b,c,c)-max(0,c)*S
    worst=max(worst,local)
print('Loss numerator lower, peak cell numerator upper, denominator:',loss,worst,den)
if not (10**6*loss>1794*den and 10**6*worst<269*den):
    raise ArithmeticError("invalid loss comparison")
bound=Q(877964-1794,10**6)+(12-36*Q(29,114))*Q(269,10**6)
if bound>=Q(876976,10**6): raise ArithmeticError("not enough loss")
print('Revenue strictly below',bound)
