"""Test directed joins and repeated bands in the author's pentomino tilings."""

import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import re


STEPS = ((0,1),(0,-1),(1,0),(-1,0))


def connected(points):
    todo = [next(iter(points))]
    visited = set(todo)
    for x,y in todo:
        for dx,dy in STEPS:
            q = x+dx,y+dy
            if q in points and q not in visited:
                visited.add(q)
                todo.append(q)
    return len(visited)==len(points)


def source(path):
    lines=Path(path).read_text().splitlines()
    for i,line in enumerate(lines):
        if not re.fullmatch(r"S\d+-\w+",line):
            continue
        size=int(line.split("-")[0][1:])
        j=i+1
        while j<len(lines) and (not lines[j] or "{" in lines[j] or "..." in lines[j]):
            j+=1
        rows=lines[j:j+size]
        assert len(rows)==size and all(len(s)==size for s in rows)
        yield line,rows


def pointed(rows):
    h,w=len(rows),len(rows[0])
    pending={(x,y) for x in range(w) for y in range(h)}
    result={}
    while pending:
        p=pending.pop()
        tile=[p]
        for x,y in tile:
            for dx,dy in STEPS:
                q=x+dx,y+dy
                if q in pending and rows[q[1]][q[0]]==rows[p[1]][p[0]]:
                    pending.remove(q)
                    tile.append(q)
        assert len(tile)==5
        for x,y in tile:
            result[x,y]=tuple(sorted((i-x,j-y) for i,j in tile))
    return tuple(tuple(result[x,y] for y in range(h)) for x in range(w))


@lru_cache(None)
def compatible(a,b):
    left=frozenset(a)
    right=frozenset((x+1,y) for x,y in b)
    if right==left:
        return True
    if left & right:
        return False
    union=left|right
    pivot=min(union)
    for chosen in combinations(sorted(union-{pivot}),len(a)-1):
        c=frozenset((*chosen,pivot))
        if c not in (left,right) and connected(c) and connected(union-c):
            return False
    return True


def band_possible(a,b):
    return all(compatible(c,d) for c,d in zip(a,b))


def variants(rows):
    for _ in range(4):
        yield rows
        yield [r[::-1] for r in rows]
        rows=list(map("".join,zip(*rows[::-1])))


def directed_cycle(edges):
    marked={}
    for start in range(len(edges)):
        if start in marked:
            continue
        stack=[(start,iter(edges[start]))]
        marked[start]=1
        while stack:
            u,it=stack[-1]
            v=next(it,None)
            if v is None:
                marked[u]=2
                stack.pop()
            elif marked.get(v)==1:
                path=[vtx for vtx,_ in stack]
                return path[path.index(v):]
            elif v not in marked:
                marked[v]=1
                stack.append((v,iter(edges[v])))
    return []


def survey(path):
    groups=defaultdict(dict)
    specimens=0
    single=[]
    for name,rows in source(path):
        specimens+=1
        board=pointed(rows)
        h=len(board[0])
        assert all(band_possible(a,b) for a,b in zip(board,board[1:]))
        for j in range(len(board)):
            for i in range(j+1):
                if band_possible(board[j],board[i]):
                    single.append((name,i,j))
        for r,rows2 in enumerate(variants(rows)):
            for x,column in enumerate(pointed(rows2)):
                groups[h].setdefault(column,(name,r,x))
    print("source tilings",specimens,"within-board repeatable bands",single[:10],
          "total",len(single),flush=True)
    for h,group in sorted(groups.items()):
        cols=list(group)
        edges=[[] for _ in cols]
        for i,a in enumerate(cols):
            for j,b in enumerate(cols):
                if band_possible(a,b):
                    edges[i].append(j)
        cycle=directed_cycle(edges)
        print(f"height={h} columns={len(cols)} allowed_joins={sum(map(len,edges))} "
              f"cycle_length={len(cycle)}",flush=True)
        if cycle:
            print("cycle", [group[cols[i]] for i in cycle],flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_file")
    survey(parser.parse_args().source_file)
