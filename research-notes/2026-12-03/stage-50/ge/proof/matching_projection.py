"""Project any two boundary perfect matchings to different four-port types."""
from itertools import combinations
from terminal_shell import matchings


def join(matching,x,y):
    mate = {a:b for pair in matching for a,b in (pair,pair[::-1])}
    if mate[x] == y:
        return None
    retained = [pair for pair in matching if x not in pair and y not in pair]
    retained.append(tuple(sorted((mate[x],mate[y]))))
    return tuple(sorted(retained))


def project(first,second):
    wiring = []
    while len(first)>2:
        ends = sorted(v for pair in first for v in pair)
        for x,y in combinations(ends,2):
            left = join(first,x,y)
            right = join(second,x,y)
            if left is not None and right is not None and left != right:
                wiring.append((x,y))
                first,second = left,right
                break
        else:
            raise AssertionError('No distinguishing join')
    assert first != second
    return wiring,first,second


def main():
    for n in (4,6,8,10,12):
        # By relabelling any ordered first matching may be fixed to this one.
        base = tuple((i,i+1) for i in range(0,n,2))
        compared = 0
        for other in matchings(list(range(n))):
            if base != other:
                wiring,_,_ = project(base,other)
                assert len(wiring) == n//2-2
                compared += 1
        print('ports',n,'all alternatives to fixed matching',compared)
    first = ((0,3),(1,2),(4,9),(5,8))
    second = ((0,5),(1,4),(2,9),(3,8))
    wires,left,right = project(first,second)
    print('eight-port target: join',wires,'distinct outputs',left,right)


if __name__ == '__main__':
    main()
