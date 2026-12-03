from itertools import combinations
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
from induction import match,matrices,gap

ms=list(match(range(6)))
pairs=list(combinations(range(6),2))
inc=np.array([[e in m for m in ms] for e in pairs],float)
ker=null_space(inc)
w,v=matrices()
def swap(m,a,b):
    perm=list(range(6))
    perm[a],perm[b]=b,a
    return tuple(sorted(tuple(sorted((perm[i],perm[j]))) for i,j in m))
perms=np.array([[ms.index(swap(m,*e)) for m in ms] for e in pairs])
rng=np.random.default_rng(511)
for trial in range(300):
    gates=rng.choice(len(pairs),size=4,replace=False)
    base=np.nonzero(inc[rng.integers(15)])[0]
    def vals(x):
        p=np.zeros(15)
        p[base]=[x[0],x[1],1-x[0]-x[1]]
        for a,g in zip(x[2:6],gates):
            p=(1-a)*p+a*p[perms[g]]
        return p,p+ker@x[6:]
    def safety(x):
        s,p=vals(x)
        return np.r_[1-x[0]-x[1],p-.0002,-gap(w@p)-.0001]
    res=minimize(lambda x:-gap(v@vals(x)[1]),np.r_[.32,.32,rng.uniform(.05,.5,4),np.zeros(ker.shape[1])],method='SLSQP',bounds=[(0,1)]*6+[(-1,1)]*ker.shape[1],constraints=[dict(type='ineq',fun=safety)],options=dict(maxiter=150,ftol=1e-9))
    if res.success and -res.fun>.001:
        print(trial,gates,base,res.x,vals(res.x),-res.fun,flush=True); np.savez('stable_induction_seed.npz',gates=gates,base=base,x=res.x,p=vals(res.x)[1])
        break

