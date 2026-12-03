"""All nonnegative run parameters, all three-strand ordinary words; exact coefficients."""
from collections import Counter
from itertools import product
import numpy as np
from nonlinear_three import M,E,gates,times,close,words,direct


def monomials(word):
    initial=np.eye(15,dtype=np.int64)[0]
    for exponents in product(range(2),repeat=len(word)):
        row=initial
        for site,cap_only in zip(word,exponents):
            transfer=times[:,M.index(E[site]),:] if cap_only else gates[site]
            row=row@transfer
        yield exponents,row


def test_coefficients(outputs,variables):
    """outputs[monomial, center matching, boundary type] gives linear signatures."""
    exps=list(product(range(2),repeat=variables))
    target=list(product(range(3),repeat=variables))
    slot=np.array([target.index(tuple(i+j for i,j in zip(e,f)))
                   for e in exps for f in exps])
    dim=outputs.shape[1]
    for pivot in range(3):
        a,x,y=np.roll(outputs.transpose(2,0,1),pivot,axis=0)
        first_dominance=bool(np.all(a>=x))
        second_dominance=bool(np.all(a>=y))
        if not (first_dominance or second_dominance):
            continue
        minima=[]
        for lo,hi in ((x,y),(y,x)):
            diff=hi-lo
            # Coefficient of d_i d_j before merging powers of the run variables.
            xy=2*np.einsum('mi,nj->mnij',lo,lo)
            xy-=np.einsum('mi,nj->mnij',a,diff)
            xy-=np.einsum('mi,nj->mnij',diff,a)
            coeff=np.zeros((len(target),dim,dim),dtype=np.int64)
            np.add.at(coeff,slot,xy.reshape(len(exps)**2,dim,dim))
            minima.append((int(coeff.min()),int(coeff[0].min())))
        if all(overall>=0 for overall,_ in minima):
            return pivot,min(c for _,c in minima)
    raise AssertionError("no coefficient certificate")


def verify():
    sandwich_count=0
    short_count=0
    pivot_hist=Counter()
    min_constant=None
    quadratic_tests=0
    for left,_ in words(2):
        for right,_ in words(2):
            outputs=[]
            for l,v in monomials(left):
                for r,w in monomials(right):
                    lead=np.tensordot(v,times,axes=(0,0))
                    trail=np.tensordot(times,w,axes=(1,0))
                    counts=lead@trail@close
                    for j,m in enumerate(M):
                        assert direct(left,m,right,l+r)==counts[j].tolist()
                    outputs.append(counts)
            pivot,k=test_coefficients(np.stack(outputs),4)
            min_constant=k if min_constant is None else min(k,min_constant)
            pivot_hist[pivot]+=1
            sandwich_count+=1
            quadratic_tests+=2*3**4*15**2
    print('four-run end patterns:',sandwich_count,'pivot histogram:',dict(pivot_hist))
    print('verified quadratic coefficients:',quadratic_tests,
          'minimum constant-term coefficient:',min_constant)
    print('independent four-site routing settings traced:',sandwich_count*15*4**4)
    for n in range(4):
        for word,_ in words(n):
            outputs=np.array([v@close for _,v in monomials(word)])[:,None,:]
            test_coefficients(outputs,n)
            short_count+=1
        print('short run-count',n,'patterns',len(words(n)))
    print('short run-patterns verified at every length:',short_count)


if __name__=='__main__':
    verify()
