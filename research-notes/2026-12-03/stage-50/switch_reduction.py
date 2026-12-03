"""Exact checks of a two-in/two-out approximation of directed circuit counts."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial

from directed import circuit_counts, triangle_arcs


def block(width):
    # Reverse of a bubble sorting network that moves the largest to the end.
    return [pos for end in range(1,width) for pos in range(end-1,-1,-1)]


def distribution(width, repetitions):
    identity = tuple(range(width))
    counts = Counter({identity:1})
    for pos in block(width)*repetitions:
        updated = counts.copy()
        for order,mass in counts.items():
            swapped = order[:pos]+(order[pos+1],order[pos])+order[pos+2:]
            updated[swapped] += mass
        counts = updated
    return counts


def compile_arcs(arcs, repetitions):
    # Only used on the sample, in which every degree is at least two.
    switch_arcs, inputs, outputs = [], {}, {}
    switch_id = 0
    for vertex in sorted({v for v,_ in arcs}):
        arriving = [i for i,(_,v) in enumerate(arcs) if v == vertex]
        leaving = [i for i,(v,_) in enumerate(arcs) if v == vertex]
        last = [None]*len(arriving)
        for pos in block(len(arriving))*repetitions:
            for wire in (pos,pos+1):
                if last[wire] is None:
                    inputs[arriving[wire]] = switch_id
                else:
                    switch_arcs.append((last[wire],switch_id))
                last[wire] = switch_id
            switch_id += 1
        outputs.update(zip(leaving,last))
    switch_arcs.extend((outputs[i],inputs[i]) for i in range(len(arcs)))
    return switch_arcs


def tv(left,right):
    nl,nr=sum(left),sum(right)
    m=max(len(left),len(right))
    return sum(abs(Fraction(x,nl)-Fraction(y,nr)) for x,y in
               zip(left+[0]*(m-len(left)),right+[0]*(m-len(right)))) / 2


if __name__ == "__main__":
    for width in range(2,7):
        perm = list(permutations(range(width)))
        counts = distribution(width,1)
        assert all(counts[p] >= 1 for p in perm)
        eps = Fraction(factorial(width), 1<<len(block(width)))
        twice = distribution(width,2)
        distance = tv([twice[p] for p in perm],[1]*len(perm))
        assert distance <= (1-eps)**2
        print("wires",width,"permutations",len(perm),"TV after two blocks",distance)
    original = triangle_arcs([1,1,0],1)
    target = circuit_counts(original)
    for rep in (1,2):
        expanded = compile_arcs(original,rep)
        counts = circuit_counts(expanded)
        assert all(sum(i==v for i,_ in expanded)==sum(j==v for _,j in expanded)==2
                   for v in {i for i,_ in expanded})
        assert tv(counts,target) <= Fraction(1,4)**rep
        print("local blocks",rep,"original counts",target,"switch counts",counts,
              "TV",tv(counts,target))
