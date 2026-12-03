"""Two identical six-ports joined by two wires: test peak criterion and all deterministic closures."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import combinations, permutations
from math import gcd
from functools import reduce
import random
import numpy as np
from brauer_finite import state_space
from brauer_three import cap,edges,mult,vertical

states=state_space()
pairs=list(combinations(range(3),2))
marks=list(combinations(range(6),2))
ident=states.index(vertical(range(3)))
pair_index=list(combinations(range(15),2))+[(i,i) for i in range(15)]


def trail(fixed,ma,mb):

    adj=[[] for _ in range(12)]
    for i,j in edges(ma)+[(a+6,b+6) for a,b in edges(mb)]+fixed:
        adj[i].append(j)
        adj[j].append(i)
    ends=[i for i,x in enumerate(adj) if len(x)==1]
    seen=set()
    for s in ends:
        if s in seen:
            continue
        t,prev=s,None
        while True:
            seen.add(t)
            nex=[v for v in adj[t] if v!=prev]
            if not nex:
                break
            prev,t=t,nex[0]
        if s==ends[0]:
            channel=ends.index(t)-1
    return channel if len(seen)==12 else -1


def tables():
    # Fix the two marked ports to 4,5 for wiring; relabel the signature per mark.
    by_mark=[]
    for p,q in marks:
        order=[i for i in range(6) if i not in (p,q)]+[p,q]
        by_mark.append([states.index(tuple(order[m[order.index(i)]] for i in range(6))) for m in states])
    caprows=[];openrows=[]
    for m in states:
        isc=m[4]==5
        projected=m[0] if m[0]<4 else m[9-m[0]]
        caprows.append([int(isc and projected==i) for i in (1,2,3)])
        openrows.append([int(not isc and projected==i) for i in (1,2,3)])
    ends=[0,1,2,3,6,7,8,9]
    choices=[]
    compressed={}
    for seams in [[(4,10),(5,11)],[(4,11),(5,10)]]:
        for used in combinations(ends,4):
            a,*others=used
            for b in others:
                c,d=[i for i in others if i!=b]
                ex=[(a,b),(c,d)]
                mat=np.zeros((3,len(pair_index)),dtype=np.uint8)
                for col,(i,j) in enumerate(pair_index):
                    for u,v in ([(i,j),(j,i)] if i!=j else [(i,j)]):
                        h=trail(seams+ex,states[u],states[v])
                        if h>=0: mat[h,col]+=1
                key=tuple(sorted(row.tobytes() for row in mat))
                if key not in compressed:
                    compressed[key]=len(choices)
                    choices.append(((seams,ex),mat))
    return np.array(by_mark), np.array(caprows),np.array(openrows),choices


def gates():
    out=[]
    near=[]
    for k,n in [(7,3),(15,6),(31,9)]:
        a=((k+1)**n+(k-1)**n)//2
        b=((k+1)**n-(k-1)**n)//2
        c=n*(k+1)**(n-1)
        div=reduce(gcd,(a,b,c))
        near.extend(permutations((a//div,b//div,c//div)))
    for pair in pairs:
        a,b=pair
        perm=list(range(3))
        perm[a],perm[b]=perm[b],perm[a]
        options=[vertical(range(3)),vertical(perm),cap(a,b)]
        for z in [(1,1,1)]+[tuple(k if v==j else 1 for v in range(3)) for k in (3,11,61,401) for j in range(3)]+list(permutations((5,4,3)))+list(permutations((13,6,5)))+near:
            mat=np.zeros((15,15),dtype=np.int64)
            for i,m in enumerate(states):
                for q,w in zip(options,z):
                    target=mult(m,q)
                    if target is not None:mat[i,states.index(target)]+=w
            out.append((pair,z,mat))
    return out


def score(v,by,capr,openr):
    ps=v[by]
    c=ps@capr
    o=ps@openr
    C=c.sum(axis=1)
    O=o.sum(axis=1)
    denom=(2*C+O)*O
    peaks=np.stack([2*(c[:,i]*o[:,j]+c[:,j]*o[:,i])/np.maximum(denom,1e-300) for i,j in pairs])
    a,b=np.unravel_index(peaks.argmax(),peaks.shape)
    return float(peaks[a,b]),int(a),int(b)


def exact_sig(word,G):
    v=np.eye(15,dtype=object)[ident]
    for j in word: v=v@G[j][2].astype(object)
    return v//reduce(gcd,v)


def all_closures(v,by,choices):
    mat=np.array([m for e,m in choices],dtype=float)
    ps=np.array(v,dtype=float)[by]
    ps/=ps.sum(axis=1)[:,None]
    u=np.array([ps[:,i]*ps[:,j] for i,j in pair_index]).T
    vals=(u@mat.reshape(-1,len(pair_index)).T).reshape(len(marks),len(choices),3)
    # Only finite nondegenerate cases (all our gates have positive weights).
    vals.sort(axis=2)
    c,b,a=vals.transpose(2,0,1)
    with np.errstate(divide='ignore',invalid='ignore'):
        gap=b/(a+c)-np.arctanh(c/a)
    gap=np.where((a>0)&(b>1e-8*a),gap,-np.inf)
    return np.unravel_index(gap.argmax(),gap.shape),float(gap.max())


def verify_exact(v,by,choices):
    from fractions import Fraction
    from collections import Counter
    counts=Counter()
    packed=[[(int(j),int(row[j])) for j in np.flatnonzero(row)] for _,mat in choices for row in mat]
    for ix in by:
        ss=v[ix]
        w=[ss[i]*ss[j] for i,j in pair_index]
        allrows=[sum(k*w[j] for j,k in row) for row in packed]
        for start in range(0,len(allrows),3):
            c,b,a=sorted(allrows[start:start+3])
            if not a:
                counts['zero']+=1
            elif b*a<=c*(a+c):
                counts['linear lower bound']+=1
            else:
                r=Fraction(c,a)
                total=0
                for h in range(1,402,2):
                    total+=r**h/h
                    if Fraction(b,a+c)<=total:
                        break
                else:
                    raise ArithmeticError(('exact certificate failed; inspect candidate',a,b,c))
                counts['atanh series']+=1
    return counts


def main():
    rng=random.Random(31429)
    by,capr,openr,choices=tables()
    G=gates()
    mats=[m.astype(float)/m.max() for _,_,m in G]
    print('cuts',len(by),'closures per cut 210 times 2 seam orders, unique symmetrized tests',len(choices),flush=True)
    best=(-1,None)
    candidates=[]
    for start in range(150):
        n=rng.choice([3,4,5,6,8,10,14,20])
        word=[rng.randrange(len(G)) for _ in range(n)]
        def assess(word):
            v=np.eye(15)[ident]
            for j in word: v=v@mats[j]
            return score(v,by,capr,openr)[0]
        value=assess(word)
        for _ in range(6*n):
            p=rng.randrange(n)
            old=word[p]
            word[p]=rng.randrange(len(G))
            new=assess(word)
            if new>value:
                value=new
            else:
                word[p]=old
        if value>best[0]:best=value,word[:]
        candidates.append((value,word[:]))
    from collections import Counter
    exact_tests=Counter()
    strongest=(-float('inf'),None)
    for _,w in sorted(candidates,reverse=True)[:35]:
        v=exact_sig(w,G)
        exact_tests.update(verify_exact(v,by,choices))
        point,gap=all_closures(v,by,choices)
        if gap>strongest[0]:strongest=gap,(w,point)
    # Separate ascent on the actual final signature, not on the peak proxy.
    packed=np.array([m for _,m in choices],dtype=float).reshape(-1,len(pair_index)).T
    ix,jx=np.array(pair_index).T
    def direct(word):
        v=np.eye(15)[ident]
        for h in word:v=v@mats[h]
        ps=v[by]
        vals=((ps[:,ix]*ps[:,jx])@packed).reshape(len(marks),len(choices),3)
        vals.sort(axis=2)
        c,b,a=vals.transpose(2,0,1)
        with np.errstate(divide='ignore',invalid='ignore'):
            total=a+b+c
            beta=b/total
            gamma=c/total
            f=-.5*(1-beta)*np.expm1(-2*beta/(1-beta))
            ratios=(beta-gamma)/(beta-f)
        ratios=np.where((b>=.10*a)&(a>0),ratios,-np.inf)
        return float(ratios.max())
    direct_best=(-1,None)
    for _ in range(60):
        n=rng.choice([4,6,8,12,17])
        w=[rng.randrange(len(G)) for j in range(n)]
        val=direct(w)
        for j in range(5*n):
            pos=rng.randrange(n)
            old=w[pos]
            w[pos]=rng.randrange(len(G))
            nv=direct(w)
            if nv>val:
                val=nv
            else:
                w[pos]=old
        if val>direct_best[0]:
            direct_best=val,w[:]
        exact_tests.update(verify_exact(exact_sig(w,G),by,choices))
    print('direct-ascent max normalized asymmetry (violation above 1; B/A>=.10)',direct_best[0],flush=True)
    value,word=best
    v=exact_sig(word,G)
    _,pair,mark=score(np.array(v,float)/sum(v),by,capr,openr)
    ss=v[by[mark]]
    c=ss@capr
    o=ss@openr
    i,j=pairs[pair]
    num=2*(c[i]*o[j]+c[j]*o[i])
    den=(2*sum(c)+sum(o))*sum(o)
    print('best peak ratio',value,'exact',num,'/',den,'cut',marks[mark],'pairs',(i,j),flush=True)
    print('best peak sequence',[(G[j][0],G[j][1]) for j in word],flush=True)
    print('max tested closure gap B/(A+C)-atanh(C/A) with B/A>1e-8',strongest[0],flush=True)
    print('exact four-terminal tests',dict(exact_tests),flush=True)
    print('candidate seed 31429, peak-optimized starts 150, top closures checked 35.',flush=True)


if __name__=='__main__':
    main()



