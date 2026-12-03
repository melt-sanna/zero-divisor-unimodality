"""Test the stronger local obstruction A(H)(beta(H)-K_H) on the simple catalogue failures."""
from pathlib import Path
from functools import cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'catalogue'))
from catalogue import automorphisms,groupdata
from groups import image


def run():
    here=Path(__file__).resolve().parent
    hits=[]
    for line in (here/'fourth-defect.jsonl').read_text().splitlines():
        x=json.loads(line)
        if x['size']!=x['simple_size']:
            continue
        n=x['size']
        nb={sum(1<<i for i in c) for c in x['nonbases']}
        bases=[v for v in range(1<<n) if v.bit_count()==4 and v not in nb]
        rank=[max((v&b).bit_count() for b in bases) for v in range(1<<n)]
        g=groupdata(n,automorphisms(n,rank))
        assert g.perms==x['permutations']
        flats={a for a in range(1<<n) if all(rank[a|1<<i]>rank[a] for i in range(n) if not a>>i&1)}
        row=[]
        for p,d in zip(g.perms,x['character']):
            fixed={a for a in flats if image(p,a)==a}
            @cache
            def mu(a):
                return 1 if a==0 else -sum(mu(f) for f in fixed if f!=a and f&a==f)
            row.append(mu((1<<n)-1)*d)
        good=row[0]>=sum(w*abs(v) for w,v in zip(g.sizes[1:],row[1:])) or g.exact(row)
        if not good:
            hits.append((x['id'],n,x['connected'],len(nb),sum(a*b for a,b in zip(g.sizes,row))//x['group']))
    print('Negative weighted simple examples, as (ID,n,connected,nonbases,trivial multiplicity):',hits)


if __name__=='__main__':
    run()
