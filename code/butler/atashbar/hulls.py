"""Supplement the lower verifier by testing hull areas and payment signs."""
from fractions import Fraction as Q
import sys,json
from pathlib import Path
sys.set_int_max_str_digits(0)
def area(P):
    return sum(x*t-y*s for (x,y),(s,t) in zip(P,P[1:]+P[:1]))/2
def half(points):
    h = []
    for x,y in points:
        while len(h)>1:
            (s,t),(u,v)=h[-2:]
            if (u-s)*(y-t)>(x-s)*(v-t): break
            h.pop()
        h.append((x,y))
    return h[:-1]
data = json.loads((Path(__file__).resolve().parent/'programs_A/cert_lower_env32.json').read_text())
for cell,piece in zip(data['cells'],data['pieces'],strict=True):
    p = [(Q(x),Q(y)) for x,y in cell]
    v = sorted(set(p))
    h = half(v)+half(reversed(v))
    if area(p)!=area(h) or area(h)<=0 or Q(piece[2])<0:
        raise ValueError("Hull area, positivity or price failure")
r=Q(data['revenue'])
if not Q('0.8936006082746258')<r<Q('0.8936006082746259'):
    raise ValueError("Revenue rounding failure")
print(len(data['cells']),'hull areas and signs checked. Stated revenue rounded down to 0.8936006082746258.')
