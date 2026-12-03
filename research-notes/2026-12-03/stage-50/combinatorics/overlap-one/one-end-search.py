"""Integer one-end moments, plus numerical screening of normalized Hankel matrices."""
from math import comb, factorial, prod
from mpmath import mp


def moments(a,b,g,p,q,n):
    # Remove denominators by multiplying moment r by q^(ar) K!/e!.
    e=g+b
    d=g+a+b
    K=d+1
    coefficients=[1]
    weights=[comb(a,k)*(-p)**k*q**(a-k) for k in range(a+1)]
    values=[]
    for r in range(n+1):
        j=e*(r+1)
        top=d*r+K
        factor=prod(range(j+len(coefficients),top+1))
        total=0
        for i in reversed(range(len(coefficients))):
            total+=coefficients[i]*factor
            factor*=j+i
        values.append(total)
        if r==n:
            break
        updated=[0]*(len(coefficients)+a)
        for i,c in enumerate(coefficients):
            factor=prod(range(j+i+1,j+i+b+1))
            for k,w in enumerate(weights):
                updated[i+k]+=w*c*factor
                factor*=j+i+b+k+1
        coefficients=updated
    return values


def suspect(v,q):
    # Signed Cholesky pivots, using diagonally scaled integer Hankel matrices.
    for s in (0,1):
        diag=[mp.sqrt(v[2*i+s]) for i in range(q)]
        L=[]
        for i in range(q):
            row=[]
            for j in range(i):
                row.append((mp.mpf(v[i+j+s])/(diag[i]*diag[j])
                            -mp.fdot(row,L[j][:j]))/L[j][j])
            pivot=1-mp.fdot(row,row)
            if pivot<=0:
                return s,i+1,mp.nstr(pivot,8)
            row.append(mp.sqrt(pivot))
            L.append(row)
    return None


if __name__=='__main__':
    import sys
    from itertools import product
    mp.dps=125
    order=int(sys.argv[1])
    count=0
    for a,b,g in [(a,b,g) for a,b in [(1,1),(1,2),(2,1),(1,5),(5,1),(2,4),(4,2),(1,10),(10,1),(2,2)] for g in (1,2,3,6,15,60)]:
        for p,q in ((1,1),(3,4),(1,2),(1,4)):
            if (a,b,g)==(1,1,3):continue
            vals=moments(a,b,g,p,q,2*order-1)
            hit=suspect(vals,order)
            if hit:
                print("candidate",a,b,g,p,q,hit,flush=True)
                sys.exit()
            count+=1
        print('checked',a,b,g,'cumulative',count,flush=True)
