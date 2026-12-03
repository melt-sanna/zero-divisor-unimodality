"""Exhaust all invariant point sets in the binary permutation-module extension S4+1."""
from functools import cache
from math import factorial
from braid import partitions,center_order,symmetric_character
from crosscheck import perm
from fifth_check import flat_flags


def basis_space(basis):
    points=[0]
    for b in basis:
        points += [v^b for v in points]
    return sum(1<<(x-1) for x in points if x)


def all_spaces():
    spaces={0:()}
    for p in range(1,32):
        for s,b in list(spaces.items()):
            if s&(1<<(p-1)):
                continue
            nb=b+(p,)
            spaces.setdefault(basis_space(nb),nb)
    return sorted((len(b),s) for s,b in spaces.items())


@cache
def dim(s):
    pivots={}
    while s:
        bit=s&-s
        v=bit.bit_length()
        s^=bit
        while v:
            j=v.bit_length()
            if j not in pivots:
                pivots[j]=v
                break
            v^=pivots[j]
    return len(pivots)


def act(s,images):
    out=0
    while s:
        b=s&-s
        out |= 1<<images[b.bit_length()-1]
        s^=b
    return out


def group_series(E,ambient,images,extra):
    flats=[(k,s) for k,s in ambient if dim(s&E)==k]
    fixed=[(k,s) for k,s in flats if act(s,images)==s]
    full=(1<<31)-1
    pts=[s for k,s in fixed if k==1]
    lines=[s for k,s in fixed if k==2]
    hypers=[s for k,s in fixed if k==4]
    @cache
    def mu(x,y):
        if x==y:return 1
        return -sum(mu(x,z) for _,z in fixed if z!=y and x&z==x and z&y==z)
    def K(h):
        return sum(s&h==s for s in lines)-sum(s&h==s for s in pts)
    a=-mu(0,full)
    bp={p:mu(p,full) for p in pts}
    b=sum(bp.values())
    c=b+sum(K(h) for h in hypers)-K(full)
    if extra:
        bases=[j for j in range(31) if E>>j&1]
        g=[bases.index(images[j]) for j in bases]
        f={sum(1<<i for i,j in enumerate(bases) if s>>j&1):k for k,s in flats}
        assert flat_flags(f,5,g)==[a,b,c,c,b,a]
    t1=sum(v*v for v in bp.values())
    t2=a*K(full)
    t3=t4=0
    for h in hypers:
        bh=-sum(mu(p,h) for p in pts if p&h==p)-mu(0,h)
        outside=sum(v for p,v in bp.items() if p&h!=p)
        t3+=outside*(bh-K(h))
        t4+=(outside-a)*K(h)
    assert b*b-a*c==t1+t2+t3+t4
    return t1,t2,t3,t4,b-a,c-b


def run():
    ambient=all_spaces()
    assert len(ambient)==374
    orbits={}
    for p in range(1,32):
        tag=((p&15).bit_count(),p>>4)
        orbits[tag]=orbits.get(tag,0)|(1<<(p-1))
    types=partitions(4)
    actions=[]
    for t in types:
        coord=perm(t)+[4]
        actions.append([sum(1<<coord[j] for j in range(5) if v>>j&1)-1 for v in range(1,32)])
    ctr=negative3=tight=checked=0
    example=None
    for mask in range(1<<len(orbits)):
        E=sum(o for j,o in enumerate(orbits.values()) if mask>>j&1)
        if dim(E)!=5:continue
        extra=(ctr%53==0)
        ctr+=1
        data=[group_series(E,ambient,g,extra) for g in actions]
        checked+=len(actions)*extra
        for lam in types:
            coeff=[factorial(4)//center_order(t)*symmetric_character(lam,t) for t in types]
            nums=[sum(c*row[j] for c,row in zip(coeff,data)) for j in range(6)]
            assert all(x%24==0 for x in nums)
            m=[x//24 for x in nums]
            if m[2]<0:
                negative3+=1
                if example is None or E.bit_count()>example[0]:
                    example=(E.bit_count(),[k for j,k in enumerate(orbits) if mask>>j&1],lam,m[:4])
            assert m[4]>=0 and m[5]>=0 and sum(m[:4])>=0,(E,lam,m)
            tight+=sum(m[:4])==0
    print('Spanning invariant ground sets / available orbit unions:',ctr,'/',1<<len(orbits))
    print('Irrep tests with negative third contribution / zero final gap:',negative3,'/',tight)
    print('Largest ground set with a negative third contribution:',example)
    print('Additional independent character rows checked directly from flags:',checked)


if __name__=='__main__':
    run()
