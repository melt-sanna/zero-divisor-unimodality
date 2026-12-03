"""Symmetric pencil sweep via rank-one decompositions of each component form."""
from itertools import product
import igraph
from blocks import glue,rep,singular
from triple import representatives
from all_perturb import pack,pairs,induced,action
from native import colored
from packed import adjacent
from forms import coefficients,valley
from functools import lru_cache

def forms_graph(m):
    cols=[0]*63+[1]*3
    edges=[]
    for u in range(1,64):
        for v in range(u+1,64):
            if (u^v)<v:continue
            code=0
            for i,j in pairs:
                if ((u>>i&v>>j)^(u>>j&v>>i))&1:code^=m[i][j]
            p=len(cols);cols.append(2+bool(code))
            edges.extend((p,s-1) for s in (u,v,u^v))
            if code:edges.append((p,62+code))
    return igraph.Graph(len(cols),edges),cols

def perturbations(m,graph,colors):
    perms=graph.automorphism_group(color=colors)
    # Encode tensor functional p^2 with output z by p+64*(z-1).
    changes=[]
    for perm in perms:
        columns=[perm[(1<<i)-1]+1 for i in range(6)]
        # Pull back the rank-one form by the input map; compensate for the
        # corresponding pullback of the base pencil with the inverse W map.
        inv={perm[62+z]-62:z for z in range(1,4)}
        changes.append([sum((((p&c).bit_count()&1)<<i) for i,c in enumerate(columns))+64*(inv[z]-1)
                        for z in range(1,4) for p in range(64)])
    visited=set()
    for a in range(192):
        for b in range(a+1,192):
            if a//64==b//64 or (a,b) in visited:continue
            pending=[(a,b)];visited.add((a,b))
            while pending:
                i,j=pending.pop()
                for c in changes:
                    x,y=c[i],c[j]
                    xy=(x,y) if x<y else (y,x)
                    if xy not in visited:visited.add(xy);pending.append(xy)
            f=[r.copy() for r in m]
            for k in (a,b):
                z,p=1+k//64,k%64
                for i in range(6):
                    if p>>i&1:
                        for j in range(6):
                            if p>>j&1:f[i][j]^=z
            yield a,b,f

def main():
    reps=[(None,'zero',[[0]*6 for _ in range(6)])]
    for d in (1,2,3):
        reps.append((None,'scalar'+str(d),glue([rep(1,0)]*d+[singular(0)]*(6-2*d))))
    reps.extend(representatives())
    seen=set(); total=0; unique_polys=set()
    for _,label,m in reps:
        graph,cols=forms_graph(m)
        p=graph.canonical_permutation(color=cols)
        key=tuple(sorted((min(i,j),max(i,j)) for i,j in graph.permute_vertices(p).get_edgelist()))
        if key in seen:continue
        seen.add(key)
        count=0
        for a,b,f in perturbations(m,graph,cols):
            c=adjacent(6,f)
            flags=[v>>(i) & 1 for i,v in enumerate(c)]
            s=colored(c,flags)
            tkey=tuple(sorted(s.items()))
            count+=1
            if tkey in unique_polys:continue
            unique_polys.add(tkey)
            for t in (4,8,16):
                seq=coefficients(s,t)
                if valley(seq):
                    print('WITNESS',label,a,b,t,f,seq,flush=True);return
        total+=count
        print(label,count,'cumulative',total,'distinct signatures',len(unique_polys),flush=True)
    print('finished',len(seen),total,len(unique_polys),flush=True)
if __name__=='__main__': main()
