"""Pure ordinal sums with a single comparison removed at each interface."""

from argparse import ArgumentParser
from functools import lru_cache
from random import Random
from time import perf_counter

from tracks import gamma, random_matrix, real_gamma


def graph(width, steps):
    pred=[set() for _ in range(width*(len(steps)+1))]
    for r,matrix in enumerate(steps):
        for j,other in enumerate(matrix):
            pred[(r+1)*width+j].update(r*width+i for i in (j,*other))
    return pred


def extension_counts(pred, removed):
    n=len(pred)
    masks=[sum(1<<i for i in p) for p in pred]
    omit=sum(1<<i for i in removed)
    all_mask=(1<<n)-1
    bits=n*n.bit_length()+1
    digit=(1<<bits)-1
    @lru_cache(None)
    def visit(mask, previous):
        if mask==all_mask:
            return 1
        total=0
        for i,p in enumerate(masks):
            if mask&(1<<i)==0 and (p&~mask)==0:
                total+=visit(mask|(1<<i),i) << (bits if previous>i else 0)
        return total
    value=visit(omit,-1)
    poly=[]
    while value:
        poly.append(value&digit)
        value>>=bits
    return poly


def product(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            out[i+j]+=v*w
    return out


def plus(a,b):
    return [ (a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]


def spectral_test(gs):
    a,b,c,d=gs[0,0],gs[0,1],gs[1,0],gs[1,1]
    trace=plus(a,[0]+d)
    det=[0]+plus(product(a,d),[-v for v in product(b,c)])
    trace2=product(trace,trace)
    for r in (1,2,3):
        candidate=plus(trace2,[-r*v for v in det])
        if not real_gamma(candidate):
            return r
    return None


def repeated(gammas, copies):
    # State = whether the seam entering the next block contributes an inversion.
    zero,one=[1],[0]
    for _ in range(copies-1):
        zero,one=(plus(product(zero,gammas[0,0]),product(one,gammas[1,0])),
                  [0]+plus(product(zero,gammas[0,1]),product(one,gammas[1,1])))
    return plus(product(zero,gammas[0,0]),product(one,gammas[1,0]))


def joined_graph(pred,q,p):
    n=len(pred)
    higher={k for row in pred for k in row}
    tops=set(range(n))-higher
    return pred+[({n+j for j in row} if row else tops-({p} if i==q else set()))
                 for i,row in enumerate(pred)]


def main():
    args=ArgumentParser()
    args.add_argument("--samples",type=int,default=180)
    args.add_argument("--width",type=int,default=3)
    args.add_argument("--height",type=int,default=4)
    args.add_argument("--copies",type=int,default=5)
    args.add_argument("--spectral",action="store_true")
    args=args.parse_args()
    width,height=args.width,args.height
    rng=Random(30261130)
    passed=0
    start=perf_counter()
    while passed<args.samples:
        steps=[random_matrix(rng,width,rng.uniform(0.12,0.85)) for _ in range(height-1)]
        pred=graph(width,steps)
        q=rng.randrange(width)
        p=len(pred)-width+rng.randrange(width)
        if any(row=={q} for row in pred) or any(
                all(j not in row for i,row in enumerate(pred) if i!=p) for j in pred[p]):
            continue
        gs={}
        for left in (0,1):
            for right in (0,1):
                removed=({q} if left else set())|({p} if right else set())
                gs[left,right]=gamma(extension_counts(pred,removed))
        if passed<3:
            assert gamma(extension_counts(joined_graph(pred,q,p),set())) == repeated(gs,2)
        if args.spectral:
            r=spectral_test(gs)
            if r is not None:
                print("spectral lead",r,gs,q,p,steps,flush=True)
                for copies in range(2,17):
                    if not real_gamma(repeated(gs,copies)):
                        print("NONREAL validated",copies,flush=True)
                        return
        else:
            g=repeated(gs,args.copies)
            if not real_gamma(g):
                print("NONREAL",gs,q,p,steps,g,flush=True)
                return
        passed+=1
    print("exact real-root counts passed",passed,f"width={width} height={height}",
          f"copies={args.copies} spectral={args.spectral} seconds={perf_counter()-start:.2f}",
          "first 3 double blocks checked by separate ideal recursion",flush=True)


if __name__=="__main__":
    main()
