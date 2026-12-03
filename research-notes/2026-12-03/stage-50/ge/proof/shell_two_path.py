"""Keep an actual path of two ordinary exterior switches on the five-vertex shell."""
from itertools import combinations,product,permutations
from collections import Counter
from fractions import Fraction as F
from shell_ten_cap import ROWS,INDEX,canon,certificate,hull,clip,MM
from terminal_shell import matchings,exp_interval


def far_graphs(ports):
    from collections import defaultdict
    from shell_forest_ten import owners
    by_owner=defaultdict(list)
    for v in ports:
        by_owner[owners[v] if v<10 else 5+(v-10)//2].append(v)
    bins=[by_owner[k] for k in sorted(by_owner)]
    # Exhaust pole-to-pole multiplicities at the smallest nonempty pole.
    # Partners at higher poles are chosen in increasing owner order.
    def visit(current,lower,edges):
        while current<len(bins) and not bins[current]:
            current+=1
            lower=current
        if current==len(bins):
            yield tuple(edges)
            return
        x=bins[current].pop()
        for j in range(max(current,lower),len(bins)):
            if not bins[j]:continue
            y=bins[j].pop()
            edges.append(tuple(sorted((x,y))))
            yield from visit(current,j,edges)
            edges.pop()
            bins[j].append(y)
        bins[current].append(x)
    yield from visit(0,0,[])


def path_rows(d,ends,compress=False):
    # On the distinguished path, each node has a left and right path end and
    # two spare ends. All local settings give boundary matchings of this tree.
    spare=tuple(range(10,10+2*d))
    left,right=ends
    local=[]
    for choices in product((1,2,3),repeat=d):
        outside={}
        for i in range(d-1):
            outside[4*i+1]=4*(i+1)
            outside[4*(i+1)]=4*i+1
        boundary={0:left,4*(d-1)+1:right}
        for i in range(d):
            boundary[4*i+2]=spare[2*i]
            boundary[4*i+3]=spare[2*i+1]
        trace={}
        for u,x in boundary.items():
            v=u
            while True:
                v^=choices[v//4]
                if v in boundary:break
                v=outside[v]
            trace[x]=boundary[v]
        local.append(trace)
    far_ports=tuple(i for i in range(10) if i not in ends)+spare
    family=far_graphs(far_ports) if compress else matchings(far_ports)
    for far in family:
        link={u:v for pair in far for u,v in (pair,pair[::-1])}
        base=[p for p in far if p[1]<10]
        free=tuple(sorted(set(range(10))-{v for p in base for v in p}))
        total=[0,0,0]
        for small in local:
            traced=set()
            pairing=list(base)
            for start in free:
                if start in traced:continue
                u=start
                along_local=(u in ends)
                while True:
                    traced.add(u)
                    u=(small if along_local else link)[u]
                    if u<10:break
                    along_local=not along_local
                traced.add(u)
                pairing.append((start,u))
            if len(traced)!=len(free)+2*d:continue
            q=ROWS[INDEX[canon(pairing)]]
            for i in range(3):total[i]+=q[i]
        if max(total):
            yield far,tuple(total)


def near_witness(rows):
    # Find equal-top crossings of hull edges; exact strict violation is
    # checked by the rational exponential bound in the caller.
    shape=hull((F(r[0],sum(r)),F(r[1],sum(r))) for r in set(rows))
    for i,j,k in permutations(range(3)):
        for a,b in zip(shape,shape[1:]+shape[:1]):
            a=(*a,1-sum(a));b=(*b,1-sum(b))
            da,db=a[i]-a[j],b[i]-b[j]
            if da==db or da*db>0:continue
            w=db/(db-da)
            c=w*a[k]+(1-w)*b[k]
            if c>=F(1,3):continue
            exp_lo,_=exp_interval((2-2*c)/(1+c))
            if exp_lo>(1+c)/(1-3*c):
                return (i,j,k),a,b,w,c


def main(d):
    cases=((0,1),(0,2),(0,6),(0,9),(6,7),(6,9)) if d==2 else ((0,2),(0,6),(0,9),(6,9))
    for ends in cases:
        sources={}
        n=0
        for far,row in path_rows(d,ends,d>2):
            sources.setdefault(row,far)
            n+=1
        gap=certificate(sources)
        print("ends",ends,"rows",n,"distinct",len(sources),"gap floor times 1e6",(10**6*gap).__floor__(),flush=True)
        if gap<=0:
            witness=near_witness(sources)
            print("invalid formal hull witness",witness,flush=True)
            if witness:
                _,a,b,w,c=witness
                for p in (a,b):
                    r=next(r for r in sources if tuple(F(x,sum(r)) for x in r)==p)
                    print("row",r,"far",sources[r],flush=True)


def chain_limits():
    from shell_ten_cap import step
    for ends in ((0,1),(0,2),(0,6),(0,9),(6,7),(6,9)):
        one=step(ROWS,*ends)
        for length in range(1,101):
            rows=[tuple(x+(length-1)*y for x,y in zip(a,b)) for a,b in zip(one,ROWS)]
            witness=near_witness(rows)
            if witness:
                print("ends",ends,"chain length",length,"least normalized coordinate",witness[-1],
                      "convex weight of the first normalized point",witness[-2])
                break
        else:
            raise AssertionError("No certified obstruction found")


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--length",type=int,choices=(2,3,4),default=2)
    parser.add_argument("--chain-limits",action="store_true")
    args=parser.parse_args()
    if args.chain_limits:
        chain_limits()
    else:
        main(args.length)
