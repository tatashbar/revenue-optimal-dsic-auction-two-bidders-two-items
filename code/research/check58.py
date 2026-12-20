"""Run with the path to the paper's upper directory."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from check_upper import D,N,raw,unpack
assert N==36 and D==10**8
F=raw(unpack())
for z,e in [(81,100),(100,900)]:
 val=0
 for i in range(28):
  for j in range(36):
   h=max(0,min(900,21600+36*z-900*i,37800+72*z-900*(i+j+1),900*max(24,j+6)-e-900*i))
   if not h: continue
   for k in range(21,36):
    for l in range(k):
     a,b=F(i,j,k,l)
     c,d=F(k,l,i,j)
     val+=h*max(0,1800*a+h*(b-a)-900*(max(c,0)+max(d,0)))
 print(z,e,val,val/(4*900**2*D*N**4))
 assert val*10**6>1056*4*900**2*D*N**4
