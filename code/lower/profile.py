"""Continuous optimum in the reciprocal-price family and rational interpolation."""
from check_lower import A,b0,c,d,q,T,Q,check,revenue,J,R
from check_patch import D,E,L
from bisect import bisect_right
H=Q('0.05')
X=-2*D*L/(3*q*(c-L))
check(0 < X < H and A+H+q < 1 and 0 < -D < E < c-L)
check(L>3*q*H/2)
def score(x,e):
    return (-2*D*L-3*x*q*(c-L))*e-(L-3*x*q/2)*e**2-x*e**3/2
def derivative(x,e):
    return (-2*D*L-3*x*q*(c-L))-2*(L-3*x*q/2)*e-3*x*e**2/2
def near(x):
    # Largest multiple of 10^(-12) with nonnegative slope.
    L0,R0=0,10600000000
    while R0-L0>1:
        v=(L0+R0)//2
        if derivative(x,Q(v,10**12))<0:R0=v
        else:L0=v
    e=Q(L0,10**12)
    check(0<=e<E and derivative(x,e)>=0>derivative(x,e+Q(1,10**12)))
    return e

N=64
knots=[X*i/N for i in range(N+1)]
heights=[near(x) for x in knots]
check(heights[-1]==0 and all(a>=b for a,b in zip(heights,heights[1:])))
def height(x):
    if x>=X:return Q(0)
    i=bisect_right(knots,x)-1
    return heights[i]+(x-knots[i])*(heights[i+1]-heights[i])/(knots[i+1]-knots[i])

def verify():
    # The gain integral uses a polynomial on each linear section.
    low=high=error=Q(0)
    def direct(x):
        t=x+A
        e=height(x)
        saving=L*(R(t,d-e,t+c-e)-R(t,d,t+c))
        def cost(s):
            return J(0,s,lambda r:c-r,1)+(q-s)*(c-s)
        return saving-3*x*J(0,e,cost,2)
    def tangent(x):
        e=height(x)
        return score(x,e)+derivative(x,e)/10**12
    for a,b in zip(knots,knots[1:]):
        val=J(a,b,lambda x:score(x,height(x)),4)
        check(val==J(a,b,direct,5))
        low+=val
        error+=J(a,b,lambda x:derivative(x,height(x))**2,6)/(4*(L-3*q*H/2))
        high+=(b-a)*(tangent(a)+tangent(b))/2
    base=revenue(8)
    lo,hi=base+4*low,base+4*min(low+error,high)
    check(lo<hi)
    print('Interpolated menu revenue =',lo)
    print('Family floor and ceiling in units 10^-20:', lo*10**20//1, -(-hi*10**20//1))
    # Concavity in the height gives a tighter interpolation error.
    check(Q(".87697648305164247250")<lo<hi<Q(".87697648305164251420"))
    return lo,hi
if __name__=='__main__':verify()
