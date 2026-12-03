"""Certify every field order simultaneously using Newton coefficients at q=2."""
from subspace import Subspace


def certificate(maxrank):
    certificates = 0
    for r in range(2, maxrank+1):
        # Each term counts a flag of subspaces followed by a degree in ordinary KL.
        # Its degree bound is proved in subspace.md.
        degree = r*(r-1)
        columns = [[] for _ in range(r*(r//2))]
        for q in range(2, degree+4):
            lattice = Subspace(q)
            for w in range(r):
                y = lattice.inverse(r,w)
                for i in range(1,r//2+1):
                    columns[w*(r//2)+i-1].append(y[i]**2-y[i-1]*y[i+1])
            for fn in (lattice.pg, lattice.g, lattice.types):
                fn.cache_clear()
        for column in columns:
            assert column[0] > 0
            while len(column)>1:
                assert column[0] >= 0
                column = [b-a for a,b in zip(column,column[1:])]
            assert column == [0]
            certificates += 1
    print("rank <=",maxrank,"all integer q >= 2, exact Newton certificates:",certificates)


if __name__ == "__main__":
    certificate(12)
