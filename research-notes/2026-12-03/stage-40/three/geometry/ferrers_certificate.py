"""Standalone exact certificate. Area-12 corner ideals in an unweighted 6-square."""
from itertools import combinations_with_replacement
start = ["CCCBBB","CACCCB","CAACCB","CABBBB","CABBAB","AAAAAA"]
mid = ["BBBBBC","BABBCC","BAABCC","BACCCC","BACCAC","AAAAAA"]
end = ["AAAAAB","ACAABB","ACCABB","ACCCBB","ACCCBB","CCCBBB"]
board={(x,y) for x in range(6) for y in range(6)}

def conn(s):
    if not s:return False
    seen={next(iter(s))}
    while True:
        more=seen|{(x+dx,y+dy) for x,y in seen for dx,dy in ((0,1),(1,0),(0,-1),(-1,0)) if (x+dx,y+dy) in s}
        if more==seen:return seen==s
        seen=more

def decode(rows):
    p={frozenset((x,y) for x,y in board if rows[y][x]==ch) for ch in 'ABC'}
    assert all(len(s)==12 and conn(s) for s in p)
    assert set.union(set(),*p)==board
    return p

F=set()
for p in combinations_with_replacement(range(7),6):
    if sum(p)!=12:continue
    for u in (False,True):
        for v in (False,True):
            F.add(frozenset((5-x if u else x,5-y if v else y) for x,h in enumerate(p) for y in range(h)))

a,b,c=map(decode,(start,mid,end))
assert len(F)==152 and a.isdisjoint(F)
for s in sorted(a,key=lambda s:min(y*6+x for x,y in s)):
    dis=[f for f in F if not s&f]
    good=[f for f in dis if conn(board-s-f)]
    print('fixed',start[min((y,x) for x,y in s)[0]][min((y,x) for x,y in s)[1]],'disjoint',len(dis),'valid',len(good))
    assert conn(board-s) and not good
for p,q in ((a,b),(b,c)):
    fixed,=p&q
    assert conn(board-fixed)
assert c&F
print('distance to corner Ferrers set = 2')
