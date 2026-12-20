"""Discovery only. No optimizer results are assumed correct by the verifier."""
import sys,ctypes as ct,time
import numpy as np
from scipy.optimize import minimize
from scipy.fft import dstn
from pathlib import Path
lib=ct.CDLL(str(Path("shift.so").resolve()))
fun=lib.score
fun.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_double,ct.c_void_p,ct.c_void_p]
fun.restype=ct.c_double
n=int(sys.argv[1])
fn=f"iron{n}.npy"
b=np.zeros((n+1,n,1,1))
for i in range(1,n+1):
    for j in range(n): b[i,j]=1.5*i/n - (n/(2*i) if j<i else n*i/(2*j*(j+1)))
p=2*np.sin(np.arange(1,n)*np.pi/(2*n))
pre=1/np.sqrt((p**2)[:,None]+(p**2)[None,:])[:,:,None,None]
def dst(H):return dstn(H,type=1,axes=(0,1),norm='ortho')
def sym(H):return .5*(H-H.transpose(1,0,3,2))
H=np.zeros((n+1,n+1,n,n))
def stream(x):return sym(dst(x.reshape(n-1,n-1,n,n)*pre))
i,j,k,l=np.ogrid[:n,:n,:n,:n]
def transpose(A):return A.transpose(1,0,3,2)
def banned(i,j,k,l):
    return ((i<23)&((l<23)|((k>=8)&(k+l>=32))))|((k<23)&(l<23)&(k+l<=27)&((i<24)|(j>=8)))
B=banned(i,j,k,l)
W=(i+j>=28)
only=np.flatnonzero(B&~transpose(B)&W)
eq=np.flatnonzero(B&transpose(B)&(i<j)&W)
inds=np.concatenate((only,eq))
other=transpose(np.arange(n**4).reshape((n,)*4)).ravel()[inds]
X=np.flatnonzero(B&~W)
Q=np.zeros(n**4)
Q[X]=-20
dQ=Q.copy()
nn=((n-1)*n)**2
def evalfg(x,eps):
    H[1:n,1:n]=stream(x[:nn])
    tmp=x[nn:].copy()
    tmp[:len(only)]=np.maximum(0.,tmp[:len(only)])
    Q[inds]=-tmp
    Q[other]=tmp
    F=np.ascontiguousarray(b+np.diff(H,axis=1))
    g=np.zeros_like(F)
    r=4*fun(n,F.ctypes.data,g.ctypes.data,eps,Q.ctypes.data,dQ.ctypes.data)
    dg=-4*sym(np.diff(g[1:n],axis=1))
    ds=4*(dQ[other]-dQ[inds])
    ds[:len(only)]*=np.logical_or(x[nn:nn+len(only)]>0,ds[:len(only)]<0)
    return r,np.concatenate(((pre*dst(dg)).ravel(),ds))
x=np.zeros(((n-1)*n)**2)
if Path(fn).exists():x=(dst(np.load(fn))/pre).ravel()
x=np.r_[x,np.load("saved.npy") if Path("saved.npy").exists() else np.zeros(len(inds))]
start=time.time()
print(evalfg(x,1e-12)[0]/n**4,len(inds),flush=True)
for eps,its in [(.0003,30),(.0001,50),(.00003,65),(.00001,95),(.000002,160)]:
    res=minimize(evalfg,x,args=(eps,),method='L-BFGS-B',jac=True,options=dict(maxiter=its,ftol=1e-15,gtol=1e-10,maxcor=8))
    x=res.x
    np.save(fn,stream(x[:nn]))
    evalfg(x,eps)
    np.save("shift.npy",Q)
    np.save("saved.npy",x[nn:])
    print(n,eps,res.nit,res.nfev,res.fun/n**4,evalfg(x,1e-10)[0]/n**4,'seconds',time.time()-start,flush=True)
