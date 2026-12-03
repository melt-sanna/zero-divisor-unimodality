"""Optional exact speedup via BLISS orbits and the clique-polynomial derivative."""
import functools
import igraph
import packed

def orbit_spectrum(adj):
    def rec(graph):
        n=graph.vcount()
        if n <= 64:
            local=[sum(1<<v for v in graph.neighbors(u)) for u in range(n)]
            from native import spectrum
            return spectrum(local)
        parents=list(range(n))
        def root(i):
            while parents[i]!=i:
                parents[i]=parents[parents[i]]
                i=parents[i]
            return i
        for perm in graph.automorphism_group():
            for i,j in enumerate(perm):
                parents[root(i)]=root(j)
        orbits={}
        for i in range(n):
            r=root(i)
            orbits[r]=orbits.get(r,0)+1
        d=[0]*n
        for rep,size in orbits.items():
            for k,c in enumerate(rec(graph.induced_subgraph(graph.neighbors(rep)))):
                d[k]+=size*c
        while not d[-1]: d.pop()
        assert all(x%(k+1)==0 for k,x in enumerate(d))
        return [1]+[x//(k+1) for k,x in enumerate(d)]
    return rec(igraph.Graph(len(adj),[(i,j) for i in range(len(adj)) for j in range(i) if adj[i]>>j&1]))

if __name__=='__main__':
    import sys,random,itertools
    n,w,trials,seed=map(int,sys.argv[1:])
    local_method=packed.spectrum
    rng=random.Random(seed)
    for trial in range(trials):
        f=[[0]*n for i in range(n)]
        for i,j in itertools.combinations(range(n),2):
            f[i][j]=f[j][i]=rng.randrange(2**w)
        a=orbit_spectrum(packed.adjacent(n,f))
        print('done',trial,'alpha',len(a)-1,flush=True)
        for k in range(2,len(a)-1):
            if a[k-1]*a[k+1] > a[k]**2:
                t=2**w
                while t*a[k+1]<=a[k]: t*=2
                print('dip',k,a[k]/a[k+1],a[k-1]/a[k],flush=True)
                if t*a[k]<a[k-1]:
                    print('WITNESS',n,w,t,k,f,a,flush=True)
                    quit()

