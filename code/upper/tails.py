"""Cross-check monotone threshold certificate by scanning tails right to left.
Run alongside stream-audit.py and stream.z. Python 3.12.16, NumPy 2.3.5.
"""
import runpy
from pathlib import Path
base=Path(__file__).resolve().parent
field=runpy.run_path(str(base/'stream-audit.py'))['field']

def tails(n,path,m=32):
    L,R=field(n,path)
    W=[[0]*n for _ in range(n)]
    for j in range(n):
        for z in range(n*n):
            cells=[(L[x][z]*m,R[x][z]*m,L[z][x]*m,R[z][x]-L[z][x])
                   for x in reversed(range(j,n*n,n))]
            for y in range(m+1):
                prefix=suffix=top=0
                for a,b,c,d in cells:
                    v=c+d*y
                    if v<0: v=0
                    prefix+=2*v
                    gain=a+b-2*v
                    # Only the current pivot cell may be split.
                    if a<v<b:
                        top=max(top, suffix+((b-v)**2+b-a-1)//(b-a))
                    suffix+=gain
                    if suffix>top:
                        top=suffix
                W[j][z%n]+=(prefix+top)*(1 if y in (0,m) else 2)
    one_way=sum(map(sum,W))
    both=one_way-sum(abs(W[r][s]-W[s][r]) for r in range(n) for s in range(r))
    den=4*10**8*m**2*n**4
    print('one-way',one_way,'/',den)
    print('both',both,'/',den)
    print('upward rounded 1e-14',-(-10**14*both//den))
    if (n,m)==(36,32) and both!=603986813144257826:
        raise ArithmeticError('unexpected total')
    return both,den

if __name__=='__main__':
    tails(36,base/'stream.z')
