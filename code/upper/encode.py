"""Freeze half a stream to signed little-endian int32s. Discovery only."""
import numpy as np
from pathlib import Path
import struct,sys,zlib
n=int(sys.argv[1]); D=10**8
H=np.load(f'iron{n}.npy')
H=np.rint(H*D).astype(np.int64)
if H.shape!=(n-1,n-1,n,n) or np.any(H+H.transpose(1,0,3,2)) or np.max(abs(H))>=2**31:
    raise ValueError("need antisymmetric stream")
R=H.transpose(0,2,1,3).reshape((n*(n-1),)*2)
payload=R[np.triu_indices(len(R),1)].astype('<i4').tobytes()
Path("stream.z").write_bytes(zlib.compress(payload,9))
