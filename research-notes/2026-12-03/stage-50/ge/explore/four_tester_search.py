from stable_replicas_gate import *
def run(nbatch=2000):
    rng=np.random.default_rng(932)
    options=[(i,j,*t) for i,j in combinations(range(6),2) for t in [(0,1,1),(1,0,1),(1,1,0)]]
    gs=np.array([[gate(x,*opt) for x in np.eye(15,dtype=int)] for opt in options])
    subs=list(combinations(range(6),3))
    coef=np.array([[coeffs(x)[t] for t in subs] for x in np.eye(15,dtype=int)])
    seq=rng.integers(45,size=(nbatch,18));p=np.zeros((nbatch,15),int);p[:,0]=1
    for l,g in enumerate(seq.T):
        p=np.einsum('ni,nij->nj',p,gs[g])
        if l<2:continue
        h=p@coef
        for i,j in combinations(range(6),2):
            z=np.ones((81,6),int)
            z[:,[t for t in range(6) if t not in (i,j)]]=list(product((-1,0,1),repeat=4))
            parts=[]
            for a,b in product(range(2),repeat=2):
                idx=[k for k,s in enumerate(subs) if (i in s)==a and (j in s)==b]
                parts.append(h[:,idx]@z[:,np.array([subs[t] for t in idx])].prod(2).T)
            diff=parts[1]*parts[2]-parts[0]*parts[3]
            if diff.min()<0:
                n,k=np.unravel_index(diff.argmin(),diff.shape)
                print([options[t] for t in seq[n,:l+1]],i,j,z[k],diff[n,k],flush=True)
                return
if __name__=='__main__':run()
