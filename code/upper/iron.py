"""Discovery only. No optimizer results are assumed correct by the verifier."""
import sys,ctypes as ct,time
import numpy as np
from scipy.optimize import minimize
from scipy.fft import dstn
from pathlib import Path
lib=ct.CDLL(str(Path("iron.so").resolve()))
fun=lib.score
fun.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_double]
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
def evalfg(x,eps):
    H[1:n,1:n]=stream(x)
    F=np.ascontiguousarray(b+np.diff(H,axis=1))
    g=np.zeros_like(F)
    r=4*fun(n,F.ctypes.data,g.ctypes.data,eps)
    dg=-4*sym(np.diff(g[1:n],axis=1))
    return r,(pre*dst(dg)).ravel()
x=np.zeros(((n-1)*n)**2)
if Path(fn).exists():x=(dst(np.load(fn))/pre).ravel()
start=time.time()
for eps,its in [(.004,160),(.00035,250),(.00003,360),(.000002,440)]:
    res=minimize(evalfg,x,args=(eps,),method='L-BFGS-B',jac=True,options=dict(maxiter=its,ftol=1e-15,gtol=1e-10,maxcor=8))
    x=res.x
    np.save(fn,stream(x))
    print(n,eps,res.nit,res.nfev,res.fun/n**4,evalfg(x,1e-10)[0]/n**4,'seconds',time.time()-start,flush=True)
