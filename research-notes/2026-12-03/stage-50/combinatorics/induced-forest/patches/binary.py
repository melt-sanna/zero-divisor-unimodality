"""Find a finite lower-bound certificate with two arbitrarily decorated child faces."""
import numpy as np
import argparse
from branch import S,C,BASE,N,compile_template,rotations,margin,merge

def search(cap,with_cube,max_depth):
    templates=[compile_template(S)]
    if with_cube:
        basecube=compile_template(C)
        # Up to two dynamic faces, all other faces are empty.
        for i in range(5):
            for j in range(i):
                templates.append([(t,w,(ix[j],ix[i])) for t,w,ix in basecube if all(BASE[s]==0 for k,s in enumerate(ix) if k not in (i,j))])
    arrays=[]
    for template in templates:
        array=[]
        for t in range(len(BASE)):
            choices={(w,i,j) for o,w,(i,j) in template if o==t}
            array.append(np.array(list(choices),dtype=np.int64).reshape(-1,3).T)
        arrays.append(array)
    # All states including disconnected alternatives must be retained, not clipped from below.
    perms=np.array(list(rotations(tuple(range(len(BASE))))),dtype=int)
    profiles=np.array([BASE],dtype=np.int64)
    for d in range(max_depth):
        frontier=profiles.tolist()
        def insert(p):
            nonlocal frontier
            if any(all(a<=b for a,b in zip(q,p)) for q in frontier):
                return
            frontier=[q for q in frontier if not all(a<=b for a,b in zip(p,q))]
            frontier.append(p)
        for left in profiles:
            for array in arrays:
                out=np.full((len(profiles),len(BASE)),N,dtype=np.int64)
                for t,(w,i,j) in enumerate(array):
                    if len(w):
                        u=left[i]
                        v=profiles[:,j]
                        out[:,t]=np.minimum(cap,np.max(np.where((u>N)&(v>N),u+v+w,N),axis=1))
                for p in out:
                    for q in np.unique(p[perms],axis=0):
                        insert(q.tolist())
        new=np.array(sorted(frontier))
        low=min(margin(p) for p in new)
        print('round',d+1,'profiles',len(new),'minimum certified margin',low,flush=True)
        if np.array_equal(new,profiles):
            print('CLOSED',flush=True)
            return
        if low<0:
            print('cap or induction family insufficient',flush=True)
            return
        profiles=new
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cap',type=int,default=24)
    p.add_argument('--cube',action='store_true')
    p.add_argument('--rounds',type=int,default=12)
    a=p.parse_args()
    search(a.cap,a.cube,a.rounds)
