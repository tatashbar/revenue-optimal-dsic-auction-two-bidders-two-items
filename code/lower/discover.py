from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
from math import sqrt
nodes,weights=leggauss(5)
def rev(k,q,b0=(4-sqrt(2))/3):
    A=2/3;d=5/6+.75*k*k-k;c=d-q;b=A+c;T=k+q;u=1-q
    def f(x,C):return x**3-1.5*x*x*C-x*x+2*x*C
    def R(P,B,C):return f(P,C)+f(B,C)+C**3/2-2*C*C+C
    def g(x):return 5/6+.75*x*x
    def J(lo,hi,f):return sum(w*f((lo+hi+(hi-lo)*t)/2) for w,t in zip(weights,nodes))*(hi-lo)/2
    r=J(0,d,lambda z:z*R(A,A,b0)/2)+J(d,b0,lambda z:(2*d-z)*R(A,A,b0)/2)+J(b0,b,lambda z:(2*d-z)*R(A,A,z)/2)+J(b,2*d,lambda z:(2*d-z)*R(z-c,z-c,z)/2)
    def I(t):
        m=max(c,g(t-q)-t);r=b-t
        return m*R(A,m+q,t+m)+J(m,r,lambda y:R(A,y+q,t+y))+J(r,d,lambda y:R(t+y-c,y+q,t+y))+J(d,t,lambda y:R(t+q,y+q,t+y))
    def II(t):
        r=min(d,1+c-t);y0=min(t,u)
        return c*R(t,d,t+c)+J(c,r,lambda y:R(t+y-c,y+q,t+y))+J(r,d,lambda y:R(1,y+q,t+y))+J(d,y0,lambda y:R(y0+q,y+q,t+y))+J(y0,t,lambda y:R(1,1,t+y))
    return 4*(r+J(d,T,I)+J(T,A,I)+J(A,u,II)+J(u,1,II))
if __name__=='__main__':
    res=minimize(lambda v:-rev(*v),[.443,.19],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-16));print(res);print(list(res.x))
    for k,q in [(0.443,.19),(.4429,.1898),(.4428,.1898),(.443,.1898),(.44282,.18979),tuple(res.x)]:
        d=5/6+.75*k*k-k
        print(k,q,d,d-q,rev(k,q),rev(k,q,.86193))
