"""Independently reconstruct and enumerate all eight archive graphs at labels 4--7."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import re
import tarfile

root=Path(__file__).resolve().parent
archive=root/'leading_4-19.tar.bz2'
expected='14b06ed6f3aea382ff824d578c73df4e6dc5cb4380acfade8443758a2c6f649b'


def counts(n,edges):
    incident=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        incident[u].append(2*i)
        incident[v].append(2*i+1)
    assert all(len(row)==4 for row in incident)
    options=[]
    for a,b,c,d in incident:
        options.append([((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))])
    hist=Counter()
    for local in product(*options):
        mate=[None]*(2*len(edges))
        for pairs in local:
            for a,b in pairs:
                mate[a],mate[b]=b,a
        unseen=set(range(len(mate)))
        loops=0
        while unseen:
            h=next(iter(unseen))
            loops+=1
            while h in unseen:
                unseen.remove(h)
                unseen.remove(h^1)
                h=mate[h^1]
        hist[loops]+=1
    return [hist[k] for k in range(max(hist)+1)]


def main():
    digest=sha256(archive.read_bytes()).hexdigest()
    assert digest==expected
    print('Retained archive SHA-256',digest)
    settings=graphs=0
    with tarfile.open(archive,'r:bz2') as tar:
        for label in range(4,8):
            for row in tar.extractfile(f'leading_{label}'):
                fields=row.decode('ascii').strip().split(';')
                nickel=fields[0].strip()
                blocks=nickel.split('/')[1:-1]
                n=len(blocks)
                assert n==label+2
                edges=[(u,int(v)) for u,neighbors in enumerate(blocks) for v in neighbors]
                assert all(u<v<n for u,v in edges)
                literal=[tuple(map(int,e)) for e in re.findall(r'UndirectedEdge\[(\d+),(\d+)\]',fields[1])]
                assert Counter(literal)==Counter(edges)
                found=counts(n,edges)
                assert found==[int(x) for x in fields[4].split(',')]
                assert sum(found)==3**n
                graphs+=1
                settings+=sum(found)
                print(label,n,nickel,found)
    print('graphs',graphs,'individual transition settings',settings)


if __name__=='__main__':
    main()
