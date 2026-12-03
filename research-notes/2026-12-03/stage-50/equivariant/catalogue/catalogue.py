"""Full automorphism groups on the small Mayhew--Royle catalogue, exact integer arithmetic."""
from collections import Counter
from functools import cache
from hashlib import md5
from itertools import permutations
import json
from pathlib import Path
import sys
import numpy as np
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"symmetry"))
from groups import flat_flags
from flag_inverse import compositions,z_terms

DBHASH="66777481824f5426a1469bafde130c82"
READMEHASH="75e7761fc58b008f10778eb9be4a8a02"
HERE=Path(__file__).resolve().parent

@cache
def permdata(n):
    ps=np.array(list(permutations(range(n))),dtype=np.uint8)
    images=np.zeros((len(ps),1<<n),dtype=np.uint16)
    for j in range(1,1<<n):
        x=j&-j
        images[:,j]=images[:,j-x]+np.left_shift(1,ps[:,x.bit_length()-1],dtype=np.uint16)
    return ps,images

def automorphisms(n,rank):
    r=rank[-1]
    ps,im=permdata(n)
    # A permutation is an automorphism iff it preserves the subset of r-bases.
    allr=[s for s in range(1<<n) if s.bit_count()==r]
    bases=[s for s in allr if rank[s]==r]
    nonbases=[s for s in allr if rank[s]<r]
    keep=np.arange(len(ps))
    ranks=np.asarray(rank)
    if len(bases)<=len(nonbases):
        for s in bases:keep=keep[ranks[im[keep,s]]==r]
    else:
        for s in nonbases:keep=keep[ranks[im[keep,s]]!=r]
    return tuple(keep.tolist())

class Group:
    def __init__(self,n,ids):
        ps=permdata(n)[0][list(ids)]
        N=len(ids)
        unit=tuple(range(n))
        assert tuple(ps[0])==unit
        powers=np.array([n**i for i in range(n)],dtype=np.int64)
        keys=ps@powers
        order=np.argsort(keys)
        sortedkeys=keys[order]
        inv=np.argsort(ps,axis=1)
        def lookup(arr):
            key=arr@powers
            loc=np.searchsorted(sortedkeys,key)
            assert np.array_equal(sortedkeys[loc],key)
            return order[loc]
        rows=np.arange(N)[:,None]
        classes=np.full(N,-1,dtype=np.int32)
        reps=[]
        for i in range(N):
            if classes[i]>=0:continue
            reps.append(i)
            x=lookup(ps[rows,ps[i][inv]])
            assert np.all(classes[x]==-1)
            classes[x]=len(reps)-1
        self.sizes=np.bincount(classes).tolist()
        self.perms=[ps[i].tolist() for i in reps]
        self.ps=ps;self.inv=inv;self.reps=reps;self.lookup=lookup;self.classes=classes
        self.ops=None

    def exact(self,f):
        if self.ops is None:
            # At g evaluate (f*delta_D)(g)=sum_x f(x) delta_D(x^-1 g).
            c=len(self.reps)
            self.ops=[]
            for i in self.reps:
                d=self.classes[self.lookup(self.inv[:,self.ps[i]])]
                self.ops.append(np.bincount(self.classes*c+d,minlength=c*c).reshape(c,c))
        mat=sp.Matrix([list(np.array(f,dtype=object)@op) for op in self.ops])
        # Convolution is self-adjoint because f is a real character.
        # Eigenvalues |G| m_chi/dim chi are nonnegative iff det(tI+mat)
        # has only nonnegative coefficients (all roots are real).
        return all(v>=0 for v in (-mat).charpoly().all_coeffs())

# Keep only a small group cache; memory is independent of catalogue length.
from functools import lru_cache
@lru_cache(maxsize=48)
def groupdata(n,ids):
    return Group(n,ids)

def independent_recurrence(flats,r,g):
    def stable(s):
        return all(bool(s>>i&1)==bool(s>>j&1) for i,j in enumerate(g))
    pos=sorted((k,s) for s,k in flats.items() if stable(s))
    mu={}
    qs={}
    for k,F in pos:
        sub=[(j,G) for j,G in pos if j<k and G&F==G]
        mu[F,F]=1
        for j,G in reversed(sub):
            mu[G,F]=-sum(mu[G,K] for _,K in sub if K&G==G)
        p=[0]*(k+1)
        for j,G in sub:
            c=k-j
            trace=(-1)**c*mu[G,F]
            for i,v in enumerate(qs[G]):p[c+i]+=v*trace
        qs[F]=[p[k-i]-p[i] for i in range((k-1)//2+1)] if k else [1]
    return [p[max(i,r-i)] for i in range(r+1)]

def test(rank,mid):
    n=(len(rank)-1).bit_length();r=rank[-1]
    if r<=3:return {"id":mid,"n":n,"r":r,"case":"rank<=3"}
    if any(rank[1<<i]==0 or any(rank[(1<<i)|(1<<j)]<2 for j in range(i)) for i in range(n)):
        return {"id":mid,"n":n,"r":r,"case":"simplification"}
    full=(1<<n)-1
    flats={s:rank[s] for s in range(1<<n) if all(rank[s|1<<i]>rank[s] for i in range(n) if not s>>i&1)}
    ids=automorphisms(n,rank)
    g=groupdata(n,ids)
    vals=[flat_flags(flats,r,p) for p in g.perms]
    assert all(v>=0 for v in vals[0])
    diag=ex=0
    seen=set()
    for i in range(1,r):
        for j in range(i,r-i+1):
            f=tuple(v[i]*v[j]-v[i-1]*v[j+1] for v in vals)
            if f in seen:continue
            seen.add(f)
            if f[0]>=sum(s*abs(v) for s,v in zip(g.sizes[1:],f[1:])):diag+=1
            else:
                assert g.exact(f),(mid,n,r,i,j,f)
                ex+=1
    audited=bool(ex) or mid%31==0
    if audited:
        for p,v in zip(g.perms,vals):assert independent_recurrence(flats,r,p)==v,(mid,p)
    return {"id":mid,"n":n,"r":r,"audited":audited,"case":"full","group":len(ids),"classes":len(g.perms),"dominant":diag,"exact":ex,"dimensions":vals[0]}

def run(db):
    with db.open("rb") as f:
        from hashlib import file_digest
        assert file_digest(f,"md5").hexdigest()==DBHASH
    assert md5((HERE/"readme-source.md").read_bytes()).hexdigest()==READMEHASH
    records=[];sizes=Counter()
    with db.open("rb") as stream:
        for mid,line in enumerate(stream):
            row=line.rstrip(b"\r\n")
            if mid==0:assert row==b"NULL";row=b"0"
            n=(len(row)-1).bit_length()
            assert len(row)==2**n and not row.strip(b"0123456789"[:n+1])
            sizes[n]+=1
            if n>8:continue
            rank=[b-48 for b in row]
            rec=test(rank,mid)
            records.append(rec)
            if mid%250==0:print("through M",mid,flush=True)
    assert sum(sizes.values())==385370
    full=[x for x in records if x["case"]=="full"]
    print("size distribution",dict(sorted(sizes.items())))
    print("covered",len(records),"case counts",dict(Counter(x["case"] for x in records)))
    print("full-group dominance tests",sum(x["dominant"] for x in full),"exact character tests",sum(x["exact"] for x in full))
    (HERE/"results.jsonl").write_text("".join(json.dumps(x,separators=(",",":"))+"\n" for x in records),encoding="utf8")
if __name__=="__main__":run(Path(sys.argv[1]))


