"""Independent replay of the propagation obstruction via joint survival integrals."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import runpy

folder = Path(__file__).resolve().parents[1]/'upper'
stream = folder/'stream.z'
if sha256(stream.read_bytes()).hexdigest()!='6e7b3567615211b822272f6f8e3989eb37045ba5ce004e686132e4af41e8d2dd':
    raise ValueError('expected upper/stream.z')
u = runpy.run_path(str(folder/'stream-audit.py'))
lo,hi = u['field'](36,stream)
p = u['price']
den = 2 * u['D'] * u['S'] * 36**4
point = 0
total = 0
by_cell = [0]*36
for reverse in range(36**2):
    i,j = divmod(reverse,36)
    for forward in range(36**2):
        k,l = divmod(forward,36)
        a = lo[reverse][forward]
        b = hi[reverse][forward]
        c = lo[forward][reverse]
        d = hi[forward][reverse]
        up = p(a,b,c,d)
        point += 2*up
        if i < k and k >= 24 and l < 24:
            total += up-1-p(c,d,0,0)
            by_cell[k] += p(a,b,c,c) - p(c,c,0,0)
peak = max(by_cell)
if (total,peak)!=(6028732715026734785135,900414894381898508810):
    raise ArithmeticError('unexpected loss')
if not (Q(point,den)<Q(877964,10**6) and Q(total,den)>Q(1794,10**6) and Q(peak,den)<Q(269,10**6)):
    raise ArithmeticError('insufficient bounds')
cap = Q(877964-1794,10**6) + (12-36*Q(29,114))*Q(269,10**6)
if not (cap==Q(4165439,4750000)<Q(876975,10**6)):
    raise ArithmeticError('insufficient contradiction')
print('Joint survival check',point,total,peak,den,cap)
