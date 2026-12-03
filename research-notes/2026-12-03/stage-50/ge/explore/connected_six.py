"""Exact six-terminal shell signatures and model-independent port bounds."""
from pathlib import Path
import sys
from itertools import product,permutations,combinations
from fractions import Fraction
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'undirected'/'touch'/'thirteen'))
from check_thirteen import matrices
from brauer_finite import state_space
from brauer_three import matching
states=state_space()


def weights(g):
    ports=[[-1-i] for i in range(6)]
    for j,(a,b) in enumerate(g):
        ports[a].append(2*j)
        ports[b].append(2*j+1)
    counter=Counter()
    for tr in product(range(3),repeat=6):
        mate={}
        for row,opt in zip(ports,tr):
            for i,v in enumerate(row):
                mate[v]=row[i^(1+opt)]
        pairs=[]
        used=set()
        for start in range(-1,-7,-1):
            if start in used:continue
            p=start
            while True:
                used.add(p)
                q=mate[p]
                used.add(q)
                if q<0:break
                p=q^1
            pairs.append((-start-1,-q-1))
        if len(used)==24:
            counter[matching(pairs)]+=1
    return tuple(counter[m] for m in states)


def capmax(w):
    return max(Fraction(sum(x for m,x in zip(states,w) if m[i]==j),sum(w))
               for i,j in combinations(range(6),2))


def main():
    laws=[]
    for g in matrices((3,)*6):
        w=weights(g)
        laws.append((g,w))
        print('edges',g,'total',sum(w),'max cap',capmax(w))
    print('types',len(laws),'cap bound',max(capmax(w) for g,w in laws))

if __name__=='__main__':
    main()
