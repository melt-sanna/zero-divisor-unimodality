"""Canonical run multiset for every host whose parts are at most two."""
from itertools import product
from sys import argv
from words import poly


def attach(old, a):
    # old is coefficient-reversed. Append 2 and then a copies of 1.
    # Its new last block factor is (1+...+x^a)+x.
    n = len(old)-1
    new = [0]*(n+a+3)
    window = 0
    for k in range(len(new)):
        if k <= n:
            window += old[k]
        if 0 <= k-a-1 <= n:
            window -= old[k-a-1]
        new[k] = window + (old[k-1] if 1 <= k <= n+1 else 0) + int(k>=n+2)
    return new


def test():
    cases = 0
    for n in range(10):
        for w in product((1,2),repeat=n):
            blocks=[0]
            for e in w:
                if e==1:
                    blocks[-1]+=1
                else:
                    blocks.append(0)
            a,*rest = sorted(blocks)
            vals=[1]*(1+a)
            for b in rest:
                vals=attach(vals,b)
            assert vals[::-1]==poly(w)
            cases+=1
    return cases


def partition_count(weight):
    # Partitions of weight+2 with parts >=2.
    ways=[1]+[0]*(weight+2)
    for part in range(2,weight+3):
        for i in range(part,weight+3):
            ways[i]+=ways[i-part]
    return ways[weight+2]


def survey(bound):
    checked=[0]*(bound+1)
    def visit(parts, vals):
        w=len(vals)-1
        checked[w]+=1
        down=False
        for v,x in zip(vals,vals[1:]):
            if x < v:
                down=True
            if x > v and down:
                raise ValueError(('rank valley',parts,vals[::-1]))
        for a in range(parts[-1],bound-w-1):
            visit(parts+(a,),attach(vals,a))
    for a in range(bound+1):
        visit((a,),[1]*(a+1))
    assert checked==[partition_count(w) for w in range(bound+1)]
    print('weight <=',bound,'exact binary run multisets',sum(checked),
          'at the upper weight',checked[-1], 'all unimodal',flush=True)


if __name__=='__main__':
    print('independent binary word checks',test(),flush=True)
    survey(int(argv[1]) if len(argv)>1 else 40)
