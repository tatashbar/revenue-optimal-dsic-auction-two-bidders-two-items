"""Test the necessity of sales inside the monopoly exclusion polygon."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'upper'))
from check_upper import N, D, raw, unpack
from itertools import product
K=32
R=16
def forced():
    score=raw(unpack())
    total=0
    for j,l,k in product(range(N), repeat=3):
        cells=[]
        for i in range(N):
            a,b=score(i,j,k,l)
            c,d=score(k,l,i,j)
            cells.append((i,K*a,K*b,K*c,d-c))
        for h in range(K+1):
            pay=0
            suffix=best=0
            if j<24:
                top=min(24,30-j)
                partial=(30-j)<24
            else:top=0;partial=False
            for i,a,b,c,d in reversed(cells):
                y=max(c+d*h,0)
                pay+=2*y
                if i<top: continue
                if i==top and partial:
                    A=a*R;B=b*R;Y=y*R
                    for s in range(1,R+1):
                        aa=B-(b-a)*s
                        temp=suffix*R*R + (aa+B-2*Y)*s
                        if aa<Y<B:
                            temp+=-(-(Y-aa)**2//(b-a))
                        total+=max(best*R*R,temp)*(1 if h in (0,K) else 2)
                else:
                    if a<y<b:best=max(best,suffix-(-(b-y)**2//(b-a)))
                    suffix+=a+b-2*y
                    best=max(best,suffix)
            total+=(pay+(0 if partial else best))*R**3*(1 if h in (0,K) else 2)
    den=4*D*K*K*N**4*R**3
    if (total,den)!=(2471232742860947496173,2817928042905600000000):
        raise ArithmeticError("Unexpected integer sum.")
    if not total*10**20<87697507707142297244*den:
        raise ArithmeticError("The restricted upper bound must be below the deterministic example.")
    print("Exclusion bound:",total,"/",den)
if __name__=='__main__':forced()
