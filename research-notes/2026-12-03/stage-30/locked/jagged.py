"""Test a repeatable pentomino band bounded by an arbitrary row-dependent seam."""

from argparse import ArgumentParser
from functools import lru_cache
from seams import compatible, pointed, source


@lru_cache(None)
def transpose(t):
    return tuple(sorted((y,x) for x,y in t))


def vertical(a,b):
    return compatible(transpose(a),transpose(b))


def pump(board,step):
    w,h=len(board),len(board[0])
    # Row y is copied from B at x<a[y], and from B shifted east by step
    # at x>=a[y]. Every nearest-neighbor pair of different copies is tested.
    old={}
    longest=0
    for y in range(h):
        new={}
        for a in range(step,w+1):
            if not compatible(board[a-1][y],board[a-step][y]):
                continue
            if y==0:
                new[a]=[a]
                continue
            for b,path in old.items():
                if abs(a-b)>step:
                    continue
                if b<a:
                    ok=all(vertical(board[x-step][y-1], board[x][y]) for x in range(b,a))
                else:
                    ok=all(vertical(board[x][y-1], board[x-step][y]) for x in range(a,b))
                if ok:
                    new[a]=path+[a]
                    break
        if not new:
            return [],longest
        old=new
        longest+=1
    return next(iter(old.values())),longest


def expand(board,path,step,repeats):
    w,h=len(board),len(board[0])
    def old(x,y):
        if x<path[y]:
            return x
        shift=min(1+(x-path[y])//step,repeats)
        return x-shift*step
    return tuple(tuple(board[old(x,y)][y] for y in range(h))
                 for x in range(w+repeats*step))


def audit(board):
    w,h=len(board),len(board[0])
    for x in range(w):
        for y in range(h):
            if any(not (0<=x+i<w and 0<=y+j<h) for i,j in board[x][y]):
                return False
            if x and not compatible(board[x-1][y],board[x][y]):
                return False
            if y and not vertical(board[x][y-1],board[x][y]):
                return False
    return True


def survey(path):
    best={}
    for name,rows in source(path):
        for reflected in (False,True):
            board=pointed([r[::-1] for r in rows] if reflected else rows)
            assert audit(board)
            for d in range(1,len(board)+1):
                cuts,depth=pump(board,d)
                size=len(board)
                if depth>best.get(size,(0,))[0]:
                    best[size]=(depth,name,reflected,d)
                if cuts:
                    assert audit(expand(board,cuts,d,1))
                    assert audit(expand(board,cuts,d,3))
                    print("PUMP",name,"reflected",reflected,"step",d,"cuts",cuts,flush=True)
    print("longest prefixes",best,flush=True)


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("source_file")
    survey(parser.parse_args().source_file)
