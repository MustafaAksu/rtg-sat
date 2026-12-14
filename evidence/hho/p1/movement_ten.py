"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_ten.py."""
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


orbits = sorted({orbit(Q(k,n)) for n in range(2,801) for k in (1,-1)})
orbits = [o for o in orbits if len(o)<=10]
ts=list(multisets(orbits,10))
counts=Counter()
sixth=0
for t in ts:
    if not any(x.denominator==6 for x in t):
        continue
    sixth+=1
    if len(components((Q(0),)+t))>1:
        counts[0,0]+=1
        continue
    n=lcm(*(x.denominator for x in t))
    m=min(movement(t,j) for j in range(1,n))
    D=gcd(10,*(t.count(x) for x in t if x.denominator in (2,3,6)))
    assert m<10 and D in (1,2,5)
    counts[m,D]+=1
assert len(set(ts))==len(ts)==18588 and sixth==13950
print("total",len(ts),"sixth",sixth,"disconnected",counts[0,0])
for m in range(1,10):
    print("minimum",m,"D=1,2,5",*(counts[m,j] for j in (1,2,5)))
for r in range(53,324):
    for b in range(6,11):
        assert r>2*b*(10-b)
    for k in (1,2,5):
        if r%k:
            continue
        s,a=r//k,10//k
        for p in range(2,s+1):
            if s%p==0 and p*p<=s:
                assert p+s//p-2>a
        if (k==1 and 73<=s<324) or (k==2 and 37<=s<64):
            assert 2*(s-2*(a-1))**2>s*s and 2*(s-2*a)>s
            assert s>8*(a-1) and s>7*a
print("block, tensor, trace and generation inequalities passed")
