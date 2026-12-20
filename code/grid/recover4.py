"""Optional n=4 witness discovery with SciPy HiGHS dual simplex.
Run check.py afterwards to verify the exact rational answers.
"""
from solve import *
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
import scipy
n=4
B=F(5,6)
keys, weight, cost, rows = model(n)
A=lil_matrix((len(rows),len(keys)),dtype=float)
bb=[]
for i,(row,b) in enumerate(rows):
 for j,c in row.items(): A[i,j]=c
 bb.append(b)
lp=linprog([-cost[j] for j in range(len(keys))],A_ub=A.tocsr(),b_ub=bb,method='highs-ds',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
def rat(x):
 return F(float(x)).limit_denominator(1_000_000)
sol=list(map(rat,lp.x))
dual=[(r,-rat(v)) for r,v in zip(rows,lp.ineqlin.marginals) if rat(v)]+[(({j:F(-1)},F(0)),rat(v)) for j,v in enumerate(lp.lower.marginals) if rat(v)]
goal=cost.copy()
for (a,b),lam in dual:
 add_scaled(goal,a,-lam)
print('scipy',scipy.__version__,'LP',-lp.fun/n**5,'frac',dot(cost,sol)/n**5,'dual mismatch',len(goal),'primal',max(dot(a,sol)-b for a,b in rows),flush=True)
if goal or max(dot(a,sol)-b for a,b in rows)>0: exit(1)
proj, price = least_norm(weight, cost, rows, B*n**5)
norm = sum(w*x*x for w,x in zip(weight,proj))/n**4
data = {'n': n, 'target':str(B), 'variables':keys,
        'max':serialize(sol,dual), 'projection':serialize(proj,price)}
Path('grid4.json').write_text(json.dumps(data, separators=(',', ':'))+'\n')
print('n =', n, 'G_n =', dot(cost,sol)/n**5, 'B =', B, 'minimum squared norm =', norm,
      flush=True)
