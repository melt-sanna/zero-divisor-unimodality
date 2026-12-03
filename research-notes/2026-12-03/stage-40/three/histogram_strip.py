"""Check constructed equal-area ReCom paths on side-anchored histograms."""

from itertools import product
from random import Random


def connected(cells):
    if not cells:
        return False
    seen = {next(iter(cells))}
    stack = list(seen)
    while stack:
        x, y = stack.pop()
        for point in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
            if point in cells and point not in seen:
                seen.add(point)
                stack.append(point)
    return len(seen) == len(cells)


def replay(heights):
    n = len(heights)
    m, k = n // 3, n*n // 3
    assert n == 3*m and sum(heights) == k and 0 <= min(heights)
    free = [n-h for h in heights]
    assert min(free) >= 2
    board = {(x, y) for x in range(n) for y in range(n)}
    a = {(x,y) for x,y in board if y < heights[x]}
    assert connected(a)

    def stripe(left):
        return {(x,y) for x,y in board if (x < m if left else x >= 2*m)}

    def split(fixed, new):
        other = board - fixed - new
        assert len(fixed) == len(new) == len(other) == k
        assert not fixed & new
        assert all(map(connected, (fixed, new, other, board-fixed)))
        return {frozenset(part) for part in (fixed, new, other)}

    def check_path(splits):
        previous = None
        for fixed, chosen in splits:
            if previous is not None:
                assert frozenset(fixed) in previous
            previous = split(fixed, chosen)
        assert previous == {frozenset((x,y) for x,y in board if x//m == i)
                            for i in range(3)}

    for right in (True, False):
        s = stripe(not right)
        if not a & s:
            check_path([(a,s), (s,stripe(right))])
            return 'misses stripe'

    j, prefix = 0, 0
    while prefix + free[j] < k:
        prefix += free[j]
        j += 1
    q = k-prefix
    # Supplement the fully used suffix from its bordering columns. A
    # horizontal row of height one suffices when either end may be used.
    for depth in ([3,1] if min(free) >= 4 else [1]):
        for flip in (False,True):
            side = (range(j) if flip else range(j+1,n))
            need = q if flip else free[j]-q
            direction = 1 if flip else -1
            limit = n-1-j if flip else j
            if need > depth*(limit+1):
                continue
            arm_start = j + direction*((need-1)//depth) if need else j
            if depth == 3 and not (m <= arm_start < 2*m):
                continue
            c = {(x,y) for x,y in board if x in side and y >= heights[x]}
            for offset in range((need+depth-1)//depth):
                column = j + direction*offset
                size = min(depth, need-depth*offset)
                c.update((column,y) for y in range(n-size,n))
            s = stripe(not flip)
            if not s & c:
                check_path([(a,c), (c,s), (s,stripe(flip))])
                return 'disjoint stripe'
            assert depth == 1
            deficit = len(c&s)
            flank = 2*m-1 if flip else m
            available = sorted((p for p in board-c if p[0] == flank),
                               key=lambda p:p[1], reverse=True)
            near = (s-c) | set(available[:deficit])
            far = stripe(flip)
            check_path([(a,c), (c,near), (near,far), (far,s)])
            return 'one-row repair'
    raise AssertionError(heights)


def main():
    from collections import Counter
    small = Counter()
    for n in (3,6):
        for heights in product(range(n-1), repeat=n):
            if sum(heights) != n*n//3:
                continue
            positive = [i for i,h in enumerate(heights) if h]
            if positive[-1]-positive[0]+1 != len(positive):
                continue
            small[n,replay(heights)] += 1
    print("all admissible height profiles with >=2 free rows through 6", sorted(small.items()))

    rng = Random(73125)
    sampled = Counter()
    for n in (9,12,15,21):
        heights = [n//3]*n
        for step in range(11000):
            small_col, large_col = rng.sample(range(n),2)
            if heights[small_col] > 1 and heights[large_col] < n-2:
                heights[small_col] -= 1
                heights[large_col] += 1
            if step % 23 == 0:
                sampled[n,replay(heights)] += 1
    print("fixed-seed paths, including repeats", sorted(sampled.items()))
    for m in (5,9,15,25):
        outside = [3*m-3]*(m-2) + [3*m-2]*2
        half = outside + [3]*((m-1)//2)
        free = half+[3*m-1]+half[::-1]
        assert replay([3*m-b for b in free]) == 'one-row repair'
        print("symmetric deep notch", 3*m, "one-row repair checked")


if __name__ == "__main__":
    main()
