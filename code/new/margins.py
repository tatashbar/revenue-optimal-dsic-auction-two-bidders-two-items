"""Exact endpoint and monotonicity checks for the two changes of variable width."""
from fractions import Fraction as F
A=F(2,3)
onehalf=F(1,2)
def require(condition):
    if not condition:
        raise ArithmeticError("failed strict comparison")
# q/2=(4-sqrt(2))/6. The interval for the uniform tilt is nonempty.
require((4-6*F(431,1000))**2 < 2)
require(F(23,36)<F(16,25))
require((A-F(1,12))**2>F(1,3))
require((A-F(17,100))**2>F(2,9)+F(7,50)**2)
# Twice (1-d) times (41/50 - c(d,1/2)) is a positive quadratic.
u=2*F(41,50)-F(13,8)
w=F(3,2)-2*F(41,50)
require(2*u>w*w)
for d,h,z in [(F(7,50),F(157,500),F(1,12)),(F(2,15),F(31,100),F(17,100))]:
    require((A+d-h)**2>F(2,9)+d*d)
    big=3*d/2-(1-3*d)*(F(41,50)-onehalf)
    v=F(7,10)
    require(d<h<d+onehalf)
    integral=((v+d-h)**2/2-(onehalf+d-h)**2/4)/v
    require(integral<F(4,25))
    low=3*d*h-(1-3*d)*F(4,25)
    derivative=3*h+3*F(4,25)-(1-3*d)
    high=3*d*h-(1-3*d)/(1-d)*((1-h)**2/2-(onehalf+d-h)**2/4)+z*d/(1-d)
    require(min(big,low,derivative,high)>0)
    print("width",d,"large",big,"J",integral,"small",low,"last",high)
