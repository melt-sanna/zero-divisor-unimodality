import ctypes,os
from diagonal import *
lib=ctypes.CDLL(str(pathlib.Path(os.environ['TEMP'])/'bicolor-wide.dll'))
U=ctypes.c_uint64
def native(f):
 adj=adjacent(len(f),f)
 red=sum(1<<i for i,a in enumerate(adj) if a>>i&1)
 out=(U*2080)()
 deg=lib.count(len(adj),(U*len(adj))(*adj),U(red),out)
 return Counter({(r,d-r):out[d*(d+1)//2+r] for d in range(deg+1) for r in range(d+1) if out[d*(d+1)//2+r]})
if __name__=='__main__':
 import diagonal
 diagonal.counts=native
 diagonal.main()

