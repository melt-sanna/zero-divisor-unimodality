"""A terminal-shell layer, followed by an arbitrary ten-port routing network."""
from fractions import Fraction as F
from itertools import combinations,permutations
from shell_forest_ten import MM,owners,shellrow


def canon(edges):
    return tuple(sorted(tuple(sorted(e)) for e in edges))


INDEX={m:i for i,m in enumerate(MM)}
ROWS=[shellrow(m) for m in MM]


def step(rows,a,b):
    result=[]
    for i,m in enumerate(MM):
        f={v:w for e in m for v,w in (e,e[::-1])}
        if f[a]==b:
            result.append(tuple(2*x for x in rows[i]))
        else:
            pre=[e for e in m if a not in e and b not in e]
            j=INDEX[canon(pre+[(a,f[b]),(b,f[a])])]
            k=INDEX[canon(pre+[(a,b),(f[a],f[b])])]
            result.append(tuple(x+y+z for x,y,z in zip(rows[i],rows[j],rows[k])))
    return result


def hull(points):
    p=sorted(set(points))
    def det(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def side(points):
        chain=[]
        for q in points:
            while len(chain)>=2 and det(chain[-2],chain[-1],q)<=0:
                chain.pop()
            chain.append(q)
        return chain
    if len(p)<2:return p
    return side(p)[:-1]+side(reversed(p))[:-1]


def clip(poly,function):
    result=[]
    for u,v in zip(poly,poly[1:]+poly[:1]):
        fu,fv=function(u),function(v)
        if fu>=0:result.append(u)
        if fu*fv<0:
            result.append(tuple((fv*x-fu*y)/(fv-fu) for x,y in zip(u,v)))
    return result


def certificate(rows,resolution=1000,terms=8):
    shape=hull((F(r[0],sum(r)),F(r[1],sum(r))) for r in set(rows))
    lower=None
    for order in permutations(range(3)):
        bc=[((x,y,1-x-y)[order[1]],(x,y,1-x-y)[order[2]]) for x,y in shape]
        bc=clip(clip(bc,lambda p:1-2*p[0]-p[1]),lambda p:p[0]-p[1])
        if not bc:continue
        # All specified convex combinations lie inside this polygon.
        # A uniform rational interval bound on each narrow b strip.
        for j in range((12*resolution)//100,resolution//2):
            lo,hi=F(j,resolution),F(j+1,resolution)
            piece=clip(clip(bc,lambda p:p[0]-lo),lambda p:hi-p[0])
            if not piece:continue
            b_min=min(p[0] for p in piece)
            b_max=max(p[0] for p in piece)
            c_min=min(p[1] for p in piece)
            r=c_min/(1-b_min-c_min)
            val=(1-b_max)*sum(r**k/k for k in range(1,2*terms,2))-b_max
            lower=val if lower is None else min(val,lower)
        assert min(b for b,c in bc)>=F(12,100) and max(b for b,c in bc)<=F(50,100)
    return lower


def main():
    groups={}
    for a,b in combinations(range(10),2):
        typ=tuple(sorted((owners[a],owners[b])))
        # Symmetry of vertices 0,1,2.
        if typ[1]<3:
            typ=('small-same' if typ[0]==typ[1] else 'small-distinct',)
        elif typ[0]<3:
            typ=('small',typ[1])
        if typ not in groups:
            groups[typ]=[]
        groups[typ].append((a,b))
    for typ,locations in groups.items():
        rows=step(ROWS,*locations[0])
        u,v=locations[0]
        wire_rows=[r for m,r in zip(MM,ROWS) if (u,v) in m]
        switch_margin=certificate(rows)
        wire_margin=certificate(wire_rows)
        if typ!=(3,3):
            assert min(switch_margin,wire_margin)>0
        print(typ,"count",len(locations),"representative",locations[0],
              "rational gap lower bounds (rounded down to 1e-6) switch, wire",
              (10**6*switch_margin).__floor__(),(10**6*wire_margin).__floor__(),flush=True)


if __name__=='__main__':
    main()
