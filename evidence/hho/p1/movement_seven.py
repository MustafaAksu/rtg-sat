"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_seven.py."""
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


orbits = sorted({orbit(Q(k,n)) for n in range(2,393) for k in (1,-1)})
orbits = [o for o in orbits if len(o)<=7]
all7 = list(multisets(orbits,7))
ts = [t for t in all7 if any(x.denominator==6 for x in t)]
print("total",len(all7),"sixth",len(ts))
counts=Counter()
for t in ts:
    if len(components((Q(0),)+t))>1:
        counts[0]+=1
        continue
    n=lcm(*(x.denominator for x in t))
    primes=[p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,p))]
    least=min(movement(t,n//p) for p in primes)
    assert least==min(movement(t,j) for j in range(1,n))
    assert 1<=least<=6 and movement(t,n//3)<=7
    assert gcd(7,sum(x.denominator==6 for x in t))==1
    counts[least]+=1
print("disconnected",counts[0],"least movement 1..6",[counts[i] for i in range(1,7)])
assert len(set(all7))==len(all7)==2028 and len(ts)==1422
assert counts=={0:478,1:46,2:376,3:219,4:209,5:63,6:31}
for r in range(53,144):
    assert (r-14)**2*2>r*r
    assert 8*6<r and 7*7<r
    for b in (6,7):
        if r%b==0:
            assert r//b>7
    for n in range(16,2*r+1):
        if 2*r<=7*n:
            assert n*(n-3)//2>r
            assert n*(n-1)*(n-5)//12>r
print("r=53..143: trace, generation, blocks and alternating inequalities passed")
