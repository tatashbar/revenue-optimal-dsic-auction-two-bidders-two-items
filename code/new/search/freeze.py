from pathlib import Path
import zlib
import numpy as np
n=36
D=10**8
h=np.rint(np.load("iron36.npy")*D).astype(np.int64)
if h.shape!=(n-1,n-1,n,n) or np.any(h+h.transpose(1,0,3,2)) or np.max(abs(h))>=2**31:
    raise ValueError("field")
a=h.transpose(0,2,1,3).reshape((n*(n-1),)*2)
Path('newfield.z').write_bytes(zlib.compress(a[np.triu_indices(len(a),1)].astype('<i4').tobytes(),9))
prices=np.rint(np.load("shift.npy")*D).astype(np.int64)
if prices.size!=n**4 or np.max(abs(prices))>=2**31:
    raise ValueError('out of range')
Path('prices.z').write_bytes(zlib.compress(prices.astype('<i4').tobytes(),9))
