"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_five.py."""
from fractions import Fraction as Q
from math import gcd, lcm
from collections import Counter


def prime_power(n):
    if n < 2:
        return False
    p = next(k for k in range(2, n+1) if n % k == 0)
    while n % p == 0:
        n //= p
    return n == 1


def orbit(x):
    n = lcm(x.denominator, 3)
    return tuple(sorted({(k*x) % 1 for k in range(1, n)
                         if gcd(k, n) == 1 and k % 3 == 1}))


def components(phases):
    todo = set(phases)
    parts = []
    while todo:
        seen = {todo.pop()}
        queue = list(seen)
        while queue:
            x = queue.pop()
            for y in list(todo):
                if prime_power((x-y).denominator):
                    seen.add(y)
                    queue.append(y)
                    todo.remove(y)
        parts.append(frozenset(seen))
    return parts


def multisets(orbits, r, start=0):
    if not r:
        yield ()
        return
    for j in range(start,len(orbits)):
        o = orbits[j]
        if len(o) <= r:
            for tail in multisets(orbits,r-len(o),j):
                yield tuple(sorted(o+tail))


def movement(t, j):
    return sum(bool((x*j) % 1) for x in t)


orbits = sorted({orbit(Q(k,n)) for n in range(2,201) for k in (1,-1)})
orbits = [o for o in orbits if len(o)<=5]
spectra = list(multisets(orbits,5))
assert len(spectra)==len(set(spectra))==378
target = [t for t in spectra if any(x.denominator==6 for x in t)]
assert len(target)==246
counts = Counter()
for t in target:
    if len(components((Q(0),)+t))>1:
        counts[0]+=1
        continue
    n=lcm(*(x.denominator for x in t))
    m=min(movement(t,j) for j in range(1,n))
    counts[m]+=1
    assert gcd(5,sum(x.denominator==6 for x in t))==1
    if m==4:
        assert n==6 and min(movement(t,2),movement(t,3))==4
        print(*(str(x) for x in t), 'm2',movement(t,2),'m3',movement(t,3))
assert counts=={0:96,1:16,2:68,3:45,4:21}
print('total',len(spectra),'target',len(target),'disconnected',counts[0])
print('least nonidentity power movement',[(j,counts[j]) for j in range(1,5)])
for r in range(53,64):
    assert not any(b**a==r for b in range(2,9) for a in range(2,7))
    assert 13*4<r and 10*5<r
    assert 5*(r-1)>2*(2*r+8)
print('53..63: no perfect powers, alpha thresholds and scalar budget verified')
