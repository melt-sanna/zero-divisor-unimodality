"""First variation on a serial boundary arc, by tracing all local matchings."""
from itertools import product
import sympy as sp


def make_wires(events):
    """Build a two-rail graph with a mixing site between consecutive encounters."""
    chord_count = len(events)//2
    n = chord_count + len(events)-1
    start = [4*n, 4*n+2]
    finish = [4*n+1, 4*n+3]
    frontier = start[:]
    occurrences = [0]*chord_count
    wires = {}

    def join(a, b):
        assert a not in wires and b not in wires
        wires[a], wires[b] = b, a

    for j, (v, rail) in enumerate(events):
        u = 4*v + 2*occurrences[v]
        join(frontier[rail], u)
        frontier[rail] = u+1
        occurrences[v] += 1
        if j+1 < len(events):
            for rail in (0, 1):
                u = 4*(chord_count+j)+2*rail
                join(frontier[rail], u)
                frontier[rail] = u+1
    for end, target in zip(frontier, finish):
        join(end, target)
    assert all(k == 2 for k in occurrences)
    return n, wires


def route(n, wires, masks):
    seen = set()
    destinations = {}
    for i in range(4):
        if i in destinations:
            continue
        q = wires[4*n+i]
        while q < 4*n:
            assert q not in seen
            mate = q ^ masks[q//4]
            seen.update((q, mate))
            q = wires[mate]
        j = q-4*n
        destinations[i], destinations[j] = j, i
    # 1=straight, 2=cap, 3=swap.
    return destinations[0]-1 if len(seen) == 4*n else None


def raw(events, weights):
    n, wires = make_wires(events)
    out = [0, 0, 0]
    for choices in product(range(3), repeat=n):
        j = route(n, wires, [x+1 for x in choices])
        if j is not None:
            out[j] += sp.prod(w[i] for w,i in zip(weights, choices))
    return [sp.expand(x) for x in out]


def single():
    # Divide the intermediate arc's weights by exp(t); q=exp(-2t).
    t, q, z = sp.symbols("t q z")
    block = [(1+q)/2,t,(1-q)/2]
    for rail in (0, 1):
        a,b,c = raw([(0,0),(0,rail)], [(1,z,z), block])
        p = a+c
        d = a-c
        # -1/2 log(d/p) - b/p vanishes on the unperturbed arc.
        grad = (p.diff(z)/p-d.diff(z)/d)/2 - (b/p).diff(z)
        expected = 2*t*t + 2*t + (-1 if rail == 0 else 1)*(1/q-q)/2
        assert sp.simplify(grad.subs(z,0)-expected) == 0
        print("single chord", ("one rail","opposite rails")[rail],
              "raw (I,E,X)", (a,b,c), "inward derivative",
              sp.factor(grad.subs(z,0)))


def double():
    # An interlaced pair at proportional strengths r, 3r, separated by equal
    # intervals. Work in the rational ring q=exp(-2t) to check the derivative.
    t, q, r = sp.symbols("t q r")
    block = [(1+q)/2,t,(1-q)/2]
    for rails in product(range(2), repeat=3):
        visits = list(zip((0,1,0,1), (0,)+rails))
        a,b,c = raw(visits, [(1,r,r), (1,3*r,3*r)] + [block]*3)
        p = a+c
        d = a-c
        assert sp.simplify(p.subs(r,0)-1) == 0
        assert sp.simplify(d.subs(r,0)-q**3) == 0
        assert sp.simplify(b.subs(r,0)-3*t) == 0
        grad = (p.diff(r)/p-d.diff(r)/d)/2 - (b/p).diff(r)
        signs = [1 if visits[j][1]!=visits[j+2][1] else -1 for j in (0,1)]
        expected = 4*(8*t**2+4*t)+(signs[0]+3*signs[1])*(q**-2-q**2)/2
        assert sp.simplify(grad.subs(r,0)-expected) == 0
    print("interlaced two-chord templates: 8/8 exact derivative identities")


if __name__ == "__main__":
    single()
    double()
