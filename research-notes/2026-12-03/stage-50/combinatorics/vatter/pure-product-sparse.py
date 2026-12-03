"""Exact boundary check for the dominant-run invariant, including d=N."""
from itertools import combinations_with_replacement
from runpy import run_path
from pathlib import Path

append=run_path(str(Path(__file__).with_name('pure-product.py')))['append']


def signed(row):
    at=lambda i: row[i] if 0<=i<len(row) else 0
    return [at(k)+at(k-1)-at(k-2) for k in range(len(row)+2)]


def check_signs(row):
    down=False
    for x in row:
        if down and x>0:return False
        down|=x<0
    return True


def differences(row):
    return [row[0]]+[b-a for a,b in zip(row,row[1:])]


if __name__=='__main__':
    stems=steps=0
    for m in range(1,6):
        for seq in combinations_with_replacement(range(3,11),m):
            p=[1]
            for a in seq:p=append(p,a)
            if not check_signs(signed(p)):continue
            stems+=1
            for shift in (0,1,2,3,19):
                q=append(p,len(p)-1+shift)
                assert check_signs(differences(q))
                assert check_signs(signed(q))
                steps+=1
    print('eligible stems',stems,'exact dominant steps',steps)
