"""Recover the published 48-square from the internal-adjacency strokes in its SVG."""
import re,os
from xml.etree import ElementTree
from pathlib import Path
from itertools import combinations
from functools import cache
from collections import Counter,defaultdict
SVG=Path(os.environ['TEMP'])/'locked-polyomino-original-v5-20261130'/'Images'/'H48-V01.svg'
D=((1,0),(-1,0),(0,1),(0,-1))
def adjacent(p):
    return [(p[0]+a,p[1]+b) for a,b in D]
def extract(path=SVG):
    nodes={(x,y) for x in range(48) for y in range(48)}
    edges=defaultdict(set)
    for el in ElementTree.parse(path).getroot().iter('{http://www.w3.org/2000/svg}path'):
        m=re.fullmatch(r'M ([-.\d]+) ([-.\d]+) L ([-.\d]+) ([-.\d]+)',el.attrib['d'])
        assert m,el.attrib
        x,y,xx,yy=[round((float(s)-60)/80) for s in m.groups()]
        a,b=(x,y),(xx,yy)
        assert a in nodes and b in nodes and b in adjacent(a),(a,b)
        edges[a].add(b);edges[b].add(a)
    tiles=[]
    while nodes:
        first=nodes.pop();stack=[first];piece={first}
        while stack:
            for q in edges[stack.pop()]&nodes:
                stack.append(q);piece.add(q);nodes.remove(q)
        assert len(piece)==6,piece
        tiles.append(frozenset(piece))
    return sorted(tiles,key=min)
def normalized(s):
    x0=min(x for x,y in s);y0=min(y for x,y in s)
    return tuple(sorted((x-x0,y-y0) for x,y in s))
@cache
def partitions(canonical):
    n=len(canonical);assert n==12
    masks=[sum(1<<j for j,q in enumerate(canonical) if q in adjacent(p)) for p in canonical]
    def connected(mask):
        seen=0;front=mask&-mask
        while front:
            bit=front&-front;front^=bit;seen|=bit
            front|=masks[bit.bit_length()-1]&mask&~seen
        return seen==mask
    answer=0
    for half in combinations(range(1,12),5):
        mask=1+sum(1<<i for i in half)
        if connected(mask) and connected(4095^mask): answer+=1
        if answer>=2:return answer
    return answer
def good(a,b):
    if a&b:return False
    # In a strict equal-size trade both new districts must meet both old ones.
    # A single contact edge cannot belong to each of two disjoint districts.
    contacts=0
    for p in a:
        contacts+=sum(q in b for q in adjacent(p))
        if contacts>=2:break
    if contacts<2:return True
    return partitions(normalized(a|b))==1
def check(tiles):
    ids={p:i for i,t in enumerate(tiles) for p in t}
    assert len(ids)==6*len(tiles)
    pairs={tuple(sorted((i,ids[q]))) for p,i in ids.items() for q in adjacent(p) if q in ids and ids[q]!=i}
    bad=[(i,j) for i,j in pairs if not good(tiles[i],tiles[j])]
    return len(pairs),bad
if __name__=='__main__':
    tiles=extract()
    print('48-square',len(tiles),'hexominoes; adjacent pairs, nonlocked:',check(tiles),flush=True)
    print('oriented hexominoes',Counter(normalized(t) for t in tiles).most_common(6))
