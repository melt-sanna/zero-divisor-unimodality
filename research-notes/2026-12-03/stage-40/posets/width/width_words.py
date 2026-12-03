"""Width two graded blocks: words of empty, left, and right cross-edges."""
from exact import unpack,test
from itertools import product
from functools import cache
from random import Random
from time import perf_counter
import argparse
def W(word):
    m=len(word)+1;bits=2*m+1
    a=[[0]*(m+1) for _ in range(m+1)];b=[[0]*(m+1) for _ in range(m+1)]
    a[1][0]=b[0][1]=1
    for i in range(m+1):
        for j in range(m+1):
            if i+j<=1:continue
            if i and (i==1 or word[i-2]!='L' or j>=i-1):
                a[i][j]=a[i-1][j]+(b[i-1][j]<<(bits if j>=i else 0))
            if j and (j==1 or word[j-2]!='R' or i>=j-1):
                b[i][j]=b[i][j-1]+(a[i][j-1]<<(bits if i>j else 0))
    return unpack(a[m][m]+b[m][m],bits)
def run(maxs,samples):
    rr=cache(test);start=perf_counter()
    for n in range(1,maxs+1):
        count=0
        for tup in product('0LR',repeat=n-1):
            s=''.join(tup)
            swap=s.translate(str.maketrans('LR','RL'))
            if s!=min(s,swap,s[::-1],swap[::-1]):continue
            count+=1;w=W(s)
            if not rr(w):raise ValueError((s,w))
        print('ranks',n,'representatives',count,'distinct cumulative W',rr.cache_info().currsize,'seconds',round(perf_counter()-start,2),flush=True)
    rng=Random(90615)
    for n in [16,24,32,48,64]:
        for _ in range(samples):
            weights=rng.choice(['0000LR','0LLLR','0LR','0000000LR'])
            s=''.join(rng.choices(weights,k=n-1))
            w=W(s)
            if not rr(w):raise ValueError((s,w))
        print('sample ranks',n,'samples',samples,'all real','seconds',round(perf_counter()-start,2),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max',type=int,default=11);ap.add_argument('--samples',type=int,default=32)
    a=ap.parse_args();run(a.max,a.samples)
