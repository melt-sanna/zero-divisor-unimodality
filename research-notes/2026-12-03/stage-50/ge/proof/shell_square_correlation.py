"""The eight-port square correlator and its ordinary five-vertex shell."""
from fractions import Fraction as F
from itertools import product,permutations
from functools import lru_cache
from collections import Counter
from shell_ten_cap import ROWS,INDEX,canon,hull,clip,certificate


PORTS=((0,1),(3,4),(8,9),(5,2))
ORDERS=list(permutations(range(3)))
M=canon(((0,3),(1,2),(4,9),(5,8),(6,7)))
N=canon(((0,5),(1,4),(2,9),(3,8),(6,7)))
H1=canon(((0,3),(5,8),(1,4),(2,9),(6,7)))
H2=canon(((0,5),(3,8),(1,2),(4,9),(6,7)))


def routing(modes):
    # Coordinates at each region are red, blue, previous, next.
    edge={}
    for v in range(4):
        edge[4*v+2]=4*((v-1)%4)+3
        edge[4*v+3]=4*((v+1)%4)+2
    traced=set()
    pairs=[(6,7)]
    for v,(r,b) in enumerate(PORTS):
        for k,p in enumerate((r,b)):
            u=4*v+k
            if u in traced:continue
            while True:
                traced.add(u)
                u^=modes[u//4]+1
                traced.add(u)
                if u%4<2:break
                u=edge[u]
            pairs.append((p,PORTS[u//4][u%4]))
    return canon(pairs) if len(traced)==16 else None


OUT={w:routing(w) for w in product(range(3),repeat=4)}


@lru_cache(maxsize=None)
def subset_row(sets):
    rows=[ROWS[INDEX[m]] for w in product(*sets) if (m:=OUT[w]) is not None]
    return tuple(map(sum,zip(*rows))) if rows else (0,0,0)


def strong_margin(rows):
    shape=hull((F(r[0],sum(r)),F(r[1],sum(r))) for r in rows)
    lower=None
    for a,b,c in ORDERS:
        poly=[((x,y,1-x-y)[b],(x,y,1-x-y)[c]) for x,y in shape]
        poly=clip(clip(poly,lambda p:1-2*p[0]-p[1]),lambda p:p[0]-p[1])
        for u,v in zip(poly,poly[1:]+poly[:1]):
            db,dc=v[0]-u[0],v[1]-u[1]
            points=[u]
            if db:
                t=(db-2*u[0]*db-dc)/(2*db*db)
                if 0<t<1:points.append((u[0]+t*db,u[1]+t*dc))
            for mid,low in points:
                val=low-mid*(1-mid)
                lower=val if lower is None else min(lower,val)
    return lower


def verify_alignment():
    counted=Counter(x for x in OUT.values() if x is not None)
    colors={p:i for r_b in PORTS for i,p in enumerate(r_b)}
    pure={m:n for m,n in counted.items() if all(colors[a]==colors[b] for a,b in m if a!=6)}
    assert pure=={M:1,N:1} and counted[H1]==counted[H2]==0
    # Add the (k,1,1) two-stub macro at labels 3 and 5. Both independent
    # alternatives are counted; a cap vanishes if it seals a pre-existing pair.
    for k in (1,2,5,31,257):
        modified=Counter()
        for m,count in counted.items():
            modified[m]+=k*count
            p={u:v for e in m for u,v in (e,e[::-1])}
            if p[3]==5:
                modified[m]+=count
                continue
            others=[e for e in m if 3 not in e and 5 not in e]
            modified[canon(others+[(3,p[5]),(5,p[3])])]+=count
            modified[canon(others+[(3,5),(p[3],p[5])])]+=count
        assert [modified[t] for t in (M,N,H1,H2)]==[k,k,1,1]
    row=tuple(map(sum,zip(*(ROWS[INDEX[m]] for m in OUT.values() if m is not None))))
    print("ordinary square",sum(counted.values()),"settings; target,other target,hybrids",
          counted[M],counted[N],counted[H1],counted[H2],"only species-pure configurations",len(pure),
          "complete shell counts",row,flush=True)
    weakest=None
    bad=[]
    sets_per_order=[[tuple(sorted(order[:j])) for j in (1,2,3)] for order in ORDERS]
    sigmas=Counter()
    for choices in product(range(6),repeat=4):
        rows={subset_row(ss) for ss in product(*(sets_per_order[i] for i in choices))}
        rows.discard((0,0,0))
        key=tuple(sorted(rows))
        sigmas[key]+=1
    print("ordering cones",sum(sigmas.values()),"distinct row sets",len(sigmas),flush=True)
    for rows,freq in sigmas.items():
        val=strong_margin(rows)
        weakest=val if weakest is None else min(weakest,val)
        if val<0:
            bad.append((rows,freq,val))
    print("worst normalized C^2-A(B-C)",weakest,"cones without strong certificate",sum(t[1] for t in bad),flush=True)
    assert not bad
    if bad:
        exact=min(certificate(rows,10000,16) for rows,_,_ in bad)
        print("nonlinear lower margin times 1e6",(exact*10**6).__floor__(),flush=True)


def main():
    global PORTS,OUT
    mp=dict((x,y) for p in M for x,y in (p,p[::-1]))
    npair=dict((x,y) for p in N for x,y in (p,p[::-1]))
    red=(0,3,8,5)
    for first in (1,2,4,9):
        second=npair[first]
        third=mp[second]
        blue=(first,second,third,npair[third])
        PORTS=tuple(zip(red,blue))
        OUT={w:routing(w) for w in product(range(3),repeat=4)}
        subset_row.cache_clear()
        print("square regions",PORTS,flush=True)
        verify_alignment()


if __name__=='__main__':main()
