"""Exact multivariate Newton certificate (degrees bounded separately)."""
from nested import add_coloop, extend, tests
from math import prod
import sys


def certify(rank):
    dimensions = [2*j-1 for j in range(2, rank+1)]
    values = []
    def fill(rows):
        j = len(rows)
        raised = add_coloop(rows)
        for n in range(2*j-1):
            extended = extend(raised,n)
            if j == rank:
                values.append(list(tests(extended[-1])))
            else:
                fill(extended)
    fill([[1]])
    assert all(a > 0 for a in values[0])
    stride = 1
    for dim in reversed(dimensions):
        block = stride * dim
        for base in range(0,len(values),block):
            for offset in range(stride):
                for order in range(1,dim):
                    for pos in range(dim-1,order-1,-1):
                        idx = base + offset + pos*stride
                        values[idx] = [b-a for a,b in zip(values[idx-stride],values[idx])]
        stride = block
    assert len(values) == prod(dimensions)
    for index,row in enumerate(values):
        assert min(row) >= 0, (rank,index,row)
    print('rank',rank,'grid',len(values),'nonzero Newton coefficients',
          [sum(bool(row[i]) for row in values) for i in range(len(values[0]))],flush=True)


if __name__ == '__main__':
    for r in range(1,int(sys.argv[1])+1):
        certify(r)
