"""Check the global K transfer independently on the connected four-triangle book."""
from functools import cache
from fifth_check import geom, image, partitions, perm, center_order, symmetric_character


def run():
    # p=e_0, outer page points e_i and e_i+e_0.
    points=[1]+[v for i in range(1,5) for v in (1<<i,(1<<i)+1)]
    flats=geom(points,5)
    records=[]
    for shape in partitions(4):
        pages=perm(shape)
        action=[0]+[1+2*pages[i]+j for i in range(4) for j in (0,1)]
        fixed={f:h for f,h in flats.items() if image(action,f)==f}
        top=(1<<len(points))-1
        @cache
        def mu(x,y):
            return 1 if x==y else -sum(mu(x,z) for z in fixed if z!=y and x&z==x and z&y==z)
        def k(y):
            return sum((1 if r==2 else -1) for z,r in fixed.items() if r in (1,2) and z&y==z)
        def beta(y):
            return -sum(mu(x,y) for x,r in fixed.items() if r==1 and x&y==x)-mu(0,y)
        outside=[h for h,r in fixed.items() if r==4 and not h&1]
        bp=mu(1,top)
        assert all(bp==mu(0,h) for h in outside)
        K=-mu(0,top)*k(top)
        charged=sum(mu(0,h)*k(h) for h in outside)
        local=next(h for h in outside if h==sum(1<<(1+2*i) for i in range(4)))
        records.append((bp*(beta(local)-k(local)),K-charged,
                        K+sum(bp*(beta(h)-k(h)) for h in outside)))
    for irrep in partitions(4):
        vals=[]
        for i in range(3):
            a=sum(24//center_order(c)*symmetric_character(irrep,c)*r[i] for c,r in zip(partitions(4),records))
            assert a%24==0
            vals.append(a//24)
        assert min(vals[1:])>=0
        print(irrep,'marked deficit; unused K transfer; K plus entire p-slice:',vals)
        if irrep==(2,2):
            assert vals[0]==-1


if __name__=='__main__':
    run()
