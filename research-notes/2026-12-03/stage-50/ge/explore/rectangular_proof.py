"""Independent planar medial routing and exact all-length certificate for three rows."""
from fractions import Fraction as F
from itertools import product
from math import prod
from planar_response import columns, grid


def medial(n,k,weights):
    nv,edges=grid(n,k)
    def horizontal(c,r):return c*n+r
    def vertical(c,r):return k*n+(c-1)*(n-1)+r
    mark=len(edges)
    rotation=[[horizontal(0,r) for r in range(n)]+[mark]]
    for c in range(1,k):
        for r in range(n):
            row=[horizontal(c,r)]
            if r+1<n:row.append(vertical(c,r))
            row.append(horizontal(c-1,r))
            if r:row.append(vertical(c,r-1))
            rotation.append(row)
    rotation.append([horizontal(k-1,r) for r in reversed(range(n))]+[mark])
    edges.append((0,nv-1))
    wire={}
    def slot(e,v):return 4*e+(0 if edges[e][0]==v else 2)
    for v,order in enumerate(rotation):
        for e,f in zip(order,order[1:]+order[:1]):
            s,t=slot(e,v)+1,slot(f,v)
            wire[s],wire[t]=t,s
    result=[0,0,0]
    switches=(3,1,2)   # same face, same primal vertex, opposite corners
    for row in product(switches,repeat=mark):
        def follow(x):
            t=wire[4*mark+x]
            length=0
            while t<4*mark:
                t=wire[t ^ row[t//4]]
                length+=1
            return t-4*mark,length
        target,left=follow(0)
        _,right=follow(2 if target==1 else 1)
        if left+right==2*mark:
            result[switches.index(target)]+=prod(weights[switches.index(i)] for i in row)
    return tuple(result)


def horner(coeff,x):
    y=0
    for c in coeff:y=y*x+c
    return y


def interval(coeff,a,b):
    lo=hi=F(0)
    for c in coeff:
        candidates=(lo*a,lo*b,hi*a,hi*b)
        lo,hi=min(candidates)+c,max(candidates)+c
    return lo,hi


def spectral(p,num,brackets,scales):
    derivative=[p[i]*(4-i) for i in range(4)]
    for (left,right),(lower,upper) in zip(brackets,scales):
        a,b=F(left),F(right)
        sign=horner(p,a)
        assert sign*horner(p,b)<0
        for _ in range(42):
            m=(a+b)/2
            if sign*horner(p,m)>0:a=m
            else:b=m
        l,h=interval(num,a,b)
        d,e=interval(derivative,a,b)
        assert d*e>0
        endpoints=(l/d,l/e,h/d,h/e)
        assert lower<min(endpoints)<=max(endpoints)<upper


def certify():
    for n,k in ((1,1),(2,1),(3,1),(1,3),(2,2),(2,3),(3,2)):
        for w in ((1,1,1),(2,3,5)):
            assert medial(n,k,w)==list(columns(n,k,w))[-1]
    print('Direct trace of planar medial vs electrical transfer: 14 comparisons passed.')
    # Reachable matching states at a 3-row separator are at most 135 binary
    # Lagrangians in dimension six. Cayley-Hamilton makes this a finite test.
    dim=135
    rows=list(columns(3,dim+4,(1,1,1)))
    d=[s-u for s,o,u in rows]
    p=[s+u for s,o,u in rows]
    specs=[
        (d,[1,-106,2116,-9816,7936],[8,-148,-128,1728],
         [(1,2),(5,6),(18,19),(81,82)],[(-1,0),(-1,0),(0,F(1,10)),(8,9)]),
        (p,[1,-196,4496,-14720,2048],[16,-204,-416,-1024],
         [(0,1),(3,4),(22,23),(170,171)],[(0,1),(-1,0),(-2,-1),(17,18)])]
    for seq,poly,num,brackets,scales in specs:
        assert all(sum(poly[j]*seq[i+4-j] for j in range(5))==0 for i in range(dim))
        assert [sum(poly[j]*seq[i-j] for j in range(i+1)) for i in range(4)]==num
        spectral(poly,num,brackets,scales)
    print('Cayley-Hamilton checks:',dim,'residuals for each of two recurrences; eight real pole residues enclosed.')
    for k,row in enumerate(rows[:8],1):
        a,b,c=sorted(row,reverse=True)
        assert a*(b-c)<=c*c
    # With p_k>=14*170^(k-1) and |d_k|<=12*82^(k-1) the following
    # two strict inequalities suffice for every k>=8 by ratio monotonicity.
    delta=F(12,14)*F(82,170)**7
    assert delta<F(1,3) and 3*(5*8-2)*delta<1
    assert F(5*9-2,5*8-2)*F(82,170)<1
    print('k=1..8 strong inequalities passed; at k=8 certified 3(5k-2)delta < 1:',3*38*delta)


if __name__=='__main__':certify()
