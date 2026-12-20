"""Exact endpoint and volume arithmetic for the four disjoint ray-rule tests."""
from fractions import Fraction as F
from itertools import combinations
from math import prod

def check(cond):
    if not cond:
        raise ArithmeticError("endpoint or volume test failed")

def scale(t):
    return (3-1/t**2)/2

def score(v):
    return tuple(t*scale(max(v)) for t in v)

def box(x0,x1,y0,y1):
    return ((F(x0,100),F(x1,100)),(F(y0,100),F(y1,100)))

def vol(rect):
    return prod(b-a for a,b in rect)

def disjoint(box1,box2):
    return any(b<c or d<a for (a,b),(c,d) in zip(box1,box2))

check(score((F(2,5),F(4,5)))==(F(23,80),F(23,40)))
check(score((F(1,2),F(1,5)))==(F(-1,4),F(-1,10)))
check(score((F(1,5),F(9,10)))==(F(143,810),F(143,180)))
A=box(38,46,75,85)
B=box(52,57,0,40)
W=box(8,17,90,100)
gamma=delta=F(3,50)
check(B[0][0]-A[0][1]>=delta)
check(scale(B[0][1])<0 and B[0][1]>=B[1][1])
for rect in (A,W):
    check(rect[1][0]>=rect[0][1] and scale(rect[1][0])>0)
for j in (0,1):
    check(W[j][0]*scale(W[1][0])>=gamma)
check(A[0][0]*scale(A[1][0])-W[0][1]*scale(W[1][1])>=gamma)
check(W[1][0]*scale(W[1][0])-A[1][1]*scale(A[1][1])>=gamma)
boxes=[z for r in (A,B) for a,w in ((r,W),(r[::-1],W[::-1])) for z in (a+w,w+a)]
check(all(disjoint(u,v) for u,v in combinations(boxes,2)))
loss=4*gamma*delta*min(vol(A),vol(B))*vol(W)
check(loss==F(10368,10**10))
print("Ray-rule comparison passed. Deficit at least",loss)
