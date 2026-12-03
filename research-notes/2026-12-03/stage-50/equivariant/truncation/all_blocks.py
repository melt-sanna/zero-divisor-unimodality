from frobenius import check
import sys
for r in range(4,int(sys.argv[1])+1):
    for s in range(2,r):
        for b in range(s+1,2*s+3):
            check(b,s,r)
