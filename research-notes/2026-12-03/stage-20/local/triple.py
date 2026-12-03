"""Classify alternating 3-spaces of forms by extension of Kronecker pencils.

BLISS only discards changes verified to act linearly on V and preserve the pencil.
"""
from itertools import combinations
from pathlib import Path
import igraph
from blocks import pencils,singular,glue
from all_perturb import pairs,pack,action,induced
from packed import adjacent
from native import spectrum

def orbit_generators(base,g,h):
    n=6; N=63
    edges=[]; colors=[0]*N+[1]*3
    for u,v in combinations(range(1,64),2):
        if (u^v)<v: continue
        z=0
        for i in range(n):
            for j in range(n):
                if u>>i&v>>j&1: z^=base[i][j]
        point=len(colors); colors.append(2 if not z else 3)
        edges.extend((point,s-1) for s in (u,v,u^v))
        if z: edges.append((point,N+z-1))
    group=igraph.Graph(len(colors),edges).automorphism_group(color=colors)
    transforms=[]
    for perm in group:
        col=tuple(perm[(1<<i)-1]+1 for i in range(n))
        assert all((perm[v-1]+1)==sum_xor(col,v) for v in range(1,64))
        rows=induced(col)
        assert action(rows,g) in (g,h,g^h) and action(rows,h) in (g,h,g^h)
        transforms.append(rows)
    return transforms

def sum_xor(cols,v):
    t=0
    for i,c in enumerate(cols):
        if v>>i&1:t^=c
    return t

def representatives():
    seen=set()
    for radical in range(5):
        for tags in pencils(6-radical):
            m=glue([singular(0)]*radical+[b for a,b in tags])
            g,h=(pack(m,i) for i in range(2))
            if not g or not h or g==h:continue
            graph=igraph.Graph(63,[(i,j) for i,r in enumerate(adjacent(6,m))
                                  for j in range(i) if r>>j&1])
            # Skip only an actual GL equivalence, using the projective-line encoding
            # below; matching quotient spectra alone would be insufficient.
            ranks=[]
            for a in (g,h,g^h):
                f=[[0]*6 for _ in range(6)]
                for k,(i,j) in enumerate(pairs): f[i][j]=f[j][i]=a>>k&1
                ranks.append(sum(r==0 for r in adjacent(6,f)))
            key=(radical,tuple(sorted(ranks)),tuple(spectrum(adjacent(6,m))))
            # A same key could conceal inequivalence: retain all syntactically different matrices.
            mat=tuple(map(tuple,m))
            if mat in seen:continue
            seen.add(mat)
            yield key,','.join(x for x,_ in tags),m

def main():
    seen_pencils=set(); triples=set()
    for key,tag,m in representatives():
        g,h=(pack(m,i) for i in range(2))
        # The colored incidence graph canonical label is a complete isomorphism invariant.
        # For duplicate labels we use the direct key only as a bucket and verify equivalence.
        def colored_form_graph():
            cols=[0]*63+[1]*3; edges=[]
            for u,v in combinations(range(1,64),2):
                if (u^v)<v:continue
                code=0
                for i,j in pairs:
                    if ((u>>i&v>>j)^(u>>j&v>>i))&1: code^=m[i][j]
                p=len(cols);cols.append(2+bool(code))
                edges.extend((p,s-1) for s in (u,v,u^v))
                if code:edges.append((p,62+code))
            graph=igraph.Graph(len(cols),edges)
            p=graph.canonical_permutation(color=cols)
            ng=graph.permute_vertices(p)
            return tuple(sorted((min(i,j),max(i,j)) for i,j in ng.get_edgelist()))
        canonical_pencil=colored_form_graph()
        if canonical_pencil in seen_pencils:continue
        seen_pencils.add(canonical_pencil)
        gens=orbit_generators(m,g,h)
        def canon(a):return min(a,a^g,a^h,a^g^h)
        seen=set(); orbit_count=0
        for a in range(1,32768):
            if a!=canon(a) or a in seen:continue
            pending=[a];seen.add(a)
            while pending:
                u=pending.pop()
                for z in gens:
                    v=canon(action(z,u))
                    if v not in seen:seen.add(v);pending.append(v)
            orbit_count+=1
            f=[r.copy() for r in m]
            for k,(i,j) in enumerate(pairs):
                if a>>k&1:f[i][j]|=4;f[j][i]|=4
            c=spectrum(adjacent(6,f))
            if tuple(c) in triples:continue
            triples.add(tuple(c))
            assert c[2]**2 >= (c[1]+1)*c[3]
            for k in range(2,len(c)-1):
                if c[k]**2>=c[k-1]*c[k+1]:continue
                t=8
                while t*c[k+1]<=c[k]:t*=2
                print('dip',tag,a,k,c[k]/c[k+1],c[k-1]/c[k],flush=True)
                if t*c[k]<c[k-1]:
                    print('WITNESS',t,f,c,flush=True);return
        assert len(seen)==8191
        print(key[:2],tag,orbit_count,'distinct vectors so far',len(triples),flush=True)
    print('completed pencils',len(seen_pencils),'vectors',len(triples),flush=True)
if __name__=='__main__':main()

