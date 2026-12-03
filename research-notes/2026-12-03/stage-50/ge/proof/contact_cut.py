"""Exact labelled contact-cut catalogues for two independently fixed interiors."""
from itertools import permutations, product
from math import factorial
import argparse
import numpy as np


def transitions(k, sides):
    """Each permutation closes the oriented boundary path via a dummy site k."""
    wire = {}
    for side, successor in enumerate(sides):
        for i, j in enumerate(successor):
            u = 4*k + 2*side if i == k else 4*i + 2*side+1
            v = 4*k + 2*side+1 if j == k else 4*j + 2*side
            wire[u], wire[v] = v, u
    table = [[0]*(1 << k) for _ in range(3)]
    for setting in product((1, 2, 3), repeat=k):
        visited = set()
        def follow(root):
            p = wire[4*k + root]
            while p < 4*k:
                mate = p ^ setting[p//4]
                visited.update((p, mate))
                p = wire[mate]
            return p-4*k
        endpoint = follow(0)
        follow(2 if endpoint == 1 else 1)
        if len(visited) == 4*k:
            mask = sum(1 << i for i, value in enumerate(setting) if value != 1)
            table[endpoint-1][mask] += 1
    return tuple(map(tuple, table))


def catalogue(k):
    site_perms = list(permutations(range(k)))
    sides = list(permutations(range(k+1)))
    mask_perms = [[sum(1 << p[i] for i in range(k) if mask & (1 << i))
                   for mask in range(1 << k)] for p in site_perms]
    def rename(side, p):
        p = (*p, k)
        result = [None]*(k+1)
        for i in range(k+1):
            result[p[i]] = p[side[i]]
        return tuple(result)
    visited = set()
    unique = {}
    for s in sides:
        for t in sides:
            if (s,t) in visited:
                continue
            base = transitions(k,(s,t))
            for p, m in zip(site_perms,mask_perms):
                key = (rename(s,p),rename(t,p))
                visited.add(key)
                # m maps old labels to new ones. Place the old entries accordingly.
                new = [[0]*(1 << k) for _ in range(3)]
                for row, out in zip(base,new):
                    for i,j in enumerate(m):
                        out[j] = row[i]
                unique.setdefault(tuple(map(tuple,new)),key)
    assert len(visited) == factorial(k+1)**2
    return unique


def check(k):
    unique = catalogue(k)
    tables = list(unique)
    rows = np.array(tables,dtype=np.int64).transpose(1,0,2)
    # Sum over the two orders of a conditioned pair of interiors.
    assert 6**k < 2**60
    examined = 0
    for start in range(0,len(tables),128):
        stop = min(start+128,len(tables))
        def bracket(i,j):
            return (rows[i,start:stop] @ rows[j,:,::-1].T
                    + rows[j,start:stop] @ rows[i,:,::-1].T)
        products = [bracket(0,1),bracket(0,2),bracket(1,2)]
        total = sum(products)
        for index, value in enumerate(products):
            failures = np.argwhere(2*value > total)
            if len(failures):
                r,c = map(int,failures[0])
                witnesses = [unique[tables[start+r]],unique[tables[c]]]
                assert all(transitions(k,s) == tables[i]
                           for s,i in zip(witnesses,(start+r,c)))
                exact = []
                for i,j in ((0,1),(0,2),(1,2)):
                    u,v = (transitions(k,s) for s in witnesses)
                    exact.append(sum(u[i][m]*v[j][~m]+u[j][m]*v[i][~m]
                                     for m in range(1 << k)))
                assert exact == [int(w[r,c]) for w in products]
                print('width',k,'distinct tables',len(tables),'conditioned obstruction',
                      witnesses,'AB AC BC',exact,flush=True)
                return False
        examined += (stop-start)*len(tables)
    print('width',k,'permutation pairs',factorial(k+1)**2,'distinct tables',len(tables),
          'ordered table comparisons',examined,'all three triangles pass',flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('widths',type=int,nargs='*',default=[0,1,2,3,4])
    for width in parser.parse_args().widths:
        check(width)
