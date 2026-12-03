"""Exact bounds for a one-parameter obstruction to induction by six-port wirings."""
from fractions import Fraction as F
from itertools import combinations
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'proof'))
from terminal_shell import matchings
from matching_projection import join


def enclosure(x,n):
    lower=sum(x**(2*i+1)/(2*i+1) for i in range(n))
    return lower,lower+x**(2*n+1)/((2*n+1)*(1-x*x))


def main():
    q=[[115,85,56],[115,85,56],[70,130,56]]
    states=list(matchings(list(range(6))))
    for u,v in combinations(range(6),2):
        projected=list(matchings(sorted(set(range(6))-{u,v})))
        row=[0]*3
        slopes=[0]*3
        for m in states:
            output=join(m,u,v)
            if output is None:continue
            j=projected.index(output)
            across=[(x,y-3) for x,y in m if x<3<=y]
            if len(across)==3:slopes[j]+=1
            else:
                i,k=across[0]
                row[j]+=q[i][k]
        assert max(slopes)<=2
        a,b,c=sorted(row,reverse=True)
        # Each sorted coordinate remains between its value at t=0 and that
        # value +1/5, regardless of changes in the sorting permutation.
        z=F(c)/(a+F(1,5))
        low,_=enclosure(z,18)
        assert low>(b+F(1,5))/(a+c)
    # New ordinary vertex: the common three-through contribution is 6t.
    star=[2*sum(r[j] for r in q) for j in range(3)]
    a,b,c=sorted(star,reverse=True)
    _,high=enclosure((c+F(3,5))/a,12)
    assert high < b/(F(a+c)+F(6,5))
    determinant=q[0][0]*q[2][1]-q[0][1]*q[2][0]
    assert determinant==9000
    print('all 15 wire closures strictly inside S, throughout 0 <= t <= 1/10')
    print('terminal-vertex closure strictly outside S:',star,'plus 6t per coordinate')
    print('three-through mass 6t/(768+6t); nonzero normalized minor numerator',determinant)


if __name__=='__main__':main()
