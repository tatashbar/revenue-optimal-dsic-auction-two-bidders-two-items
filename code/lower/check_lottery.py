"""Exact test of the lottery perturbation.
Run python3 check_lottery.py. Standard library only.
"""
from profile import A,L,c,d,E,q,T,X,J,Q,check,height,knots,heights,revenue,score
from auction import auction as old_auction, menu, utility, EMPTY

def extras(z):
    t,r=max(z),min(z)
    if not A<t<A+X: return []
    x=t-A
    e,eta=height(x),Q(3,2)*x
    if not (L<=r<=c-e and e>0):return []
    b=eta/(eta+e)
    x1,x2=(1,b) if z[0]>z[1] else (b,1)
    return [(x1,x2,t+b*(c-e))]

def auction(v,z):
    v,z=tuple(map(Q,v)),tuple(map(Q,z))
    original=old_auction(v,z)
    adds1=[a for a in extras(z) if utility(v,a)>utility(v,original[0])]
    adds2=[a for a in extras(v) if utility(z,a)>utility(z,original[1])]
    check(not (adds1 and adds2))
    if adds1:
        check(original[1]==EMPTY)
        return adds1[0],EMPTY
    if adds2:
        check(original[0]==EMPTY)
        return EMPTY,adds2[0]
    return original

def check_region():
    check(0<c-E and L<c-E and c<d-E and d<A-X/2 and Q(3,2)*X<q)
    check(0<X and A+X<1 and all(e>0 for e in heights[:-1]))

def delta(x):
    e=height(x)
    return Q(9,8)*x*x*e*(c-L-e)

def delta_direct(x):
    # At fixed y the new buyer set begins at t-g. The old set begins at t-oldg.
    t=A+x
    e,eta=height(x),Q(3,2)*x
    b=eta/(eta+e)
    def stripe(s,oldg,oldprice):
        g=b*(e+s)
        check(0<=oldg<=g<=t and t<=1)
        return (1-t+g)*(t+b*(c-e))-(1-t+oldg)*oldprice
    return (c-L-e)*(J(-e,Q(0),lambda s:stripe(s,0,t),1)
                    +J(Q(0),eta,lambda s:stripe(s,s,t+c),1))

def verify():
    check_region()
    intervals=list(zip(knots,knots[1:]))
    r_old=revenue(8)+4*sum(J(l,h,lambda x:score(x,height(x)),4) for l,h in intervals)
    gain=4*sum(J(l,h,delta,4) for l,h in intervals)
    direct=4*sum(J(l,h,delta_direct,6) for l,h in intervals)
    check(gain==direct)
    value=r_old+gain
    check(gain>0)
    print('Both rational integrations give the same strictly positive variation.')
    w=(A+X/2,L)
    x=(w[0],c)
    print('Strict lottery example',auction(x,w))
    return value

if __name__=='__main__':
    verify()
