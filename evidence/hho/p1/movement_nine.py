"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_nine.py."""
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


orbits = sorted({orbit(Q(k,n)) for n in range(2,649) for k in (1,-1)})
orbits = [o for o in orbits if len(o)<=9]
ts=list(multisets(orbits,9))
counts=Counter()
sixth=0
reciprocal=0
for t in ts:
    if not any(x.denominator==6 for x in t):
        continue
    sixth+=1
    if len(components((Q(0),)+t))>1:
        counts[0,0]+=1
        continue
    n=lcm(*(x.denominator for x in t))
    m=min(movement(t,j) for j in range(1,n))
    D=gcd(9,*(t.count(x) for x in t if x.denominator in (2,3,6)))
    counts[m,D]+=1
    assert D in (1,3) and 1<=m<=8
    if m>=7 and tuple(sorted((-x)%1 for x in t))==t:
        print('reciprocal minimum',m,'phases',*(str(x) for x in t))
        assert n==6 and movement(t,2)==8
        reciprocal+=1
assert len(set(ts))==len(ts)==9174 and sixth==6768 and reciprocal==2
print('total',len(ts),'sixth',sixth,'disconnected',counts[0,0])
for j in range(1,9):
    print('minimum',j,'D=1,3',counts[j,1],counts[j,3])
def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n,top),0,-1):
        for rest in partitions(n-k,k):
            yield (k,)+rest

def ordinary_floor(n):
    from math import prod, factorial
    for p in partitions(n,n):
        if max(p[0],len(p))>=n-1:
            continue
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        yield factorial(n)//hooks//(2 if p==dual else 1)

for n in range(12,16):
    floor=min(ordinary_floor(n))
    print("A",n,"nonstandard ordinary floor",floor)
    assert floor>=9*n//2
for r in range(53,256):
    assert 2*(r-18)>r
    for p in range(2,r+1):
        if any(p**e==r for e in range(1,9)):
            assert p*(r-16)**2>r*r
    for b in range(6,10):
        assert r>2*b*(9-b)
    for p in range(2,r+1):
        if r%p==0 and p*p<=r:
            assert p+r//p-2>9
print('trace, block and tensor checks passed')
