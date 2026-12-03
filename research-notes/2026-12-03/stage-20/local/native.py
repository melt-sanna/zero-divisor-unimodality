import ctypes as ct
import os
from pathlib import Path
lib=ct.CDLL(str(Path(os.environ['TEMP'])/'rather-spectrum.dll'))
def spectrum(adj):
    assert len(adj)<=64
    word=ct.c_uint64
    out=(word*65)()
    d=lib.spectrum(len(adj),(word*len(adj))(*adj),out)
    return list(out[:d+1])
def colored(adj,flags):
    dll=ct.CDLL(str(Path(os.environ['TEMP'])/'rather-colored.dll'))
    w=ct.c_uint64
    swapped=sum(flags)>len(flags)//2
    if swapped: flags=[not x for x in flags]
    out=(w*(65*65))()
    dll.colored(len(adj),(w*len(adj))(*adj),w(sum(1<<i for i,f in enumerate(flags) if f)),out)
    return {((j,i) if swapped else (i,j)):out[65*i+j] for i in range(65) for j in range(65) if out[65*i+j]}

