"""Use the same signed 36-grid archive as check_upper.py.
Place beside check_upper.py and stream.z. Standard library, integer arithmetic.
"""
from check_upper import N, D, raw, unpack
from itertools import product
K = 32

def bound():
    score = raw(unpack())
    table = [[0]*N for _ in range(N)]
    # After rounding and flattening on the original cells, the supplied
    # endpoints have unit 1/(2D). Rescale them to unit 1/(2DK).
    for j,l,k in product(range(N),repeat=3):
        row = []
        for i in range(N):
            a,b=score(i,j,k,l)
            c,d=score(k,l,i,j)
            row.append((K*a,K*b,K*c,d-c))
        all_first=sum(a+b for a,b,_,_ in row)
        subtotal=0
        # Work in twice the previous precision, i.e. units 1/(4DK).
        for t in range(K+1):
            best=base=all_first
            # base has bidder 2 or no sale below i, bidder 1 at and above i.
            for a,b,c,h in row:
                v=c+t*h
                if v<0: v=0
                base += 2*v-a-b
                # threshold in cell i, possible gain over giving it all to
                # the best of bidder 2 and no sale (rounded upward).
                if v>=b:
                    if base>best: best=base
                elif v>a:
                    trial=base-(-(b-v)**2//(b-a))
                    if trial>best: best=trial
                # For v<=a the optimum is the previous boundary, already seen.
            subtotal+=best if t in (0,K) else 2*best
        table[j][l]+=subtotal
    # Each of n^4 cell volumes, two goods and trapezoid denominator 2K.
    den = 4*D*K*K*N**4
    total=sum(min(table[j][l],table[l][j]) for j,l in product(range(N),repeat=2))
    print('Single direction:',sum(map(sum,table)),'/',den)
    print('Threshold upper:',total,'/',den)
    print('Ceiling in units of 10^-14:', -(-total*10**14//den))
    if total*10**5>=87795*den:
        raise ValueError('target missed')
    return total,den

if __name__=='__main__':bound()
