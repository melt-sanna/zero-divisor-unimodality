"""Fixed three-wire layers with actual uniform vertices; exact rational recurrences."""
from brauer_three import matching,vertical,cap,mult,edges,follow
from itertools import permutations
import sympy as s


def state_space():
    perm=[vertical(p) for p in permutations(range(3))]
    caps=[cap(i,j) for i,j in [(0,1),(1,2),(2,0)]]
    return perm+sorted({mult(x,y) for x in perm for y in caps})


def setup():
    states=state_space()
    transfer=s.eye(len(states))
    for i,j in [(0,1),(1,2),(2,0)]:
        p=list(range(3))
        p[i],p[j]=p[j],p[i]
        step=s.eye(len(states))
        for k,x in enumerate(states):
            for w in [vertical(p),cap(i,j)]:
                y=mult(x,w)
                if y is not None:
                    step[states.index(y),k]+=1
        transfer=step*transfer
    close=s.zeros(3,len(states))
    for k,g in enumerate(states):
        paths=follow(edges(g)+[(2,5)],[0,1,3,4])
        if paths:
            close[paths[0][1]-1,k]=1
    return transfer,close


def main():
    q,close=setup()
    z=s.symbols('z')
    print('char',s.factor(q.charpoly(z).as_expr()))
    vec=s.eye(15)[:,0]
    print('first 8',end=' ')
    for _ in range(8):
        print(list(close*vec),end=';')
        vec=q*vec
    print()
    # Compute the reachable vector recurrence from its minimal Krylov space.
    v=s.eye(15)[:,0]
    basis=v
    while True:
        v=q*v
        extended=basis.row_join(v)
        if extended.rank()==basis.cols:
            break
        basis=extended
    coeff=s.linsolve((basis,v))
    print('reachable recurrence',coeff)
    xs=s.eye(15)[:,0]
    terms=[]
    for k in range(5):
        terms.append(close*xs)
        xs=q*xs
    cs=list(next(iter(coeff)))
    den=s.expand(1-sum(cs[j]*z**(5-j) for j in range(5)))
    def gf(v):
        p=sum(v[k]*z**k for k in range(5))
        return s.factor(sum((p*den).expand().coeff(z,k)*z**k for k in range(5))/den)
    print('cap minus straight',gf([a-b for a,b,c in terms]))
    print('straight minus swap',gf([b-c for a,b,c in terms]))


if __name__=='__main__':
    main()

