"""Reconstruct #123 survivors and check the small-movement obstruction.

Run python3 -I evidence/hho/p1/core_overgroup.py from root.
If #123 is not yet merged, supply its movement_three.py as the last argument.
"""
import contextlib
import hashlib
import io
import runpy
import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations

path = Path(sys.argv[1] if len(sys.argv)>1 else 'evidence/hho/p1/movement_three.py')
if hashlib.sha256(path.read_bytes()).hexdigest() != '174af190a20e78025e76f75d4ef6472f4e9090a2ccb7626a84415e9973173c01':
    raise ValueError('Expected #123 movement_three.py at 0376c56')
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(path))


def power(row, k):
    return tuple((k*x) % 1 for x in row)


def movement(row):
    return sum(bool(x) for x in row)


counts = Counter()
for n in range(5):
    for cols in g['lifts'](n):
        rows = list(zip(*cols))
        if not all(map(g['test'], rows)) or not all(map(g['test'], g['image'](cols))):
            continue
        assert power(rows[0],3) == power(rows[1],3)
        assert movement(power(rows[0],3)) == 2
        choice = next((i,x) for i in [0,1] for x in rows[i]
                      if x.denominator==6 and rows[i].count(x)==1)
        i,x = choice
        assert movement(rows[i])==3 and power(rows[i],3)[rows[i].index(x)]==Q(1,2)
        counts[n,i+1,x]+=1
for (n,row,phase),count in sorted(counts.items()):
    print('auxiliary',n,'row',row,'simple phase',phase,'patterns',count)
assert sum(counts.values())==16

# Enumerate possible moving multisets inside the K-block through a simple line.
excluded=0
left=0
for t in g['triples']:
    if g['screen'](t)!='pass':
        continue
    if not any(x.denominator in (6,12) for x in t):
        left+=1
        continue
    a = next(x for order in (6,3,2) for x in t if t.count(x)==1 and x.denominator==order)
    parts=set()
    for k in (2,3):
        for part in combinations(t,k):
            if a not in part:
                continue
            if not all(set(g['orbit'](x)) <= set(part) for x in part):
                continue
            assert any(x.denominator in (6,12) for x in part)
            assert any(0 < movement(power(part,j)) <= 2 for j in (2,3,6))
            parts.add(part)
    assert t in parts
    excluded+=1
    print('triple',*(str(x) for x in t),'anchor',a,'block options',len(parts))
assert (excluded,left)==(13,8)
print('further exclusions',excluded,'untested by this step',left)
