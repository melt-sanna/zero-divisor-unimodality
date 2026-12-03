"""Exact clique counts by isotropic/anisotropic projective points (prime fields)."""
from argparse import ArgumentParser
from functools import cache
from itertools import product
from math import comb


def point_counts(p, diagonal):
    dim = len(diagonal)
    points = [a for a in product(range(p),repeat=dim) if next((x for x in a if x),0)==1]
    edges = []
    norm = []
    for a in points:
        products = [sum(t*x*y for t,x,y in zip(diagonal,a,b))%p for b in points]
        v = len(edges)
        norm.append(bool(products[v]))
        edges.append(sum(1 << i for i,c in enumerate(products) if c and i!=v))
    @cache
    def motifs(mask):
        if not mask:
            return {(0,0):1}
        bit = mask&-mask
        i = bit.bit_length()-1
        rest = mask^bit
        answer = motifs(rest).copy()
        for (a,b),count in motifs(rest & edges[i]).items():
            key = (a+norm[i],b+(not norm[i]))
            answer[key] = answer.get(key,0)+count
        return answer
    return motifs((1<<len(points))-1)


def expand(coeff, p, w):
    size = (p-1)*w
    # coefficient of x^b (1+x)^(size*j)
    terms={}
    for (a,b),count in coeff.items():
        for j in range(a+1):
            key = (b,size*j)
            terms[key] = terms.get(key,0)+count*size**b*comb(a,j)*(-1)**(a-j)
    answer=[0]*(max(b+n for b,n in terms)+1)
    for (offset,n),v in terms.items():
        binom=1
        for k in range(n+1):
            answer[k+offset] += v*binom
            binom=binom*(n-k)//(k+1)
    answer[1]+=w-1
    assert answer[0]==1 and min(answer)>0
    return answer


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("prime",type=int,choices=[2,3,5,7,11,13])
    parser.add_argument("dimension",type=int)
    parser.add_argument("last",type=int)
    parser.add_argument("--powers",type=int,default=2)
    args=parser.parse_args()
    p=args.prime
    spectrum=point_counts(p,[1]*(args.dimension-1)+[args.last])
    for h in range(1,args.powers+1):
        w=p**h
        c=expand(spectrum,p,w)
        assert c[1]==w*p**args.dimension-1
        drops=[i for i in range(1,len(c)) if c[i]<c[i-1]]
        rises=[i for i in range(1,len(c)) if c[i]>c[i-1]]
        print(f"p={p} d={args.dimension} last={args.last} w={w} alpha={len(c)-1} "
              f"first_drop={min(drops,default=len(c))} last_rise={max(rises,default=0)}")
