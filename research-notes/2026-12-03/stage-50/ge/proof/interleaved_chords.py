"""Finite transfer for two interlaced chords threading a two-wire boundary strip."""
from itertools import product
from math import exp, log


def tensor(bits):
    # Boundary ports 0=left input, 1=right input, 2=left output, 3=right output.
    # Site numbers 0 and 1 are chords A,B; 2,3,4 are two-wire time intervals.
    seq=[[],[]]
    seen=[0,0]
    for k,v in enumerate((0,1,0,1)):
        seq[bits[k]].append((v,seen[v]))
        seen[v]+=1
        if k<3:
            for lane in range(2):
                seq[lane].append((2+k,lane))
    edge={}
    for l,word in enumerate(seq):
        points=[(5,l)]
        for v,i in word:
            points.extend([(v,2*i),(v,2*i+1)])
        points.append((5,2+l))
        for a,b in zip(points[::2],points[1::2]):
            edge[a],edge[b]=b,a
    out={}
    for modes in product(range(3),repeat=5):
        # I pairs 01,23; X pairs 03,12; E pairs 02,13
        def trace(start):
            v,i=edge[5,start]
            steps=0
            while v!=5:
                v,i=edge[v,i^(1,3,2)[modes[v]]]
                steps+=1
            return i,steps
        end,n=trace(0)
        other=next(p for p in (1,2,3) if p!=end)
        _,m=trace(other)
        if n+m==10:
            out[modes]={2:0,3:1,1:2}[end]
    return out


def reduced(interval):
    # Each normalized gate has sum of through-weights one.
    r=exp(-2*interval)
    return ((1+r)/2,(1-r)/2,interval)


def blocks(bits,times):
    from math import prod
    tab=tensor(bits)
    w=list(map(reduced,times))
    result=[[[0.]*3 for _ in range(3)] for _ in range(3)]
    for modes,output in tab.items():
        result[modes[0]][modes[1]][output]+=prod(row[k] for row,k in zip(w,modes[2:]))
    return result


def gap(v):
    i,x,e=v
    return (i+x)*log((i+x)/(i-x))-2*e


def derivative(base,delta):
    i,x,e=base
    a,b,c=delta
    s,d=i+x,i-x
    return (a+b)*(log(s/d)+1)-s*(a-b)/d-2*c


def first_and_mixed(table):
    """Scale-free gap log(S/D)-2E/S at the boundary (where S=1)."""
    base=table[0][0]
    def add(rows):
        return [sum(x) for x in zip(*rows)]
    p=add(table[i][0] for i in (1,2))
    q=add(table[0][i] for i in (1,2))
    pq=add(table[i][j] for i in (1,2) for j in (1,2))
    i,x,e=base
    s,d=i+x,i-x
    def k(v):
        return v[0]+v[1]-s*(v[0]-v[1])/d
    hp,hq=derivative(base,p),derivative(base,q)
    hpq=derivative(base,pq)+k(p)*k(q)/s
    return hp/s,hq/s,(hpq-(p[0]+p[1])*hq/s-(q[0]+q[1])*hp/s)/s


if __name__=='__main__':
    from itertools import product
    # Separate all four endpoint times; the signs also follow from the
    # exact zero-outer-interval polynomials and continuity.
    times=(log(101/100)/2,log(3)/2,log(101/100)/2)
    for bits in product(range(2),repeat=4):
        if not bits[0]:
            data=blocks(bits,times)
            assert abs(gap(data[0][0]))<1e-12
            val=first_and_mixed(data)
            print(''.join(map(str,bits)),*(round(x,9) for x in val))
