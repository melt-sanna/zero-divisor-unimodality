"""Two-replica transfer on six exposed ports and dual triangle probes."""
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,permutations
import numpy as np


@lru_cache(maxsize=None)
def matchings(ports):
    if not ports:
        return ((),)
    return tuple(((ports[0],j),)+m for j in ports[1:]
                 for m in matchings(tuple(k for k in ports[1:] if k!=j)))


M=matchings(tuple(range(6)))
pairs=list(combinations_with_replacement(range(15),2))


def wire(m,a,b):
    d={v:w for edge in m for v,w in (edge,edge[::-1])}
    if d[a]==b:return None
    wires={e for e in m if a not in e and b not in e}
    wires.add(tuple(sorted((d[a],d[b]))))
    return tuple(sorted(wires))


def perm(m,p):
    return tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in m))


def tests():
    out=[]
    for a,b in combinations(range(6),2):
        remaining=tuple(i for i in range(6) if i not in (a,b))
        boundary=matchings(remaining)
        mapped=[boundary.index(s) if (s:=wire(m,a,b)) is not None else -1 for m in M]
        for negative in combinations(range(3),2):
            row=[]
            for i,j in pairs:
                x,y=mapped[i],mapped[j]
                row.append(0 if x<0 or y<0 or x==y else -1 if tuple(sorted((x,y)))==negative else 1)
            out.append(tuple(row))
    return out


def transfers(include_equal_cap=False):
    out=[]
    for a,b in combinations(range(6),2):
        p=list(range(6))
        p[a],p[b]=b,a
        targets=[list(range(15)),[M.index(perm(m,p)) for m in M],
                 [M.index(tuple(sorted(z+((a,b),)))) if (z:=wire(m,a,b)) is not None else -1 for m in M]]
        for r in range(3):
            maps=[]
            for first,second in [(r,v) for v in range(3) if r!=v]+[(v,r) for v in range(3) if r!=v]:
                mapped=[]
                for i,j in pairs:
                    x,y=targets[first][i],targets[second][j]
                    mapped.append(pairs.index(tuple(sorted((x,y)))) if min(x,y)>=0 else len(pairs))
                maps.append(mapped)
            out.append(np.array(maps))
        if include_equal_cap:
            mapped=[]
            for i,j in pairs:
                x,y=targets[2][i],targets[2][j]
                mapped.append(pairs.index(tuple(sorted((x,y)))) if min(x,y)>=0 else len(pairs))
            out.append(np.array([mapped]))
    return out


def pull(row,maps):
    return np.pad(row,(0,1))[maps].sum(axis=0)


def verify_certificate():
    from pathlib import Path
    from math import lcm
    import json
    cert=json.loads(Path(__file__).with_name("complement-six-certificate.json").read_text())
    reps=cert["representatives"]
    transforms=[]
    for permutation in permutations(range(6)):
        image=[M.index(perm(m,permutation)) for m in M]
        transforms.append([pairs.index(tuple(sorted((image[i],image[j])))) for i,j in pairs])
    transforms=np.array(transforms)
    orbit=set()
    for rep in reps:
        orbit.update(map(tuple,np.array(rep)[transforms].tolist()))
    rows=sorted(orbit)
    assert set(tests()).issubset(orbit)
    assert all(rep[k]>=0 for rep in reps for k,(i,j) in enumerate(pairs) if i==j)
    maps=transfers(include_equal_cap=True)
    decompositions=cert["decompositions"]
    assert len(decompositions)==len(reps)*len(maps)
    count=0
    for rep in reps:
        for action in maps:
            target=pull(np.array(rep),action).tolist()
            terms=decompositions[count]
            count+=1
            common=1
            for idx,num,den in terms:
                assert 0<=idx<len(rows) and num>=0 and den>0
                common=lcm(common,den)
            for k,x in enumerate(target):
                assert common*x >= sum(num*(common//den)*rows[idx][k] for idx,num,den in terms)
    print("six ports:",len(M),"matchings,",len(pairs),"symmetric joint coordinates")
    print("verified",len(reps),"representatives,",len(orbit),"distinct relabelings,",
          len(maps),"generator actions,",count,"exact componentwise certificates")
    print("all",len(tests()),"one-cap triangle tests included; every initial matching allowed")


if __name__=='__main__':
    verify_certificate()
