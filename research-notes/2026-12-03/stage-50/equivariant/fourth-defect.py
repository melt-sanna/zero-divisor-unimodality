"""Catalogue trace of D=H1(lines,planes) - (lines-points), including colored simplifications."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from functools import cache
import gzip,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'catalogue'))
from catalogue import automorphisms, groupdata
from groups import image


def check(rank,mid):
    n=(len(rank)-1).bit_length()
    live=[i for i in range(n) if rank[1<<i]]
    classes=[]
    for i in live:
        if not any(i in a for a in classes):
            classes.append([j for j in live if rank[(1<<i)|(1<<j)]==1])
    v=len(classes)
    simple=[rank[sum(1<<c[0] for i,c in enumerate(classes) if mask>>i&1)] for mask in range(1<<v)]
    colors=tuple(len(c) for c in classes)
    return classify(tuple(simple),colors),v,colors


@cache
def classify(rank,colors):
    from catalogue import permdata
    n=len(colors)
    ids=tuple(i for i in automorphisms(n,rank) if all(colors[v]==colors[w] for v,w in enumerate(permdata(n)[0][i])))
    g=groupdata(n,ids)
    flats={a:h for a,h in enumerate(rank) if all(rank[a|1<<i]>h for i in range(n) if not a>>i&1)}
    vals=[]
    for perm in g.perms:
        fixed=[(a,h) for a,h in flats.items() if image(perm,a)==a]
        p=sum(h==1 for a,h in fixed)
        l=[a for a,h in fixed if h==2]
        h=[a for a,h in fixed if h==3]
        flags=sum(a&b==a for a in l for b in h)
        vals.append(flags-2*len(l)-len(h)+1+p)
    if vals[0]>=sum(w*abs(x) for w,x in zip(g.sizes[1:],vals[1:])) or g.exact(vals):
        return None
    f=(1<<n)-1
    connected=not any(rank[a]+rank[f^a]==4 for a in range(1,f))
    nonbases=[list(c) for c in combinations(range(n),4) if rank[sum(1<<i for i in c)]<4]
    splits=[a for a in range(1,f+1) if rank[a]+rank[f^a]==4]
    components=[a for a in splits if not any(b!=a and b&a==b for b in splits)]
    component_sizes_ranks=sorted((a.bit_count(),rank[a]) for a in components)
    return dict(connected=connected,component_sizes_ranks=component_sizes_ranks,nonbases=nonbases,group=len(ids),class_sizes=g.sizes,
                permutations=g.perms,character=vals)


def run(path):
    cases=Counter()
    out=[]
    with gzip.open(path,'rb') as stream:
        for mid,line in enumerate(stream):
            if mid>2197:break
            x=line.strip()
            if x[-1:]!=b'4':continue
            rank=[v-48 for v in x]
            rec,n,cols=check(rank,mid)
            cases[(len(cols),rec is not None)]+=1
            if rec is not None:
                out.append(dict(id=mid,size=(len(rank)-1).bit_length(),simple_size=n,colors=cols,**rec))
    here=Path(__file__).resolve().parent
    (here/'fourth-defect.jsonl').write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in out),encoding='utf8')
    print('By simplification size and defect failure:',dict(sorted(cases.items())))
    print('Failures as (ground size,id,simple size,connected simplification,nonbasis count):')
    print([(t['size'],t['id'],t['simple_size'],t['connected'],len(t['nonbases'])) for t in out])
    print('Simple failures:',[(t['id'],t['group'],t['character'],len(t['nonbases'])) for t in out if t['size']==t['simple_size']])


if __name__=='__main__':
    run(Path(sys.argv[1]))

