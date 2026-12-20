"""Check exclusion of a half-width pure bundle corner, with fixed prior scores.
Run from the archive root with python3 -B path/to/corner_check.py upper
"""
import sys
from pathlib import Path
from itertools import product
sys.path.insert(0, str(Path(sys.argv[1] if len(sys.argv) > 1 else 'upper').resolve()))
from check_upper import N,D,S,raw,unpack,cost

def check():
    if (N,D,S)!=(36,10**8,10**10):
        raise ValueError('unexpected score data')
    score=raw(unpack())
    saving=0
    for k,l in product(range(N), repeat=2):
        if k+l<54: continue
        for i,j in product(range(N),repeat=2):
            if i+j+2>k+l:continue
            a,b=score(i,j,k,l)
            c,d=score(k,l,i,j)
            saving+=max(0,cost(a,b,c,d)-cost(0,0,c,d)-1)
    den=D*S*N**4
    print('Single ordered cell sum',saving)
    print('Total saving at least',2*saving,'/',den)
    if 2*saving*10000<=11*den:
        raise ValueError('insufficient saving')
    print('Corner exclusion passed')
if __name__=='__main__':check()
