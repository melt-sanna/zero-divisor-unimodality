"""Exact plateau components and exits from an exhaustive total-interface sublevel."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys

def corners():
    result=set()
    for h in combinations_with_replacement(range(7),6):
        if sum(h)!=12:continue
        for row_flip in (0,1):
            for col_flip in (0,1):
                result.add(sum(1<<(6*(5-r if row_flip else r)+(5-c if col_flip else c))
                               for c in range(6) for r in range(h[c])))
    return result

forms=corners()
@lru_cache(None)
def region_loss(s):
    return 12-max((s&f).bit_count() for f in forms)

def loss(s):
    return min(map(region_loss,s))

def explore(path):
    rows=defaultdict(list)
    for line in Path(path).read_text().splitlines():
        length,*s=map(int,line.split())
        rows[length].append(tuple(sorted(s)))
    minimum={}
    total=0
    for length,states in sorted(rows.items()):
        by=defaultdict(set)
        for i,s in enumerate(states):
            for a in s:by[a].add(i)
        visited=set()
        compstats=Counter()
        for i,s in enumerate(states):
            if i in visited:continue
            stack=[i];seen_masks=set();component=[];exit_mark=False
            while stack:
                j=stack.pop()
                if j in visited:continue
                visited.add(j);component.append(states[j])
                for a in states[j]:
                    if a in seen_masks:continue
                    seen_masks.add(a)
                    exit_mark|=a in minimum
                    stack.extend(by[a]-visited)
            v=min(map(loss,component))
            compstats[(exit_mark,v)]+=1
            if (3395128,51130823,68664950784) in component:
                print("original plateau",len(component),"corner_states",sum(loss(s)==0 for s in component),
                      "exit_states",sum(any(a in minimum for a in s) for s in component),"min_loss",v)
        strict=[s for s in states if not any(a in minimum for a in s)]
        edges=(63,63<<30,sum(1<<(6*j) for j in range(6)),sum(1<<(6*j+5) for j in range(6)))
        compact=Counter(sum(a in forms and sum(bool(a&e) for e in edges)==2 for a in s) for s in strict)
        if compact:print("joint pair minimizers by compact corner count",length,dict(sorted(compact.items())))
        constrained=Counter(loss(s) for s in strict)
        print(length,len(states),"plateaus",(dict(compstats)),"strict_local_losses",dict(sorted(constrained.items())))
        for a in by:minimum[a]=min(minimum.get(a,length),length)
        total+=len(states)
    print("total",total)
if __name__=="__main__":explore(sys.argv[1])
