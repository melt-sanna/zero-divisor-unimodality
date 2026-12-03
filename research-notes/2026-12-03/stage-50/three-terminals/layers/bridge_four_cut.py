"""Close four cut stubs on either side in every possible cross matching."""
from itertools import combinations, permutations
from math import comb, prod
from cyclic_open import boundary
from check_forest_closure import matchings


BASE=1<<24


def half_states(n):
    edges=set()
    vertices=list(range(n))
    stubs=list(range(2*n))
    for opened in combinations(stubs,4):
        rest=[s for s in stubs if s not in opened]
        for pairs in matchings(rest):
            edges.add(tuple(sorted((a//2,b//2) for a,b in pairs)))
    canonical=set()
    for row in edges:
        canonical.add(min(tuple(sorted(tuple(sorted(((k+s*a)%n,(k+s*b)%n))) for a,b in row))
                          for k in vertices for s in (-1,1)))
    states=set()
    for row in canonical:
        core=[(i,(i+1)%n) for i in vertices]+list(row)
        leaves=[4]*n
        for a,b in core:
            leaves[a]-=1
            leaves[b]-=1
        ends,settings=boundary(core,leaves)
        states_by_partner=[0,0,0]
        for (pairs,h),count in settings.items():
            partner=dict(pairs)[ends[0]]
            states_by_partner[ends.index(partner)-1]+=count*BASE**h
        states.add(tuple(sorted(states_by_partner)))
    return len(canonical),states


def run():
    for n in (4,6):
        cores,states=half_states(n)
        polynomials=set()
        for a in states:
            for b in states:
                baseline=sum(a)*sum(b)
                for perm in set(permutations(b)):
                    polynomials.add(baseline+(BASE-1)*sum(r*s for r,s in zip(a,perm)))
        for poly in polynomials:
            coeff=[]
            while poly:
                poly,k=divmod(poly,BASE)
                coeff.append(k)
            assert sum(coeff)==3**(2*n)
            peak=coeff.index(max(coeff))
            assert coeff[:peak+1]==sorted(coeff[:peak+1]) and coeff[peak:]==sorted(coeff[peak:],reverse=True)
        labelled=(comb(2*n-1,3)*prod(range(1,2*n-4,2)))**2*6
        print(f"n={n} labelled three-cross closures={labelled}, half cores={cores}, "
              f"half signatures={len(states)}, whole histograms={len(polynomials)}")


if __name__=="__main__":
    run()
