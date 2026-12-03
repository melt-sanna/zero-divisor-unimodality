"""All alternating scalar deformations of the six-dimensional bad pencil,
up to explicit block-diagonal linear changes preserving its two-dimensional span."""
from blocks import glue,rep
from packed import adjacent
from native import spectrum
from itertools import combinations,product
from functools import reduce
from operator import xor
n=6
pairs=list(combinations(range(n),2))
base=glue([rep(1,0),rep(2,3)])
def pack(f,bit):
    return sum((f[i][j]>>bit&1)<<k for k,(i,j) in enumerate(pairs))
g,h=pack(base,0),pack(base,1)
def canonical(a):
    return min(a,a^g,a^h,a^g^h)
def basis(d):
    def walk(cols,span):
        if len(cols)==d:
            yield cols
            return
        for v in range(1,2**d):
            if v not in span:
                yield from walk(cols+(v,),span|{v^u for u in span})
    return walk((),{0})
def induced(cols):
    return [sum(((((cols[i]>>s)&(cols[j]>>t))^((cols[i]>>t)&(cols[j]>>s)))&1)<<l
                for l,(s,t) in enumerate(pairs)) for i,j in pairs]
def action(rows,a):
    return sum(((v&a).bit_count()%2)<<i for i,v in enumerate(rows))
def group():
    # Enumerate automorphisms on each direct summand separately.
    gens=[]
    for v in basis(2): gens.append(induced(v+(4,8,16,32)))
    for w in basis(4):
        rows=induced((1,2)+tuple(z<<2 for z in w))
        if canonical(action(rows,g))==canonical(action(rows,h))==0:
            gens.append(rows)
    return gens
def main():
    gens=group()
    print('generator candidates',len(gens),flush=True)
    seen=set()
    vectors=set()
    for a in range(2**15):
        if canonical(a)!=a or a in seen:continue
        todo=[a];seen.add(a)
        while todo:
            u=todo.pop()
            for z in gens:
                v=canonical(action(z,u))
                if v not in seen:
                    seen.add(v);todo.append(v)
        m=[row.copy() for row in base]
        for k,(i,j) in enumerate(pairs):
            if a>>k&1:m[i][j]|=4;m[j][i]|=4
        c=spectrum(adjacent(6,m));vectors.add(tuple(c))
        for k in range(2,len(c)-1):
            if c[k-1]*c[k+1]<=c[k]**2:continue
            t=8
            while t*c[k+1]<=c[k]:t*=2
            print('dip',a,k,c[k]/c[k+1],c[k-1]/c[k],flush=True)
            if t*c[k]<c[k-1]:print('WITNESS',t,m,c,flush=True);return
    print('total cosets',len(seen),'distinct vectors',len(vectors),flush=True)
if __name__=='__main__':main()
