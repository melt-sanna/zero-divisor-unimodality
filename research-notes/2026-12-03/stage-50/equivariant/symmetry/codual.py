"""Exact normalized inverse-Z characters for duals of rank-two parallel-class matroids."""
from collections import Counter
from functools import cache
from itertools import product
from math import factorial,prod
from single import char,parts
import sympy as sp

@cache
def poly(cycles):
    row=[1]
    for k in cycles:
        row=[v+w for v,w in zip(row+[0]*k,[0]*k+row)]
    return tuple(row)

def marked(cycles,removed):
    a=list(cycles)
    for k in removed:
        if k not in a:return [0]*(sum(cycles)+1)
        a.remove(k)
    return [0]*sum(removed)+list(poly(tuple(a)))

@cache
def qcircle(cycles):
    h=sum(cycles)
    p=poly(cycles)
    f=cycles.count(1)
    s=marked(cycles,(1,))
    out=[f-1]
    for i in range(1,(h-1+1)//2):
        out.append((f-1)*p[i]-f*s[i]-(f*s[i+1]-p[i+1]))
    return out

def character(blocks):
    # Each block orbit is (length, cycle partition of monodromy on one class).
    cycles=tuple(sorted(j*k for j,part in blocks for k in part))
    n=sum(cycles)
    r=n-2
    f=cycles.count(1)
    fixed=[part for j,part in blocks if j==1]
    cross=(f*f-sum(p.count(1)**2 for p in fixed))//2
    swaps=sum(p.count(1) for j,p in blocks if j==2)
    u=[a-f*b+cross*c-swaps*d for a,b,c,d in zip(poly(cycles),marked(cycles,(1,)),marked(cycles,(1,1)),marked(cycles,(2,)))]
    u[0]-=1
    u.extend([0]*n)
    for p in fixed:
        left=list(cycles)
        for k in p:left.remove(k)
        q=qcircle(tuple(left))
        fixedp=p.count(1)
        for d,(a,b) in enumerate(zip(poly(p),marked(p,(1,)))):
            if d==0:continue
            B=fixedp*b-a
            u[d]+=B
            for i,v in enumerate(q):u[d+1+i]+=B*v
    y=[u[2+max(i,r-i)] for i in range(r+1)]
    return y

@cache
def z(mu):return prod(a**m*factorial(m) for a,m in Counter(mu).items())
def multis(total,colors):
    if colors==0:
        if not total:yield ()
        return
    for h in range(total+1):
        for mu in parts(h):
            for tail in multis(total-h,colors-1):
                yield (mu,)+tail

@cache
def wreath(l,m):
    # Rows and classes both indexed by multipartitions, colors are S_l partitions.
    if m==1:
        from single import table
        ps=parts(l)
        A=table(l)
        order=factorial(l)
        # Ordinary symmetric-group Murnaghan--Nakayama tables; for large l,
        # use their known character orthogonality without a cubic recheck.
        if l<=12:
            T=sp.Matrix([[char(v,p) for p in ps] for v in ps])
            assert A*T.T==order*sp.eye(len(ps))
        return [((1,p),) for p in ps],A,order
    ps=parts(l)
    idx=list(multis(m,len(ps)))
    # Coefficient extraction via distributing cycles among character colors.
    classes=[tuple((j,ps[b]) for b,part in enumerate(shape) for j in part) for shape in idx]
    @cache
    def recurse(parts_left,cycles):
        if not cycles:return int(all(not p for p in parts_left))
        j,mu=cycles[0]
        value=0
        for b,p in enumerate(parts_left):
            L=len(p)
            if sum(p)<j:continue
            beta=[v+L-1-i for i,v in enumerate(p)]
            for i,v in enumerate(beta):
                x=v-j
                if x<0 or x in beta:continue
                bs=sorted(beta[:i]+beta[i+1:]+[x],reverse=True)
                new=tuple(w for i,t in enumerate(bs) if (w:=t-L+i+1))
                value+=(-1)**sum(x<t<v for t in beta)*char(ps[b],mu)*recurse(parts_left[:b]+(new,)+parts_left[b+1:],cycles[1:])
        return value
    order=factorial(l)**m*factorial(m)
    size=[order//prod(z(part)*z(ps[b])**len(part) for b,part in enumerate(v)) for v in idx]
    T=sp.Matrix([[recurse(v,c) for c in classes] for v in idx])
    A=T*sp.diag(*size)
    assert A*T.T==order*sp.eye(len(idx))
    return classes,A,order

def test(types):
    data=[wreath(l,m) for l,m in types]
    grouporder=prod(t[2] for t in data)
    chars=[character(sum(el,())) for el in product(*(t[0] for t in data))]
    if prod(t[1].rows for t in data)>200:
        import numpy as np
        A=np.array([[1]],dtype=object)
        for _,T,_ in data:
            A=np.kron(A,np.vectorize(int,otypes=[object])(np.array(T.tolist(),dtype=object)))
        r=len(chars[0])-1
        js=[(i,j) for i in range(1,r) for j in range(i,r-i+1)]
        rows=[[v[i]*v[j]-v[i-1]*v[j+1] for i,j in js]+v for v in chars]
        inner=A@np.array(rows,dtype=object)
        assert all(z>=0 and z%grouporder==0 for z in inner.flat)
        print(types,"rank",r,"group order",grouporder,"irreps",A.shape[0],"one-step comparisons",len(js),flush=True)
        return
    M=sp.kronecker_product(*(t[1] for t in data)) if len(data)>1 else data[0][1]
    r=len(chars[0])-1
    cols=[sp.Matrix([v[i]*v[j]-v[i-1]*v[j+1] for v in chars]) for i in range(1,r) for j in range(i,min(r-i,r-1)+1)]
    mult=M*sp.Matrix.hstack(*cols)
    assert all(z>=0 and z%grouporder==0 for z in mult),(types,r,min(mult))
    mi=M*sp.Matrix(chars)
    assert all(z>=0 and z%grouporder==0 for z in mi)
    print(types,"rank",r,"group order",grouporder,"irreps",M.rows,"one-step comparisons",mult.cols,flush=True)

if __name__=="__main__":
    for types in [[(2,3)],[(2,4)],[(2,5)],[(2,6)],[(3,3)],[(3,4)],[(4,3)],[(1,2),(2,2),(3,1)],[(2,3),(3,1)],[(1,1),(2,1),(6,1)],[(1,1),(2,1),(9,1)],[(1,1),(2,1),(12,1)],[(1,1),(2,1),(18,1)]]:
        test(types)


