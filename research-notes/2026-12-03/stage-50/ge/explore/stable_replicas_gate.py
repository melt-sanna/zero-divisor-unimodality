from stable_replicas import *
def gate(w,i,j,a,b,c):
    q=[0]*15
    for m,t in zip(ms,w):
        adj=dict(m+tuple((j,i) for i,j in m))
        def flip(k):return j if k==i else i if k==j else k
        sm=tuple(sorted(tuple(sorted((flip(x),flip(y)))) for x,y in m))
        q[ms.index(m)]+=a*t;q[ms.index(sm)]+=b*t
        if adj[i]!=j:
            ee=tuple(sorted(((i,j),tuple(sorted((adj[i],adj[j]))),next(e for e in m if i not in e and j not in e))))
            q[ms.index(ee)]+=c*t
    return q
def coeffs(w):
    h=Counter()
    for m,v in zip(ms,w):
        for s in product(*m):h[tuple(sorted(s))]+=v
    return h
def find():
    rng=np.random.default_rng(541)
    bulk=[]
    for pair in combinations(range(6),2):
        for weights in [(1,1,k) for k in (1,10,10000)]+[(1,3,2),(1,3,3)]:
            bulk.append((pair,weights,coeffs(gate(vecs[1],*pair,*weights))))
    for i,j in combinations(range(6),2):
        z=rng.integers(-4,5,(10000,6))
        z[:,[i,j]]=1
        h=bulk[0][2]
        parts=[]
        for a,b in product(range(2),repeat=2):
            mons=[m for m in h if (i in m)==a and (j in m)==b]
            parts.append(np.array([[hh[m] for m in mons] for _,_,hh in bulk],dtype=float)@z[:,mons].prod(2).T)
        gap=parts[1]*parts[2]-parts[0]*parts[3]
        if gap.min()<-100:
            t,k=np.unravel_index(gap.argmin(),gap.shape)
            print('gate failure',bulk[t][:2],i,j,z[k],gap[t,k]);return
    print('no sampled single-gate failure')
if __name__=='__main__':find()
