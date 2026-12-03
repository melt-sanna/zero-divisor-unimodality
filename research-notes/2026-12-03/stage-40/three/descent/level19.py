"""9x9, interface length 19. Normalize a spanning district to the top side."""
from collections import Counter
from itertools import combinations,product
from level18 import exact, ferrers, edges, g, length, perimeter, small_at_corner

def at_corner24():
    result=set()
    for w in range(1,10):
        for h in range(1,10):
            if w*h<27 or w+h>12: continue
            cols=[[1<<(9*r+c) for r in range(9-h,9)] for c in range(w)]
            if w+h<12:
                bits=sum(cols,[])
                for omitted in combinations(bits,w*h-27):
                    s=sum(bits)-sum(omitted)
                    if s&(1<<72) and g.connected(s) and perimeter(s)==24:
                        result.add(s)
                continue
            # Equality demands one interval in each column. Complete filled
            # rows must also be intervals, checked via the final perimeter.
            choices=[[(sum(col[i:j]),j-i) for i in range(h) for j in range(i+1,h+1)] for col in cols]
            def visit(c,s,count):
                if c==w:
                    if count==27 and s&(1<<72) and g.connected(s) and perimeter(s)==24:
                        result.add(s)
                    return
                for col,size in choices[c]:
                    if count+size+w-c-1<=27<=count+size+(w-c-1)*h:
                        if c==0 or s & (col>>1): visit(c+1,s|col,count+size)
            visit(0,0,0)
    return result

def reflect(s):
    return sum(1<<(9*r+8-c) for r in range(9) for c in range(9) if s&(1<<(9*r+c)))

def all19():
    left22=small_at_corner(False);right22=small_at_corner(True)
    left24=at_corner24();right24={reflect(s) for s in left24}
    print("anchored perimeter-24 masks",len(left24))
    for b in left22:
        for coll,top in [(right22,30),(right24,28)]:
            for c in coll:
                if b&c:continue
                a=g.all^(b|c)
                if a&257==257 and perimeter(a)==top and g.connected(a):
                    yield a,b,c
    for hs in product(range(1,5),repeat=9):
        if sum(hs)!=27 or max(hs)!=4:continue
        if any(hs[i]<min(max(hs[:i]),max(hs[i+1:])) for i in range(1,8)):continue
        a=sum(1<<(9*r+c) for c,h in enumerate(hs) for r in range(h))
        for left,need in [(left22,26),(left24,24)]:
            for b in left:
                if a&b:continue
                c=g.all^(a|b)
                if c>>80 and perimeter(c)==need and g.connected(c):
                    yield a,b,c

def main():
    stats=Counter()
    for state in all19():
        assert length(state)==19
        ideals=sum(map(ferrers,state))
        outcome="Ferrers"
        if not ideals:
            outcome="trapped"
            for a,b in combinations(state,2):
                old=edges(a|b)-edges(a)-edges(b)
                if old>1 and exact(a|b,old-1):
                    outcome="descent";break
            if outcome=="trapped": print("WITNESS", state,flush=True)
        stats[(perimeter(state[0]),ideals,outcome)] += 1
    print(sorted(stats.items()))
if __name__=="__main__": main()
