"""Check simultaneous, independently variable coalescence types via a convex hull."""
from fractions import Fraction
from itertools import product
from math import comb
from blocks import block_delta, truncation, subspaces


def capacity(q,s,m,d,j,relax):
    if d>s or j>m:
        return 0
    if relax:
        limits = []
        if j:
            limits.append(subspaces(s,d,q)*comb(m,j-1)//j)
        if d:
            limits.append(subspaces(s,d-1,q)*comb(m,j)//subspaces(d,1,q))
        return min(limits)
    b = s-d
    if min(b,d)==0:
        colors, members = 1, 1
    else:
        colors = q**max(b,d)
        members = q**(d*b-max(b,d))
    if not j:
        return members
    classes = min(colors,m)
    return members*((classes*comb(m,j)+m-1)//m)


def upper_boundary(points):
    """Increasing first coordinate, with the upper ordinate for vertical edges."""
    ys = {}
    for x,y,n in points:
        if x not in ys or y>ys[x][0]:
            ys[x] = y,n
    hull = []
    for t in sorted(ys):
        p = (t,*ys[t])
        while len(hull)>1:
            a,b = hull[-2:]
            if (b[0]-a[0])*(p[1]-b[1]) < (b[1]-a[1])*(p[0]-b[0]):
                break
            hull.pop()
        hull.append(p)
    return hull


def search_case(q,s,m,r,parity,relax):
    base = truncation(q,s,m,r)
    ds = [(d,block_delta(q,d,r-d),capacity(q,s,m,d,r-d,relax))
          for d in range(parity,r+1,2) if d<=s and r-d<=m]
    vertices = []
    for choice in product((0,1),repeat=len(ds)):
        v = list(base)
        for z,(_,delta,cap) in zip(choice,ds):
            if z:
                v = [a+cap*b for a,b in zip(v,delta)]
        if min(v)<=0:
            return ('positivity',choice)
        vertices.append((v,choice))
    for i in range(1,r//2+1):
        points = [(Fraction(v[i],v[i-1]),Fraction(v[i+1],v[i-1]),n)
                  for v,n in vertices]
        hull = upper_boundary(points)
        for x,y,n in hull:
            if x*x<=y:
                return (i,'vertex',n)
        for (x,y,n),(z,w,k) in zip(hull,hull[1:]):
            slope = (w-y)/(z-x)
            u = slope/2
            if x < u < z and u*u <= y+(u-x)*slope:
                return (i,'edge',n,k,u)
    return None


if __name__ == '__main__':
    for relax in (False,True):
        cells = 0
        failures = []
        for q in (2,5,17,97):
            for r in range(4,10):
                for s in {r-1,r,2*r-2}:
                    for m in {r,q**(s//2),q**((s+1)//2),q**(s-r+2)}:
                        for p in (0,1):
                            hit = search_case(q,s,m,r,p,relax)
                            if hit:
                                failures.append((q,s,m,r,p,hit))
                            cells += 1
        print('Packing outer bounds' if relax else 'Constructed families',
              'boxes:',cells,'not strictly log-concave:',len(failures))
        for f in failures[:3]:
            print('Example:',f)
