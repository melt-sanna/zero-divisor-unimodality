"""Check both fine-grid edits on exact partitions, including full district flood fills."""
from collections import Counter
from itertools import pairwise

def counts_and_length(rows):
    n=len(rows)
    totals=Counter(v for row in rows for v in row)
    assert totals=={c:n*n//3 for c in "ABC"}
    for color in "ABC":
        start=next((r,c) for r in range(n) for c in range(n) if rows[r][c]==color)
        queue=[start];visited={start}
        for r,c in queue:
            for y,x in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
                if 0<=y<n and 0<=x<n and (y,x) not in visited and rows[y][x]==color:
                    visited.add((y,x));queue.append((y,x))
        assert len(queue)==totals[color]
    return sum(a!=b for row in rows for a,b in pairwise(row))+sum(
        a!=b for top,bottom in pairwise(rows) for a,b in zip(top,bottom))

def test(m,t):
    widths=[4,6,6,3,3,5]
    coarse=["B"*w+"A"*(9-w) for w in widths]+["C"*9]*3
    rows=[list("".join(c*m for c in row)) for row in coarse for _ in range(m)]
    before=counts_and_length(rows)
    for r in range(m,3*m):
        assert rows[r][6*m-1]=="B"
        rows[r][6*m-1]="A"
    for i in range(2*m):
        r,c=5*m-1-i//t,3*m+i%t
        assert i//t<t and rows[r][c]=="A"
        rows[r][c]="B"
    after=counts_and_length(rows)
    assert before-after==2
    print("board",9*m,"area/district",27*m*m,"transferred each way",2*m,"interface",before,"->",after)
if __name__=="__main__":
    test(4,3)
    test(36,12)
def endpoint(m,t):
    widths=[4,6,6,3,3,5]
    coarse=["B"*w+"A"*(9-w) for w in widths]+["C"*9]*3
    rows=[list("".join(c*m for c in row)) for row in coarse for _ in range(m)]
    before=counts_and_length(rows)
    for r in range(m):
        assert rows[r][4*m]=="A"
        rows[r][4*m]="B"
    for i in range(m):
        r,c=m+i//t,6*m-1-i%t
        assert i//t<t and rows[r][c]=="B"
        rows[r][c]="A"
    after=counts_and_length(rows)
    assert before-after==1
    print("endpoint board",9*m,"transferred each way",m,"interface",before,"->",after)
if __name__=="__main__":
    endpoint(24,8)
