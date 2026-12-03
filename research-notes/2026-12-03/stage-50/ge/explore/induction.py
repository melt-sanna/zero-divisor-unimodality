from itertools import combinations
import numpy as np


def match(ports):
    if not ports:
        yield ()
        return
    a,*tail=ports
    for b in tail:
        for rest in match([c for c in tail if c!=b]):
            yield ((a,b),)+rest

def matrices():
    ms=list(match(range(6)))
    wire=[]
    vertex=np.zeros((3,15),int)
    for a,b in combinations(range(6),2):
        ends=sorted(set(range(6))-{a,b})
        h=np.zeros((3,15),int)
        for j,m in enumerate(ms):
            d=dict(m+tuple((v,u) for u,v in m))
            if d[a]==b: continue
            x,y=d[a],d[b]
            d[x],d[y]=y,x
            h[ends.index(d[ends[0]])-1,j]=1
            if b<3:
                free=3-a-b
                vertex[d[free]-3,j]+=1
        wire.append(h)
    return np.array(wire),vertex

def gap(arr):
    c,b,a=np.sort(arr,axis=-1).T
    return b/(a+c+1e-15)-np.arctanh(np.minimum(.999999,c/(a+1e-15)))

if __name__=='__main__':
    from scipy.optimize import minimize
    w,v=matrices()
    rng=np.random.default_rng(330)
    for trial in range(100):
        p=rng.dirichlet(np.full(15,.5))
        res=minimize(lambda x:-gap(v@x),p,method='SLSQP',bounds=[(.00001,1)]*15,constraints=[dict(type='eq',fun=lambda x:x.sum()-1),dict(type='ineq',fun=lambda x:-.0001-gap(w@x))],options=dict(maxiter=150,ftol=1e-10))
        if res.success and gap(v@res.x)>.001:
            print(trial, gap(v@res.x),np.rint(res.x*100000).astype(int),flush=True)
            break

