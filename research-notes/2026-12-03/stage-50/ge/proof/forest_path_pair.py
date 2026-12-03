"""Independent refined counts and an explicit route-preserving injection."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations
from random import Random
from forest_pair import families, index


def routes(edges,mask):
    """All vertex-simple root-to-root paths in the selected edge set (edge IDs)."""
    out=[]
    def walk(v,seen,p):
        if v==1:
            out.append(p)
            return
        for j,(u,w) in enumerate(edges):
            if mask>>j&1 and v in (u,w):
                other=u+w-v
                if other not in seen:
                    walk(other,seen|{other},p+(j,))
    walk(0,{0},())
    return out


def inject(vertices,ends,f,u,first):
    """Map (forest, unicycle, marked first arc) to an ordered tree edge partition."""
    others=vertices-{0,1}
    if not others:
        assert len(ends)==2 and not f and len(first)==1
        return set(first),u-set(first)
    inc={v:{j for j,e in ends.items() if v in e} for v in others}
    # In the presence of a valid input the roots together use >=5 incidences
    # unless there are only two vertices: a forest with other vertices must
    # use at least one root edge as well as the four unicycle incidences.
    v=min(v for v in others if len(inc[v])<=3)
    at=inc[v]
    left=f-at
    right=u-at
    rem={j:e for j,e in ends.items() if j not in at}
    if len(at)==2:
        assert len(f&at)==len(u&at)==1 and not first&at
        a,b=inject(vertices-{v},rem,left,right,first)
        return a|(f&at), b|(u&at)
    assert len(at)==3
    singleton,double=(f&at,u&at) if len(f&at)==1 else (u&at,f&at)
    assert len(singleton)==1 and len(double)==2
    virtual=max(ends)+1
    rem[virtual]=tuple(sum(ends[j])-v for j in sorted(double))
    if double<=f:
        left=left|{virtual}
    else:
        right=right|{virtual}
    if first&at:
        assert double<=first
        first=(first-double)|{virtual}
    a,b=inject(vertices-{v},rem,left,right,first)
    if virtual in a:
        return (a-{virtual})|double, b|singleton
    assert virtual in b
    return a|singleton, (b-{virtual})|double


def projection(edges,p,q,kind):
    if kind=='paths':
        return p,q
    if kind=='linked exits':
        return (p[0],p[-1]),(q[0],q[-1])
    if kind=='coarsened colors':
        # Distinct half-edge colors at the two endpoints; deliberately repeat.
        return tuple(sorted((p[0]%2,q[0]%2))),tuple(sorted((p[-1]%3,q[-1]%3)))
    raise ValueError(kind)


def check_squarefree(n,edges):
    trees,forests,unicycles=families(n,edges)
    full=(1<<len(edges))-1
    tt=Counter()
    for t in trees:
        if full^t in trees:
            p,=routes(edges,t)
            q,=routes(edges,full^t)
            tt[p,q]+=1
    requested=Counter()
    used=set()
    for f in forests:
        u=full^f
        if u not in unicycles:
            continue
        arcs=routes(edges,u)
        assert len(arcs)==2
        for p,q in permutations(arcs):
            requested[p,q]+=1
            fs={j for j in range(len(edges)) if f>>j&1}
            us=set(range(len(edges)))-fs
            a,b=inject(set(range(n)),dict(enumerate(edges)),fs,us,set(p))
            aa=sum(1<<j for j in a)
            bb=sum(1<<j for j in b)
            assert a.isdisjoint(b) and aa^bb==full and aa in trees and bb in trees
            assert routes(edges,aa)==[p] and routes(edges,bb)==[q]
            assert aa not in used
            used.add(aa)
    assert not (requested-tt)
    return len(used),len(requested)


def coefficients(n,edges):
    trees,forests,unicycles=families(n,edges)
    tree_paths={t:routes(edges,t)[0] for t in trees}
    cycle_paths={u:routes(edges,u) for u in unicycles}
    size=len(edges)
    for kind in ['paths','linked exits','coarsened colors']:
        lhs=Counter()
        rhs=Counter()
        for t,p in tree_paths.items():
            for v,q in tree_paths.items():
                lhs[index(t,size)+index(v,size),projection(edges,p,q,kind)]+=1
        for u,arcs in cycle_paths.items():
            assert len(arcs)==2
            for p,q in permutations(arcs):
                key=projection(edges,p,q,kind)
                for f in forests:
                    rhs[index(f,size)+index(u,size),key]+=1
        assert not (rhs-lhs)
        repeated=sum(any((m>>(2*j))%4==2 for j in range(size)) for m,_ in rhs)
        print('polynomial',n,kind,'demand bins',len(rhs),'repeated-edge bins',repeated,
              'strict demand bins',sum(lhs[k]>v for k,v in rhs.items()),flush=True)


def main():
    rng=Random(3107)
    for n in range(2,8):
        types=[(i,j) for i in range(n) for j in range(i,n)]
        if n<=4:
            graphs=combinations_with_replacement(types,2*n-2)
        else:
            graphs=[]
            for _ in range(150):
                # Sample guaranteed nonempty domains: choose a separating forest and
                # a two-root simple cycle with an attached spanning forest.
                order=list(range(2,n))
                rng.shuffle(order)
                g=[]
                for i,v in enumerate(order):
                    g.append(tuple(sorted((v,rng.choice([0,1]+order[:i])))))
                rng.shuffle(order)
                length=rng.randrange(2,n+1)
                inner=order[:length-2]
                split=rng.randrange(len(inner)+1)
                cyc=[0]+inner[:split]+[1]+inner[split:]
                g.extend(tuple(sorted((v,w))) for v,w in zip(cyc,cyc[1:]+cyc[:1]))
                for i,v in enumerate(order[length-2:]):
                    g.append(tuple(sorted((v,rng.choice(cyc+order[length-2:length-2+i])))))
                rng.shuffle(g)
                graphs.append(tuple(g))
        count=images=bins=0
        for g in graphs:
            i,j=check_squarefree(n,g)
            count+=1
            images+=i
            bins+=j
        print('squarefree n',n,'graphs',count,'distinct images within graphs',images,
              'demand path bins',bins,flush=True)
    coefficients(3,((0,1),(0,1),(0,2),(1,2),(1,2),(2,2)))
    coefficients(4,((0,1),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(3,3)))
    coefficients(5,((0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4),(3,4)))
    # Both exit bijections occur on the same unordered edge sets.
    cross=((0,2),(0,3),(1,4),(1,5),(2,4),(2,5),(3,4),(3,5))
    joint=defaultdict(set)
    for u in families(6,cross)[2]:
        p,q=routes(cross,u)
        pairs=tuple(sorted(((p[0],p[-1]),(q[0],q[-1]))))
        joint[tuple(sorted((p[0],q[0]))),tuple(sorted((p[-1],q[-1])))].add(pairs)
    assert len(joint[((0,1),(2,3))])==2
    coefficients(6,cross)
    print('two opposite exit bijections on common unordered exits',sorted(joint[((0,1),(2,3))]))


if __name__=='__main__':
    main()

