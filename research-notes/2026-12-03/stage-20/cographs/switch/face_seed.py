"""Independent whole-graph subset verification of the 13-vertex boundary pair."""
from ast import literal_eval
from collections import Counter
from math import comb
A='~(~(1,~(1,~(1,~(1,~(1,1))))),~(1,~(1,1,~(~(1,1),~(1,1)))))'
B='~(~(1,~(1,~(~(1,1),~(1,1)))),~(1,~(1,1,~(1,~(1,~(1,1))))))'

def graph(node):
    if node==1:return [0]
    union=[]
    for subtree in node:
        other=graph(subtree); shift=len(union)
        union.extend(x<<shift for x in other)
    return complement(union)

def complement(adj):
    full=(1<<len(adj))-1
    return [full ^ (1<<i) ^ row for i,row in enumerate(adj)]

def poly(adj):
    history=[0]*(1<<len(adj)); out=Counter()
    for subset in range(len(history)):
        if subset:
            first=subset & -subset; rest=subset ^ first
            history[subset]=history[rest]+(adj[first.bit_length()-1]&rest).bit_count()
        out[subset.bit_count(),history[subset]]+=1
    return out

def boundary(p):
    # A pair of points defines a support line iff every other point lies
    # in one closed half-plane. Include all points on all such lines.
    pts=list(p); result=set()
    for i,(x,y) in enumerate(pts):
        for a,b in pts[:i]:
            diffs=[(a-x)*(k-y)-(b-y)*(j-x) for j,k in pts]
            if min(diffs)<0<max(diffs):continue
            result.update((j,k,p[j,k]) for (j,k),d in zip(pts,diffs) if d==0)
    return sorted(result)

def build(encoded):return graph(literal_eval(encoded.replace('~(','[').replace(')',']')))

if __name__=='__main__':
    a,b=build(A),build(B)
    for mode,graph_a,graph_b in [('G',a,b),('complement',complement(a),complement(b))]:
        p,q=poly(graph_a),poly(graph_b)
        f=boundary(p)
        assert f==boundary(q)
        assert sorted(row.bit_count() for row in graph_a)==sorted(row.bit_count() for row in graph_b)
        differences=sorted((k,e,p[k,e]-q[k,e]) for k,e in set(p)|set(q) if p[k,e]!=q[k,e])
        print(mode,'degrees',sorted(x.bit_count() for x in graph_a),'boundary',f,flush=True)
        print('first difference',differences[0],'first k',min(x[0] for x in differences),
              'first vacancy count',len(graph_a)-max(x[0] for x in differences),
              'first e',min(x[1] for x in differences),flush=True)
        # Identify exact vanishing order at v=1, simultaneously all coefficients of u.
        for order in range(10):
            if any(sum(delta*comb(e,order) for j,e,delta in differences if j==k)
                   for k in range(len(graph_a)+1)):
                print('order at v=1',order);break
