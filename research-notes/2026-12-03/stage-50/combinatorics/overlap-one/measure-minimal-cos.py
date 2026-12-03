from math import factorial
from mpmath import mp
import sys
g=int(sys.argv[1]) if len(sys.argv)>1 else 3
N=int(sys.argv[2]) if len(sys.argv)>2 else 140
d=g+2; K=g+3
mp.dps=2*N
facts=[factorial(i) for i in range(d*N+K+1)]
u={g+1:1}; A=[]
for r in range(N+1):
    A.append(sum(t*(facts[d*r+K]//facts[j+2]) for j,t in u.items()))
    v={}
    for j,t in u.items():
        k=j+g+1
        v[k]=v.get(k,0)+(j+1)*t
        v[k+1]=v.get(k+1,0)-(j+1)*(j+2)*t
    u=v
h=mp.mpf('0.9')*4*mp.sqrt(mp.mpf(g)**g/mp.mpf(d)**d)
scale=4*h/mp.pi
signed=[(-scale**2)**j*A[j] for j in range(N+1)]
old=[]; p=[1]; co=[]
for i in range(2*N+1):
    if i%2==0: co.append(mp.fdot(p,signed[:len(p)])/facts[i])
    shift=[0]+p if i%2==1 else p
    nxt=list(shift)
    for j,t in enumerate(old):
        nxt[j]+=i*(i-1)*t
    old,p=p,nxt
# Bound on strip from 4^-r (dr+K)!/(gr+K)!, giving geometric tail eventually.
def boundterm(r):
    return h**(2*r)*mp.factorial(d*r+K)/(4**r*mp.factorial(g*r+K)*mp.factorial(2*r))
# explicit inequality binom(dr+K,2r) <= (d/g)^K (d^d/(4g^g))^r
B=(mp.mpf(d)/g)**K/(1-mp.mpf('.9')**2)
print('A',A[:6], 'h',float(h),'B',float(B))
for j in range(11):
    t=mp.mpf(j)/10
    q=mp.tanh(t/scale)**2
    val=mp.polyval(co[::-1],q)
    err=B*q**(N+1)/(1-q)
    print(float(t),float(val),float(err))
samples=[mp.polyval(co[::-1],mp.tanh(mp.mpf(i)/10/scale)**2) for i in range(9)]
T=mp.matrix([[samples[abs(i-j)] for j in range(9)] for i in range(9)])
eig=mp.eigsy(T,eigvals_only=True)
q=mp.tanh(mp.mpf('0.8')/scale)**2
print('Toeplitz min, entry error, spectral error',float(eig[0]),float(B*q**(N+1)/(1-q)),float(9*B*q**(N+1)/(1-q)))
