import numpy as np
from connected_six import *
from two_copy import trail


def canonical_connections(a,b,c):
    fixed=[(2*j,2*j+1) for j in range(a)]
    fixed += [(6+2*j,6+2*j+1) for j in range(b)]
    fixed += [(2*a+j,6+2*b+j) for j in range(c)]
    return fixed


def labelled_laws(unlabelled):
    permrows=[[states.index(tuple(p[m[p.index(i)]] for i in range(6))) for m in states] for p in permutations(range(6))]
    return np.array(sorted({tuple(w[i] for i in row) for w in unlabelled for row in permrows}),dtype=np.int64)


def census(W,tag):
    for a,b,c in ((0,0,4),(1,0,3),(1,1,2),(2,0,2)):
        fixed=canonical_connections(a,b,c)
        mat=np.zeros((3,15,15),dtype=np.int64)
        for i,j in product(range(15),repeat=2):
            h=trail(fixed,states[i],states[j])
            if h>=0:mat[h,i,j]=1
        lo=Fraction(1)
        worst=None
        passed=0
        strong_failed=0
        for i in range(0,len(W),80):
            t=np.array([(W[i:i+80]@m)@W.T for m in mat])
            small,mid,large=np.sort(t,axis=0)
            strong_failed+=int(((mid-small)*large>small*small).sum())
            low=t.min(axis=0)
            tot=t.sum(axis=0)
            assert (tot>0).all()
            j,k=np.unravel_index((low/tot).argmin(),low.shape)
            cand=Fraction(int(low[j,k]),int(tot[j,k]))
            assert (low*cand.denominator>=tot*cand.numerator).all()
            if cand<lo:
                lo=cand
                worst=t[:,j,k].tolist()
            passed+=low.size
        print(tag,'fixed internal/cross',a,b,c,'pairs',passed,'min coordinate',lo,'at',worst,'strong failures',strong_failed,flush=True)


def main():
    graphs=list(matrices((3,)*6))
    laws=[weights(g) for g in graphs]
    census(labelled_laws(laws),'connected')
    simple=[w for g,w in zip(graphs,laws) if len(set(g))==9 and all(a!=b for a,b in g)]
    census(labelled_laws(simple),'simple')


if __name__=='__main__':
    main()

