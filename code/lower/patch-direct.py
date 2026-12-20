"""Integrate changed singleton prices directly, without price layers.
Run next to vertical.py. Tested with Python 3.12.16 and SymPy 1.14.0.
"""
import sympy as sy
import vertical as V
A,q,c,d,b0,t,u=V.A,V.q,V.c,V.d,V.b0,V.t,V.r
L=b0-A
E=sy.Rational(106,10000)
W=sy.Rational(475,10000)
e=E*(1-(t-A)/W)
z=t+c-e
cut=A+E*W/(E+W)

def area(P,B,C):
    no_sale=P*B-(P+B-C)**2/2
    return C*(1-no_sale)-(C-P)**2*(1-P)-(C-B)**2*(1-B)

def primitive(g,x,lo,hi):
    poly=sy.Poly(g,x).integrate().as_expr()
    return sy.expand(poly.subs(x,hi)-poly.subs(x,lo))

def delta():
    # Rival high t, low below L.
    shift=primitive(L*(area(t,d-e,z)-area(t,d,t+c)),t,A,A+W)
    # For each physical item, put t=pi(total), u=rival value of that item.
    # At unchanged bundle price C the singleton changes separate additively.
    # B drops out of the difference, so evaluate symbolically with B=1.
    update=0
    for lo,hi,p in [(A,cut,A),(cut,A+W,z-c)]:
        acc=0
        for left,right,old,new,C in [
                (p-q,t-q,p,u+q,z),
                (t-q,z-c,p,t,z),
                (z-c,p,p,t,u+c),
                (p,t,u,t,u+c)]:
            acc+=primitive(area(new,1,C)-area(old,1,C),u,left,right)
        update+=primitive(acc*sy.diff(z,t),t,lo,hi)
    print('low change',4*shift,'singleton change',4*update)
    return 4*(shift+update)

if __name__=='__main__':
    value=V.check()
    gain=delta()
    print('gain',gain)
    print('final',value+gain,sy.N(value+gain,40))
    if gain!=sy.Rational(421627497535341829207,300000000000000000000000000):
        raise ArithmeticError('unexpected patch gain')
