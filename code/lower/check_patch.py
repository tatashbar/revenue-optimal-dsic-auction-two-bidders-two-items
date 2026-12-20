"""Exact additional menu patch. Place next to check_lower.py."""
from check_lower import A, b0, c, d, q, T, G, Q, J, R, check, revenue

L = b0-A
E = Q('.0106')
W = Q('.0475')
D = Q(3,4)*q*q-(d-Q(1,2))
check(0 < E < c-L and d-E > 0 and A+W < 1)
check(A-E > T and A+c-E > b0 and G(c) > b0)
check(0 < E < q and d+W < 1 and A+q+W < 1)
check(A+c-E > G(T-q))


def theta(t):
    return E*(1-(t-A)/W)


def change(t):
    e = theta(t)
    gain = L*(R(t, d-e, t+c-e)-R(t, d, t+c))
    cost = (3*t-2)*(q*c*e-q*e*e/2+e**3/6)
    check(gain == L*((-2*D+3*q*(t-A))*e-e*e))
    return gain-cost


def direct(t):
    e = theta(t)
    def cost(s):
        def delta(r):
            return (3*t-2)*(c-min(s,r))
        return J(0,s,delta,1)+J(s,q,delta,1)
    return L*(R(t,d-e,t+c-e)-R(t,d,t+c))-J(0,e,cost,2)


if __name__=='__main__':
    gain = 4*J(A,A+W,change,4)
    check(gain == 4*J(A,A+W,direct,6))
    total = revenue(8)+gain
    print('gain =',gain)
    print('floor(10^20 * gain) =',gain*10**20//1)
    print('new revenue =',total)
    print('floor(10^20 * revenue) =',total*10**20//1)
    check(total*10**20//1 == 87697648249641475692 and total*10**20%1 != 0)
