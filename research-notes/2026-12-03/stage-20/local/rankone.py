"""Exhaustive rank-one symmetric perturbations of the bad alternating pencil."""
from all_perturb import group,base
from forms import quotient_counts,coefficients,valley
from itertools import product

def change(base,p,z):
    return [[e^(z if p>>i & p>>j & 1 else 0) for j,e in enumerate(row)]
            for i,row in enumerate(base)]

def main():
    from packed import adjacent
    import igraph
    seen=set()
    for p,z in product(range(1,64),range(1,4)):
        f=change(base,p,z)
        adj=adjacent(6,f)
        edges=[(i,j) for i in range(63) for j in range(i) if adj[i]>>j&1]
        color=[(v&p).bit_count()%2 for v in range(1,64)]
        gr=igraph.Graph(63,edges)
        perm=gr.canonical_permutation(color=color)
        g=gr.permute_vertices(perm)
        colors=tuple(sorted(perm[i] for i in range(63) if color[i]))
        key=(colors,tuple(sorted((min(i,j),max(i,j)) for i,j in g.get_edgelist())))
        if key in seen:continue
        seen.add(key)
        from native import colored
        c=colored(adj,color)
        for t in (4,8,16,32):
            a=coefficients(c,t)
            if valley(a): print('WITNESS',p,z,t,a,flush=True);return
        print('checked',p,z,flush=True)
    print('distinct',len(seen))
if __name__=='__main__':main()

