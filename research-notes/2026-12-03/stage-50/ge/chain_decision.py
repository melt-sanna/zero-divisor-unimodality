"""Decide the Ge inequality for all integer chain stretches of a fixed template.

Python 3, standard library. Input JSON is a list of visit words: two paths
followed by any circles. Each integer site 0..n-1 occurs exactly twice.
The adjacent ends at each occurrence give its preferred local transition.
Connected templates with at least one site and no empty word are supported.
The general decision tree can be extremely large.
"""
import argparse
from fractions import Fraction
from itertools import product
import json
from math import prod


def group_labels(q, edges):
    label = list(range(q))
    for a, b in edges:
        old, new = label[b], label[a]
        if old != new:
            label = [new if v == old else v for v in label]
    return label


class Template:
    def __init__(self, words):
        if len(words) < 2 or not all(words):
            raise ValueError("provide two nonempty paths and zero or more nonempty circles")
        entries = [v for w in words for v in w]
        if not all(type(v) is int for v in entries):
            raise ValueError("site labels must be integers")
        n = len(entries)//2
        if sorted(entries) != sorted(list(range(n))*2):
            raise ValueError("each site from 0 to n-1 must occur twice")
        self.words = words
        self.visits = [[] for _ in range(n)]
        self.wires = {}
        self.n = n
        for label, word in enumerate(words):
            endpoints = []
            for v in word:
                start = 4*v+2*len(self.visits[v])
                self.visits[v].append(label)
                endpoints.extend((start, start+1))
            if label < 2:
                endpoints = [4*n+2*label] + endpoints + [4*n+2*label+1]
            else:
                endpoints = endpoints[1:] + endpoints[:1]
            for a, b in zip(endpoints[::2], endpoints[1::2]):
                self.wires[a], self.wires[b] = b, a
        if len(set(group_labels(len(words), self.visits))) != 1:
            raise ValueError("this program accepts connected templates")

    def partition(self, masks):
        n = self.n
        seen = set()
        ends = {}
        for root in range(4):
            if root in ends:
                continue
            a = self.wires[4*n+root]
            while a < 4*n:
                b = a ^ masks[a//4]
                seen.update((a, b))
                a = self.wires[b]
            end = a-4*n
            ends[root], ends[end] = end, root
        loops = 0
        for start in range(4*n):
            if start in seen:
                continue
            loops += 1
            a = start
            while a not in seen:
                b = a ^ masks[a//4]
                seen.update((a, b))
                a = self.wires[b]
        return ends[0]-1, loops

    def residual(self, values):
        strong = [v for v,k in enumerate(values) if k is not None]
        blocks = group_labels(len(self.words), (self.visits[v] for v in strong))
        roots = len(set(blocks[:2]))
        islands = len(set(blocks))-roots
        y = [0,0,0]
        for choices in product((1,2,3), repeat=len(strong)):
            masks = [1]*self.n
            weight = 1
            for v, mask in zip(strong, choices):
                masks[v] = mask
                if mask == 1:
                    weight *= values[v]
            channel, loops = self.partition(masks)
            if loops == islands:
                y[channel] += weight
        w = prod(values[v]+2 for v in strong)
        assert sum(y) > 0 and (roots == 2 or min(y) > 0)
        return roots, islands, y, w


def inside(counts):
    """Exact on finite nonnegative rational triples with positive sum."""
    a,b,c = sorted(map(Fraction,counts),reverse=True)
    if a == 0:
        raise ValueError("undefined signature")
    if a == c:
        return True
    if c == 0:
        return b == 0
    target = b/(a+c)
    r = c/a
    # If r>=3/4, atanh(r)>r>=1/(1+r)>=b/(a+c) for b<=a.
    if r >= Fraction(3,4):
        return True
    summand = r
    lower = Fraction(0)
    j = 1
    while True:
        lower += summand/j
        if lower >= target:
            return True
        summand *= r*r
        j += 2
        if lower + summand/(j*(1-r*r)) < target:
            return False


def cube_inside(counts, width):
    # Independent nonnegative error up to 'width' on each unsorted coordinate.
    a,b,c = sorted(counts, reverse=True)
    # (a+c)*atanh(c/a) decreases with a at fixed c and increases with c.
    return inside([a+width,b+width,c])


def integer_certificate(graph, values):
    """Try coefficientwise inequalities in the nonnegative variables k_i-1."""
    free = [i for i,k in enumerate(values) if k is None]
    size = len(free)
    rows = []
    for mask in range(1<<size):
        sample = list(values)
        for j,i in enumerate(free):
            sample[i] = 1+((mask>>j)&1)
        rows.append(graph.residual(sample)[2])
    for j in range(size):
        for mask in range(1<<size):
            if mask & (1<<j):
                prev = rows[mask^(1<<j)]
                rows[mask] = [a-b for a,b in zip(rows[mask],prev)]
    # Base-three exponents let us add two square-free exponent vectors.
    exponents = [sum(3**i for i in range(size) if mask&(1<<i))
                 for mask in range(1<<size)]
    polys = list(zip(*rows))
    any_minimum = []
    for cidx in range(3):
        c = polys[cidx]
        a,b = [polys[i] for i in range(3) if i != cidx]
        always_minimum = all(min(x,y)>=z for x,y,z in zip(a,b,c))
        certified = False
        for left,right in ((a,b),(b,a)):
            diff = [0]*3**size
            for i,p in enumerate(exponents):
                for j,q in enumerate(exponents):
                    diff[p+q] += c[i]*c[j]-left[i]*(right[j]-c[j])
            if min(diff)>=0:
                certified = True
                break
        if always_minimum and certified:
            return True
        any_minimum.append(certified)
    return all(any_minimum)


def cylinder(graph, values):
    roots, h, y, w = graph.residual(values)
    n = values.count(None)
    if n == 0:
        return ("all" if inside(y) else "outside"), 1, y
    if roots == 2:
        k = sum(y)
        bound = Fraction(4*n*6**n*w,k)
        return "all", (bound.numerator+bound.denominator-1)//bound.denominator, y
    if not inside(y):
        return "outside", None, y
    base = [v*2**h for v in y]
    threshold = 1
    while not cube_inside(base, Fraction(3**n*w,threshold)):
        threshold *= 2
    return "all", threshold, y


def decide(graph, try_polynomials=True):
    visited = set()
    def visit(values):
        if values in visited:
            return None
        if try_polynomials and 0 < values.count(None) <= 4 and integer_certificate(graph, values):
            visited.add(values)
            return None
        status, cutoff, _ = cylinder(graph, values)
        free = [i for i,k in enumerate(values) if k is None]
        if status == "outside":
            k = 1
            while True:
                candidate = tuple(k if v is None else v for v in values)
                counts = graph.residual(candidate)[2]
                if not inside(counts):
                    return candidate, counts
                k *= 2
        for i in free:
            for k in range(1,cutoff):
                answer = visit(values[:i]+(k,)+values[i+1:])
                if answer is not None:
                    return answer
        visited.add(values)
        return None

    answer = visit((None,)*graph.n)
    return len(visited), answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--words", help="JSON list of path and circular visit words")
    parser.add_argument("--fixed", help="JSON list, null means an unfixed length")
    args = parser.parse_args()
    if args.words:
        graph = Template(json.loads(args.words))
        if args.fixed:
            fixed = tuple(json.loads(args.fixed))
            if len(fixed) != graph.n or any(k is not None and
                    (type(k) is not int or k < 1) for k in fixed):
                parser.error("fixed values must be positive integers or null")
            print("tail classification, threshold, residual counts", cylinder(graph,fixed))
        else:
            print("fully certified nodes, counterexample", decide(graph))
        return
    assert inside([5,4,3]) and not inside([10,8,1]) and inside([8,0,0])
    for words in ([[0],[0]], [[0,1],[0,1]], [[0,1,2,3],[2,0,3,1]]):
        graph = Template(words)
        checked, witness = decide(graph)
        assert witness is None
        print("all positive integer length tuples certified", words, "nodes",checked)
    checked, witness = decide(Template([[0],[0]]), try_polynomials=False)
    assert witness is None and checked == 24
    print("one-site full decision with polynomial shortcuts disabled: nodes",checked)
    graph = Template([[0,3,2],[1,3,4],[0,1,2,4]])
    for fixed in ((None,)*5,(None,None,None,1,None),(1,None,None,2,None),
                  (1,2,3,4,5)):
        print("fixed", fixed, "tail", cylinder(graph,fixed))
    serial = Template([list(range(5)),list(range(5))])
    raw = serial.residual([7]*5)[2]
    a,b,c = sorted(raw,reverse=True)
    assert [a,b,c] == [20480,20272,12496] and inside(raw)
    assert c*c-a*(b-c) == -3102464
    print("five sites with length seven: sorted counts", [a,b,c],
          "quadratic margin",c*c-a*(b-c),"original inequality holds")


if __name__ == "__main__":
    main()
