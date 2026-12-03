from math import comb,prod,factorial
def counts(a,b,g,N):
    d=a+b+g
    K=d+1
    facts=[1]
    for j in range(1,d*N+K+1):
        facts.append(facts[-1]*j)
    u=[1]; off=a+g; result=[]
    # Geometrically rescaled counts (a!b!)^r A_r; the second and higher log differences are identical.
    for r in range(N+1):
        result.append(sum(t*(facts[d*r+K]//facts[off+j+b+1]) for j,t in enumerate(u)))
        v=[0]*(len(u)+b)
        for j,t in enumerate(u):
            i=off+j
            t*=facts[i+a]//facts[i]
            for h in range(b+1):
                v[j+h]+=t
                t=-t*(i+a+h+1)*(b-h)//(h+1)
        u=v; off+=a+g
    # The divided-power recurrence starts with coefficient one, so includes one baseline factorial a!b! less than the unnormalized transfer.
    return result
def certify(a,b,R,K):
    N=R+K
    p=a+b
    vals=[counts(a,b,g,N) for g in range(3,4+p*N)]
    newtons=[]
    for n in range(N+1):
        row=[v[n] for v in vals[:1+p*n]]
        coef=[]
        while row:
            coef.append(row[0])
            row=[y-x for x,y in zip(row,row[1:])]
        newtons.append(coef)
    for k in range(2,K+1):
        for r in range(R+1):
            weights=[comb(k,j) for j in range(k+1)]
            def products(v):
                return [prod(v[r+j]**weights[j] for j in range(i,k+1,2)) for i in range(2)]
            w=max(products(vals[1])).bit_length()+1
            base=1<<w
            # Integer-valued Newton interpolation at base gives the encoded integer coefficients.
            m=[sum(c*comb(base,j) for j,c in enumerate(co)) for co in newtons]
            pos,neg=products(m)
            mask=base-1
            while pos or neg:
                assert (pos&mask)>(neg&mask),(a,b,k,r)
                pos>>=w; neg>>=w
        print('certified',a,b,k,R,flush=True)
if __name__=='__main__':
    import sys
    certify(*map(int,sys.argv[1:]))
