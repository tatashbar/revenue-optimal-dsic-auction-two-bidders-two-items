"""Independent revenue calculation for the no-fee, no-lottery, no-reserve variant.
Run with Python 3.12 and SymPy 1.14.0.
"""
import sympy as sy
Q=sy.Rational
A=Q(2,3)
K=Q(442812,1000000)
q=Q(189791,1000000)
d=Q(5,6)+Q(3,4)*K**2-K
c=d-q
b=A+c
b0=Q(861929,1000000)
e=1-q
t,r=sy.symbols('t r')
z=t+r
k=t-q
t0=K+q
C0=Q(5,6)+Q(3,4)*k*k

def integrate(P,B,C,ta,tb,ra,rb):
    # Singleton and bundle areas in the unit square.
    # P,B passed in after clipping at 1.
    scar=(1-P)*(C-P)
    safe=(1-B)*(C-B)
    empty=P*B-(P+B-C)**2/2
    R=C*(1-empty)-(C-P)*scar-(C-B)*safe
    H=sy.Poly(R,r,t,domain=sy.QQ).integrate(0).as_expr()
    J=sy.Poly(H.subs(r,rb)-H.subs(r,ra),t,domain=sy.QQ).integrate().as_expr()
    return 4*sy.expand(J.subs(t,tb)-J.subs(t,ta))

def check():
    # t=max of opponent values, r=min. Factor 4 includes orientation and bidder.
    if not (0<q<c<K<d<t0<A<e<b0<1<b<2*d and
            C0.subs(t,t0)==t0+c and C0.subs(t,A)<b and d+q<1):
        raise ArithmeticError("partition conditions failed")
    out={}
    F=integrate(A,A,b0,0,b0/2,0,t)
    for u,v,top in [(b0/2,b/2,t),(b/2,d,b-t)]:
        F+=integrate(A,A,b0,u,v,0,b0-t)
        F+=integrate(A,A,z,u,v,b0-t,top)
    out['free']=F
    G=0
    for u,v,M in [(d,t0,C0),(t0,A,t+c)]:
        G+=integrate(A,M-k,M,u,v,0,M-t)
        G+=integrate(A,z-k,z,u,v,M-t,b-t)
    out['constrained']=G
    out['base1']=integrate(t,d,t+c,A,1,0,c)
    H=integrate(z-c,z-c,z,b/2,d,b-t,t)
    H+=integrate(z-c,r+q,z,d,A,b-t,d)
    H+=integrate(z-c,r+q,z,A,e,c,d)
    H+=integrate(z-c,r+q,z,e,1,c,1+c-t)
    H+=integrate(1,r+q,z,e,1,1+c-t,d)
    H+=integrate(t+q,r+q,z,d,e,d,t)
    H+=integrate(1,r+q,z,e,1,d,e)
    H+=integrate(1,1,z,e,1,e,t)
    out['base2']=H
    out['total']=sum(out.values())
    for n,x in out.items():
        print(n, x, sy.N(x,40))
    if out['total'] != Q(
        1456772076268057105599644554929685600603277389909644049549224670605665228499668332439,
        1661132812500000000000000000000000000000000000000000000000000000000000000000000000000):
        raise ArithmeticError('unexpected total')
    return out['total']

if __name__=='__main__': check()
