"""Exhaust all fully branched compositions through two levels; then stationary substitution."""
from itertools import product
from branch import *

def run():
    split,cube=map(compile_template,(S,C))
    base=(0,BASE)
    s=merge(split,[BASE]*2)
    cube1=merge(cube,[BASE]*5)
    starters=[base]+[(1,q) for q in sorted(set(rotations(s)))]+[(4,cube1)]
    print('oriented seed choices',len(starters))
    for name,table,k,new in [('S',split,2,1),('C',cube,5,4)]:
        bounds={}
        for xs in product(starters,repeat=k):
            internal=new+sum(m for m,p in xs)
            p=merge(table,[p for m,p in xs])
            z=margin(p)
            bounds[internal+4]=min(z,bounds.get(internal+4,z))
        print('height two',name,'assignments',len(starters)**k,'minimum 8a-5n by n',bounds)
    for name,table,k,new in [('S',split,2,1),('C',cube,5,4)]:
        p=BASE
        order=4
        for d in range(1,12):
            p=merge(table,[p]*k)
            order=4+new+k*(order-4)
            z=margin(p)
            print('homogeneous',name,d,order,(5*order+z)//8,z)
if __name__=='__main__': run()
