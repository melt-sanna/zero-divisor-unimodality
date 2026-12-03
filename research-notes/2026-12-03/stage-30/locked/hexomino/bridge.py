"""Search locked connectors between complete translated or reflected 48 squares."""
from functools import cache
from collections import defaultdict
from time import perf_counter
from source import normalized,extract,adjacent,good
from seam import pose
import argparse
@cache
def shapes(n):
    if n==1:return [((0,0),)]
    return sorted({normalized(set(t)|{q}) for t in shapes(n-1) for p in t for q in adjacent(p) if q not in t})

def bridge(left,right,w,limit):
    h=48
    board={(x,y) for x in range(w) for y in range(h)}
    rim=[frozenset((x-48,y) for x,y in t) for t in left if any(x==47 for x,y in t)]
    rim += [frozenset((x+w,y) for x,y in t) for t in right if any(x==0 for x,y in t)]
    rimat={q:t for t in rim for q in t}
    by=defaultdict(set);tiles=[];near=[]
    for shape in shapes(6):
        for a in range(w-max(x for x,y in shape)):
            for b in range(h-max(y for x,y in shape)):
                t=frozenset((a+x,b+y) for x,y in shape)
                across={q for p in t for q in adjacent(p)}-t
                if any(not good(t,u) for u in {rimat[q] for q in across if q in rimat}):continue
                i=len(tiles);tiles.append(t);near.append(across&board)
                for c in t:by[c].add(i)
    calls=0
    @cache
    def pair(i,j):return good(tiles[i],tiles[j])
    def search(rem,path,choices):
        nonlocal calls
        calls+=1
        if calls>limit:raise TimeoutError
        if not rem:return path
        p=min(rem,key=lambda c:len(by[c]&choices))
        for i in sorted(choices&by[p]):
            bad=set.union(*(by[q] for q in tiles[i]))
            exposed=set.union(set(),*(by[q] for q in near[i]))&choices-bad
            bad|={j for j in exposed if not pair(i,j)}
            ans=search(rem-tiles[i],path+[i],choices-bad)
            if ans is not None:return ans
        return None
    try:
        result=search(board,[],set(range(len(tiles))))
        out=None if result is None else [sorted(tiles[i]) for i in result]
    except TimeoutError:out='UNKNOWN'
    return out,len(tiles),calls
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('widths',type=int,nargs='+');ap.add_argument('--budget',type=int,default=5000);args=ap.parse_args()
    left=extract()
    for k in (0,4):
        for w in args.widths:
            start=perf_counter();res,size,calls=bridge(left,pose(left,k),w,args.budget)
            print('width',w,'pose',k,'placements',size,'search nodes',calls,'seconds',round(perf_counter()-start,2),
                  'solution',res if not isinstance(res,list) else 'FOUND',flush=True)
            if isinstance(res,list):print(res,flush=True);break
