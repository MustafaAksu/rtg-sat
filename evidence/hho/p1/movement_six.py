"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_six.py."""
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


orbits = sorted({orbit(Q(k,n)) for n in range(2,289) for k in (1,-1)})
orbits = [o for o in orbits if len(o)<=6]
all6 = list(multisets(orbits,6))
ts = [t for t in all6 if any(x.denominator==6 for x in t)]
assert len(set(all6))==len(all6)==900 and len(ts)==606
counts = Counter()
for t in ts:
    if len(components((Q(0),)+t))>1:
        counts[0,0]+=1
        continue
    n=lcm(*(x.denominator for x in t))
    least=min(movement(t,j) for j in range(1,n))
    # A prime-order power attains the minimum.
    primes=[p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,p))]
    assert min(movement(t,n//p) for p in primes)==least
    assert n%3==0 and movement(t,n//3)<=6
    D=gcd(6,*(t.count(x) for x in t if x.denominator in (2,3,6)))
    assert D in (1,2,3) and 1<=least<=5
    counts[least,D]+=1
    if least==5:
        assert n==6
assert counts=={(0,0):211,(1,1):34,(2,1):148,(2,2):14,(3,1):94,
                (3,3):4,(4,1):62,(4,2):13,(5,1):26}
print('total',len(all6),'sixth',len(ts),'disconnected',counts[0,0])
for i in range(1,6):
    print('least',i,'D=1,2,3',*(counts[i,j] for j in (1,2,3)))
for r in range(53,100):
    assert (r-12)**2 * 2 > r*r
    assert 10*5<r and 8*6<r
    for k in (1,2,3):
        if r%k==0:
            s=r//k
            assert s>=18 and (6//k)**2<s
print('degrees 53..99: trace, generation and tensor inequalities OK')
