"""Direct ordinary-power integration and exact negative Hankel determinants."""
from fractions import Fraction as F
from math import factorial, comb, prod


def conditioned(a,b,g,z,rmax):
    d=a+b+g
    e=g+b
    K=d+1
    poly={e:F(1,factorial(e))}
    values=[]
    for r in range(rmax+1):
        values.append(sum(poly.values())*F(factorial(d*r+K)*factorial(e),factorial(K)))
        new={}
        for j,v in poly.items():
            for k in range(a+1):
                n=j+b+k
                term=v*comb(a,k)*(-z)**k/prod(range(n+1,n+g+1))
                new[n+g]=new.get(n+g,F(0))+term
        poly=new
    return values


def det(v,k):
    rows=[v[i:i+k] for i in range(k)]
    product=1
    for j in range(k):
        pivot=rows[j][j]
        product*=pivot
        for i in range(j+1,k):
            ratio=rows[i][j]/pivot
            for t in range(j+1,k):
                rows[i][t]-=ratio*rows[j][t]
    return product


if __name__=='__main__':
    for g,z,k in [(39,F(1),3),(60,F(99,100),3),(15,F(1,2),6),(3,F(1,256),13)]:
        moments=conditioned(1,0,g,z,2*k-2)
        assert moments[0]==1
        result=det(moments,k)
        assert result<0
        print(g,z,k,result if k<10 else "negative (exact rational)")
