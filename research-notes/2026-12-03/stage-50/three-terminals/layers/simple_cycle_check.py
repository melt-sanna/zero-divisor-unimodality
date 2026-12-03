"""Exhaust all boundary colorings of a two-leaves-per-vertex cycle up to dihedral symmetry."""
from itertools import product
from sympy import Poly, Symbol
from cyclic_open import colored_table,rows


def run():
    x=Symbol("x")
    checked=0
    for n in range(2,10):
        count=0
        for colors in product(range(3),repeat=n):
            if min(sum(colors),2*n-sum(colors))<4:
                continue
            complement=tuple(2-i for i in colors)
            if any(row[i:]+row[:i]<colors for row in (colors,colors[::-1],complement,complement[::-1])
                   for i in range(n)):
                continue
            core=[(i,(i+1)%n) for i in range(n)]
            leaves=["R"*r+"B"*(2-r) for r in colors]
            result=rows(colored_table(core,leaves))
            for key in (0,1,"ordinary","oriented"):
                p=Poly.from_list(result[key][::-1],x)
                assert sum(m for _,m in p.intervals())==p.degree(),(colors,key,p)
            count+=1
        checked+=count
        print(n,count)
    print("color-orbits with at least four leaves of each color",checked)


if __name__=="__main__":
    run()
