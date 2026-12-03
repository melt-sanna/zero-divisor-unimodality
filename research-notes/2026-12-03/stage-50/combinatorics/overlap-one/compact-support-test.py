"""Numerical necessary support test with exact input counts, symmetry b<=a."""
from math import factorial
from mpmath import mp
from hankel import counts

def screen(a,b,g,q):
    d=g+a+b
    R=mp.mpf(d)**d/(mp.mpf(g)**g*a**a*b**b)*mp.beta(1+mp.mpf(a)/g,1+mp.mpf(b)/g)**g
    h=[mp.mpf(m)*(factorial(a)*factorial(b))**(r+1)/
       (factorial(a*(r+1))*factorial(b*(r+1)))/R**r
       for r,m in enumerate(counts(a,b,g,2*q-1))]
    scale=[mp.sqrt(h[2*i]) for i in range(q)]
    def mat(s):
        return mp.matrix([[h[i+j+s]/(scale[i]*scale[j]) for j in range(q)] for i in range(q)])
    A,B=mat(0),mat(1)
    C=mp.cholesky(A,tol=0)**-1
    E=C*B*C.T
    eig=mp.eigsy(E,eigvals_only=True)
    return eig[0],eig[q-1]

if __name__=='__main__':
    mp.dps=120
    cases=[(a,b,g) for a,b in [(1,1),(2,1),(4,1),(8,1),(20,1),(50,1),(6,3),(8,8),(20,4)] for g in (3,5,17,100)]
    for args in cases:
        v,w=screen(*args,20)
        print(args,mp.nstr(v,8),mp.nstr(w,12),flush=True)

def certify(a,b,g,q):
    """Enclose all positive pivots of the two Hausdorff localizing matrices."""
    from mpmath import iv
    iv.dps=180
    d=g+a+b
    x=1+iv.mpf(a)/g
    y=1+iv.mpf(b)/g
    R=iv.mpf(d)**d/(iv.mpf(g)**g*a**a*b**b)*(iv.gamma(x)*iv.gamma(y)/iv.gamma(x+y))**g
    h=[iv.mpf(m)*(factorial(a)*factorial(b))**(r+1)/
       (factorial(a*(r+1))*factorial(b*(r+1)))/R**r
       for r,m in enumerate(counts(a,b,g,2*q-1))]
    for entries in (h[1:], [x-y for x,y in zip(h,h[1:])]):
        A=[[entries[i+j] for j in range(q)] for i in range(q)]
        for k in range(q):
            assert A[k][k]>0,(a,b,g,k,A[k][k])
            for i in range(k+1,q):
                t=A[i][k]/A[k][k]
                for j in range(i,q):
                    A[j][i]=A[i][j]=A[i][j]-t*A[k][j]

if __name__=='__main__':
    for args in cases:
        certify(*args,20)
    print('interval-certified positive pencils:',len(cases))
