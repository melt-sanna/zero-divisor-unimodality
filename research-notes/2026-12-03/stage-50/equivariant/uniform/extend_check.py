from kronecker import verify
import sys
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    a,b=verify(n)
    print('n',n,'nonautomatic adjacent tensor differences',a,'irreducible multiplicities',b,flush=True)
