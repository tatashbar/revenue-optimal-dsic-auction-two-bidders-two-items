"""Exact checks for the terminal barrier, switches and atom proof."""
from fractions import Fraction as Q
from math import comb
A, half, L = Q(2,3), Q(1,2), Q(39,200)
assert (2-3*L)**2>2 and (3*Q(59,125))**2>2
g=Q(39,50)
margin=(1-g)/2-Q(1,12)-(g-A)/2*(g+(g+A)/2-1)+(g-A)**2/6
assert margin>0
assert 4*L*(1-g)>(g-half)*(g-L)
print("Barrier margin at 39/50",margin)
g=Q(17,20)
gap=4*(g-A+L)*(1-g)-(g-half)*(g-L)+(g-A)**3/(3*(g-L))
assert gap>0
print("Ramp margin at 17/20",gap)
g=Q(7,8)
gap=4*(g-A+L)*(1-g)-(A-half)*(g-L)-((g-L)**3-(A-L)**3)/(3*(g-L+A-half))
assert gap>Q(5,1000)
print("Second ramp margin at 7/8",gap)
for t,g in [(Q(17,20),Q(17,20)),(Q(89,100),Q(39,50))]:
    b=2-t-g
    assert (3*t-2)*g>2*b-3*b*b/2
t=Q(47,50)
assert (1-t)*(3*t*t-3*t+1)==Q(6231,125000)
assert (3*t-2)/4*(t-half)*(t-L-(t-half)/2)==Q(9471,200000)
assert Q(6231,125000)>Q(9471,200000)
print("Corner and conditional switch checks passed")

# Independent Bernstein verification by interpolation at rational arguments.
def inverse(matrix):
    n=len(matrix)
    m=[row+[Q(i==j) for j in range(n)] for i,row in enumerate(matrix)]
    for i in range(n):
        factor=m[i][i]
        assert factor
        m[i]=[x/factor for x in m[i]]
        for j in range(n):
            if j!=i:
                m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
    return [r[n:] for r in m]
def inv(deg):
    return inverse([[comb(deg,j)*Q(i,deg)**j*(1-Q(i,deg))**(deg-j)
                     for j in range(deg+1)] for i in range(deg+1)])
mat={d:inv(d) for d in [3,4]}
def coef(d,a,b,fun):
    values=[fun(a+(b-a)*i/d) for i in range(d+1)]
    return [sum(x*y for x,y in zip(row,values)) for row in mat[d]]
U=Q(59,125)
def scalar(d):
    return 9*d**4/8-2*d**3+201*d*d/200-13*d/200-Q(39,1000)
assert max(coef(4,Q(0),U,scalar))<0
def poly(d):
    return d*d*(-Q(1,4)+3*(A-d)**2/4+2*d/3-3*d*d/8)-L/36
def tail(z,d):
    ell=A-d
    return (z*(1-z-3*((1-z)**2-ell**2)/2)
            -(ell+z-U)*(z+(1-3*z)*(1-z-ell)))
def mesh(a,b,n):
    for i in range(n):
        yield a+(b-a)*i/n,a+(b-a)*(i+1)/n
bounds=[]
for a,b in mesh(Q(1,15),U,24):
    val=max(coef(4,a,b,poly))
    for x,y in mesh(a,U,32):
        l,r=[coef(3,x,y,lambda z:tail(z,d)) for d in (a,b)]
        val+=(y-x)*sum(max(0,u,v) for u,v in zip(l,r))/4
    bounds.append(val)
assert max(bounds)==-Q(14122458931,45562500000000)
print("Independent interpolation maximum",max(bounds))
y0,y1,v0,v1=Q(500001,1000000),Q(5001,10000),Q(46,100),Q(4999,10000)
def Wprim(u):
    return -u*u/4+u**3-9*u**4/16
gain=Q(36,100)*(y1-y0)*(Wprim(v1)-Wprim(v0))
cost=(y1-half)*(y1-v0)*(2*y1-1+Q(1,54)+((v0+y1)/2-L)/6)
assert gain>Q(28,10**8)>Q(27,10**8)>cost
print("Flat-price test passed")
