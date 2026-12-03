from stable_replicas import *
def search(n=8,N=500):
    rng=np.random.default_rng(5321)
    mm=list(match(range(n)));pairs=list(combinations(range(n),2));D=len(mm);k=n//2
    # Each cap attachment sends every old routing to one matching or a closed circuit.
    gates=[]
    for i,j in pairs:
        T=np.zeros((D,D),int);E=T.copy()
        def perm(x):return j if x==i else i if x==j else x
        for m,M in enumerate(mm):
            adj=dict(M+tuple((b,a) for a,b in M))
            sw=tuple(sorted(tuple(sorted((perm(a),perm(b)))) for a,b in M))
            T[m,mm.index(sw)]=1
            if adj[i]!=j:
                cap=tuple(sorted(((i,j),tuple(sorted((adj[i],adj[j]))),*(e for e in M if i not in e and j not in e))))
                E[m,mm.index(cap)]=1
        I=np.eye(D,dtype=int)
        gates.extend([T+E,I+E,I+T])
    mmons=list(combinations(range(n),k))
    H=np.zeros((D,len(mmons)))
    for m,M in enumerate(mm):
        for t in product(*M):H[m,mmons.index(tuple(sorted(t)))]=1
    P=np.zeros((N,D),int);P[:,0]=1
    seq=rng.integers(len(gates),size=(N,22))
    for l,g in enumerate(seq.T):
        for a in np.unique(g):P[g==a]=P[g==a]@gates[a]
        if l<3:continue
        h=P@H
        for i,j in pairs:
            z=rng.integers(-4,5,(300,n));z[:,[i,j]]=1
            vals=[]
            for a,b in product(range(2),repeat=2):
                idx=[t for t,m in enumerate(mmons) if (i in m)==a and (j in m)==b]
                vals.append(h[:,idx]@z[:,np.array([mmons[t] for t in idx])].prod(2).T)
            diff=vals[1]*vals[2]-vals[0]*vals[3]
            if diff.min()<-1:
                row,col=np.unravel_index(diff.argmin(),diff.shape)
                print('found',[(pairs[t//3],t%3) for t in seq[row,:l+1]],i,j,z[col],diff[row,col],flush=True);return
    print('no sampled violation',n,N,flush=True)
if __name__=='__main__':search()
