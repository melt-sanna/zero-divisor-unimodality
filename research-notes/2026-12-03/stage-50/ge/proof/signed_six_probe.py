"""Search for a six-wire rank drop between rank-two two-layer blocks."""
import numpy as np
from signed_even_reset import Signed,matchings,modspace
from itertools import product


def search():
    s=Signed(6);layers=matchings(tuple(range(6)));n=len(s.basis)
    one=np.eye(n,dtype=np.int64)
    ops={e:s.apply(one,[e]) for e in s.gates}
    cuts=[]
    for a,b in product(layers,repeat=2):
        v=s.apply(one,a+b)
        if np.linalg.matrix_rank(v)==2:
            rows=[i for i in range(n) if v[i].any()]
            i=rows[0];j=next(j for j in rows if np.linalg.matrix_rank(v[[i,j]])==2)
            cuts.append((a+b,v[[i,j]],v))
    seed,_,z=cuts[0]
    cols=[i for i in range(n) if z[:,i].any()]
    i=cols[0];j=next(j for j in cols if np.linalg.matrix_rank(z[:,[i,j]])==2)
    start=z[:,[i,j]]
    stacked=np.array([r for _,r,_ in cuts])
    print("cut words",len(cuts),"seed",seed,flush=True)
    # Float rank only selects probe rows; vanishing is verified as an integer product.
    def rec(v,path,left):
        probe=stacked@v
        determinant=probe[:,0,0]*probe[:,1,1]-probe[:,0,1]*probe[:,1,0]
        for i in np.flatnonzero(determinant==0):
            word=seed+tuple(path)+cuts[i][0]
            exact=s.apply(np.eye(n,dtype=object),word)
            print('candidate',word,'rank',np.linalg.matrix_rank(np.array(exact,dtype=float)),flush=True)
            return word
        if left:
            for e,g in ops.items():
                if path and path[-1]==e:continue
                w=rec(g@v,path+[e],left-1)
                if w:return w
    for depth in range(7):
        print("testing depth",depth,flush=True)
        found=rec(start,[],depth)
        if found:return found


if __name__=='__main__':search()
