"""Rebuild Butler's two separate numerical results. Run with python3 reconstruct.py.
NPZ, CertData.lean, verify_all_certificates.py (c) Joe Butler. See LICENSE-Butler.
"""
from fractions import Fraction as Q
from itertools import product
from hashlib import sha256
from pathlib import Path
import re
import numpy as np

here = Path(__file__).resolve().parent
def need(b):
    if not b:
        raise ValueError("Failed certificate check")

def checked(file, digest):
    p = here / file
    need(sha256(p.read_bytes()).hexdigest() == digest)
    return p

def maxmean(x, y):
    # E max(0,X,Y) from 1-F_X F_Y. Each pair of endpoints
    # defines a uniform variate including the constant case.
    a, b = sorted(x)
    c, d = sorted(y)
    breaks = sorted({max(0, t) for t in (0, a, b, c, d)})
    def cdf(lo, hi, s, t):
        if hi <= s: return (1, 1)
        if lo >= t: return (0, 0)
        return Q(s-lo, hi-lo), Q(t-lo, hi-lo)
    total = Q()
    for s, t in zip(breaks, breaks[1:]):
        f, g = cdf(a, b, s, t)
        h, k = cdf(c, d, s, t)
        total += Q(t-s, 6) * (6 - f*(2*h+k) - g*(h+2*k))
    return total

def track2():
    p = checked('exact_cert_dsic_b2_m10.npz',
       '68f30f07a043da0367edda7b75499de6c9d8a2fd12f017af739426e7df00d5a9')
    with np.load(p, allow_pickle=False) as z:
        for key in ('M','denom','F_int'):
            need(z[key].dtype.kind in 'iu')
        m, D = int(z['M'].item()), int(z['denom'].item())
        need((m,D)==(10,100000))
        need(z['F_int'].shape==(m,m,m+1,m))
        F = z['F_int'].tolist()
    def faces(i,j,k,l):
        return F[k][l][i][j], F[k][l][i+1][j]
    total = Q()
    slack = []
    for i,j,k,l in product(range(m),repeat=4):
        x = faces(i,j,k,l)
        y = faces(j,i,l,k)
        need((i!=0 or x[0]<=0) and (i!=m-1 or x[1]>=D))
        s = 3*D - m*(x[1]-x[0]+y[1]-y[0])
        need(s>=0)
        slack.append(s)
        total += maxmean(x, faces(k,l,i,j))
    bound = 2*total/(D*m**4)
    print('Track 2 positive divergence slack, minimum, maximum (scaled by D):',
          sum(s>0 for s in slack),min(slack),max(slack))
    need(Q('0.881755613079467687272356') < bound <= Q('0.881755613079467687272357'))
    print('Independent CDF upper enclosure (0.881755613079467687272356, 0.881755613079467687272357]')
    checked('verify_all_certificates.py','7771689d5a245bf37a3834ec7324fb9ec5d5d1483527f871b288c5dc76cf0bf7')
    import verify_all_certificates as original
    need(bound == original.verify_dsic_2x2_u01(p))
    print('Exact agreement with Butler polygon integral.')
    # Spend all divergence slack by moving the left traces down.
    # The following new calculation is independent of Butler's evaluator.
    G = np.array(F, dtype=object)
    inc = np.diff(G, axis=2)
    sigma = 3*D//m - inc - inc.transpose(1,0,3,2)
    G *= 2
    G[:,:,:-1,:] -= sigma[:,:,::-1,:].cumsum(2)[:,:,::-1,:]
    inc = np.diff(G, axis=2)
    need((inc+inc.transpose(1,0,3,2)==6*D//m).all())
    need(G[:,:,0,:].max()<=0 and G[:,:,-1,:].min()>=2*D)
    def iron(x):
        a,b=x
        return (a,b) if b>=a else (Q(a+b,2),)*2
    F = G.tolist()
    raw, flat = Q(), Q()
    for i,j,k,l in product(range(m),repeat=4):
        x, y = faces(i,j,k,l), faces(k,l,i,j)
        raw += maxmean(x,y)
        flat += maxmean(iron(x),iron(y))
    for v,cap in [(raw,88145459644092),(flat,88144890968883)]:
        ans = v/(D*m**4)
        need(-(-ans.numerator*10**14//ans.denominator)==cap)
        print('After correction (upper rounded):',cap,'/ 10^14')
    return bound

def lean_data():
    src = checked('lean/AuctionSep/CertData.lean',
       '55c159a4908d36e2c2ec8b3a2db2262bae69bd3476e731780e584e1449698b77').read_text()
    def unpack(name, shape):
        raw = src.split('def '+name+' ',1)[1].split(':=',1)[1].split('\n\n',1)[0]
        vals = list(map(int,re.findall(r'-?\d+',raw)))
        return np.array(vals, dtype=object).reshape(shape)

    # Reconstruct BIC tariff from table row sums and values on vertices.
    U = unpack('uVertData',(7,7))
    A = unpack('qMatData',(72,72))
    need(A.min()>=0 and (A+A.T).max()<=18)
    row = A.sum(1).reshape(6,6,2)
    need(np.array_equal(row, unpack('qSum1Data',(6,6,2))))
    total = 0
    for i,j,k in product(range(6),range(6),range(2)):
        q,r = row[i,j,k],row[j,i,k]
        x,y = i+k,j+k
        t = x*q+y*r-U[x,y]
        need(t>=0)
        total += t
        for a,b in product(range(7),repeat=2):
            need(U[a,b]>=0 and U[a,b]>=a*q+b*r-t)
            if (a,b) in [(x,y),(i+1,j),(i,j+1)]:
                need(U[a,b]==a*q+b*r-t)
    revenue = Q(2*total,72*7776)
    need(revenue==Q(62105,69984))

    # Reconstruct both DSIC virtual values (x-alpha), then repeat
    # the chord bound with tensor trapezoid weights. Also evaluate exactly.
    a,b = (unpack(name,(4,4,4,4)) for name in ['a1Data','a2Data'])
    need(min(a.min(),b.min())>=0)
    def endpoints(i,j,k,l):
        return ((480*i-a[k,l,i,j],480*(i+1)-(a[k,l,i+1,j] if i<3 else 0)),
                (480*j-b[k,l,i,j],480*(j+1)-(b[k,l,i,j+1] if j<3 else 0)))
    chord = 0
    exact = Q()
    for i,j,k,l in product(range(4),repeat=4):
        own, opp = endpoints(i,j,k,l), endpoints(k,l,i,j)
        need(4*sum(y-x for x,y in own)<=3*1920)
        for (x,y),(v,w) in zip(own,opp):
            exact += maxmean((x,y),(v,w))
            weights = [1,2,2,2,1]
            for u,r in product(range(5),repeat=2):
                chord += weights[u]*weights[r]*max(0,(4-u)*x+u*y,(4-r)*v+r*w)
    bound = Q(chord,4**4 * 8**2 * 4 * 1920)
    refined = exact/(1920*4**4)
    need(refined<=bound==Q(2324277,2621440)<revenue)
    print('Lean data only, independently checked. BIC =',revenue,'DSIC <=',bound)
    print('Same 4-grid DSIC flux, integrated exactly (upper rounded):',
          -(-refined.numerator*10**14//refined.denominator),'/ 10^14')

if __name__=='__main__':
    track2()
    lean_data()
