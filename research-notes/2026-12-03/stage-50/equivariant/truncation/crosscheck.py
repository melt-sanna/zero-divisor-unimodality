from pathlib import Path
import sys
from wreath import partitions,multipart,truncations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'symmetry'))
from groups import flat_flags,lattice


def permutation(parts):
    p=[]
    for l in parts:
        off=len(p)
        p.extend(off+(j+1)%l for j in range(l))
    return p


def verify(b,s,n):
    local=list(partitions(b))
    flats={}
    for r in range(2,n*s):
        def rank(mask):
            return min(r,sum(min(s,((mask>>(b*j))%2**b).bit_count()) for j in range(n)))
        flats[r]=lattice(b*n,r,rank)
    count=0
    for cl in multipart(n,len(local)):
        g=[]
        for shape,cycles in zip(local,cl):
            h=permutation(shape)
            for l in cycles:
                off=len(g)//b
                for j in range(l):
                    g.extend(b*(off+(j+1)%l)+(h[v] if j+1==l else v) for v in range(b))
        prediction=truncations(s,n,cl,local)
        for r,f in flats.items():
            assert list(prediction[r])==flat_flags(f,r,g)
            count+=1
    print('direct fixed-flat trace checks b,s,n',b,s,n,':',count)


if __name__=='__main__':
    for b,s,n in [(3,2,3),(4,3,2),(4,2,3)]:
        verify(b,s,n)
