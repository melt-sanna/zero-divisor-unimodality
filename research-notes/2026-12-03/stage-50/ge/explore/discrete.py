"""Full discrete independent weight choices, with a rigorous algebraic certificate."""
from itertools import permutations
import numpy as np
from macro import topologies, path_tensor


def main():
    weights=np.array(list(permutations((5,4,3))),dtype=np.int64)
    total=0
    for n,number in [(8,4),(9,4),(10,2)]:
        for i,(g,term) in enumerate(topologies(n,n+100,number)):
            t=path_tensor(g,term).astype(np.int64)
            def prefix(t,left):
                if left:
                    for w in weights:
                        yield from prefix(np.tensordot(w,t,axes=(0,0)),left-1)
                else:
                    yield t
            count=0
            for slab in prefix(t,n-6):
                for _ in range(6):
                    slab=np.moveaxis(np.tensordot(weights,slab,axes=(1,0)),0,-2)
                p=np.sort(slab.reshape(-1,3),axis=1)
                c,b,a=p.T
                # 12^10 exceeds the int64 square threshold; switch to
                # Python integers if a cross product might overflow.
                if int(a.max())>3000000000:
                    c,b,a=(v.astype(object) for v in (c,b,a))
                assert (c>0).all() and ((b-c)*a<=c*c).all()
                count+=len(c)
            assert count==6**n
            total+=count
            print(n,i,'assignments',count,'strong bound passed',flush=True)
    print('total',total,flush=True)


if __name__=='__main__':
    main()

