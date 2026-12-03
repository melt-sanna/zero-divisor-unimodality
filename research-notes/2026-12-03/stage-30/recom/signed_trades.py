"""Integral base cases for signed two-district exchanges, using unimodular operations."""

from invariants import generate


def diagonal(rows):
    """Clear pivot rows/columns by Euclidean steps. Smith divisibility is unnecessary."""
    a = [list(row) for row in rows]
    h, w = len(a), len(a[0])
    result = []
    for k in range(min(h,w)):
        pair = min(((i,j) for i in range(k,h) for j in range(k,w) if a[i][j]),
                   key=lambda pos: abs(a[pos[0]][pos[1]]), default=None)
        if pair is None:
            break
        i,j = pair
        a[i],a[k] = a[k],a[i]
        for row in a:
            row[k],row[j] = row[j],row[k]
        while True:
            for i in range(k+1,h):
                if a[i][k]:
                    quotient = a[i][k] // a[k][k]
                    a[i] = [b-quotient*c for b,c in zip(a[i],a[k])]
                    if a[i][k]:
                        a[i],a[k] = a[k],a[i]
                        break
            else:
                for j in range(k+1,w):
                    if a[k][j]:
                        quotient = a[k][j] // a[k][k]
                        for row in a:
                            row[j] -= quotient*row[k]
                        if a[k][j]:
                            for row in a:
                                row[j],row[k] = row[k],row[j]
                            break
                else:
                    break
        result.append(abs(a[k][k]))
    assert all(a[i][j]==0 for i in range(h) for j in range(w) if i!=j)
    return result


def verify(n):
    board,tiles,_,covers = generate(n)
    indices = diagonal([[t >> i & 1 for i in range(len(board))] for t in tiles])
    assert len(indices)==len(board)
    image_index = 1
    for i in indices:
        image_index *= i
    assert image_index==3
    if n==3:
        print("side=3 incidence image index=3")
        return
    rows = []
    for pairs in covers.values():
        a,b = pairs[0]
        for c,d in pairs[1:]:
            row = [0]*len(tiles)
            row[a]=row[b]=1
            row[c]=row[d]=-1
            rows.append(row)
    swaps = diagonal(rows)
    assert swaps == [1]*(len(tiles)-len(board))
    print(f"side={n} incidence image index={image_index} "
          f"exchange lattice rank={len(swaps)} nonunit diagonal entries=0")


if __name__=="__main__":
    for n in (3,4,5):
        verify(n)
