from stable_replicas import *
def run(r,attempts):
    n=12-2*r; h=n//2
    rng=np.random.default_rng(701+r)
    subsets=list(combinations(range(n),h))
    assignments=list(product(combinations(range(6),r),permutations(range(6,12),r)))
    coeff=[]
    for l,b in assignments:
        H=poly(vecs[1],vecs[1],l,b);coeff.append([H[m] for m in subsets])
    coeff=np.array(coeff,dtype=float)
    N=len(assignments)
    for it in range(attempts):
        i,j=rng.choice(n,2,replace=False)
        keep=[k for k in range(n) if k not in (i,j)]
        modes=list(product((0,1),repeat=len(keep)))
        cells=np.zeros((N,len(modes),4))
        for t,m in enumerate(subsets):
            cells[:,modes.index(tuple(int(k in m) for k in keep)),2*(i in m)+(j in m)]=coeff[:,t]
        cells/=max(coeff.max(),1)
        z=rng.normal(size=(N,len(keep),2))
        z/=np.linalg.norm(z,axis=2)[:,:,None]
        for sweep in range(15):
            for k in rng.permutation(len(keep)):
                env=cells.reshape((N,)+(2,)*len(keep)+(4,))
                for b in reversed(range(len(keep))):
                    if b!=k:
                        shape=[N]+[1]*(env.ndim-1);shape[b+1]=2
                        env=(env*z[:,b,:].reshape(shape)).sum(axis=b+1)
                u,v=env[:,0,:].T,env[:,1,:].T
                a=u[1]*u[2]-u[0]*u[3]
                b=v[1]*v[2]-v[0]*v[3]
                c=(u[1]*v[2]+u[2]*v[1]-u[0]*v[3]-u[3]*v[0])/2
                angle=.5*np.arctan2(2*c,a-b)+np.pi/2
                z[:,k,0]=np.cos(angle);z[:,k,1]=np.sin(angle)
                lam=(a+b-np.hypot(a-b,2*c))/2
                t=lam.argmin()
                if lam[t]<-1e-10:
                    print('FOUND',r,assignments[t],i,j,keep,z[t,:,1]/z[t,:,0],lam[t],flush=True)
                    return
    print('passes optimization',r,attempts,flush=True)
if __name__=='__main__':
    run(2,90);run(3,90)
