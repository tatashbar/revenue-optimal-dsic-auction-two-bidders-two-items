"""Second integer verification. Run from archive root. Requires NumPy."""
from pathlib import Path
from itertools import product
import runpy, zlib
import numpy as np
u=runpy.run_path('upper/stream-audit.py')
n=36
L,R=u['field'](n,'new/newfield.z')
D,S,cost=u['D'],u['S'],u['price']
q=np.frombuffer(zlib.decompress(Path('new/prices.z').read_bytes()),dtype='<i4').reshape(n*n,n*n)
q=q.tolist()
value=0
for i,j,k,l in product(range(n),repeat=4):
    I=i*n+j; K=k*n+l
    p=q[I][K]; d=q[j*n+i][l*n+k]
    # Overestimate which purchases can occur, then check sign for each.
    can_first = i>=23 or (l>=23 and (k<8 or k+l<32))
    if k<=22 and l<=22 and k+l<28:
        can_first=can_first and i>=24 and j<=7
    if can_first and p<0: raise ArithmeticError('first')
    if i+j>27 and p+d<0: raise ArithmeticError('both')
    h=q[K][I]
    value+=cost(L[I][K]+2*p,R[I][K]+2*p,L[K][I]+2*h,R[K][I]+2*h)
den=n**4*D*S
if (value,den)!=(1471794429624923374898178,1679616000000000000000000):
    raise ArithmeticError((value,den))
print('Independent shifted-score verification passed.')
