"""Independent raw traversal for one graph per newly generated degree profile."""
from check_thirteen import rotations, lengths, contraction, evaluate, quartic
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'data-audit'))
from reconstruct_small import counts

for ds in [(5,3,3,3),(4,4,3,3),(4,3,3,3,3),(3,3,3,3,3,3)]:
    groups,p,loops=next(rotations(ds))
    ls=next(lengths([1+int(v) for v in loops],13))
    expected=evaluate(contraction(groups,p),ls)
    assert tuple(counts(13,quartic(groups,p,ls)))==expected
    print(ds,expected,flush=True)
