"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_eight.py."""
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


orbits = sorted({orbit(Q(k,n)) for n in range(2,513) for k in (1,-1)})
orbits = [o for o in orbits if len(o)<=8]
spectra = list(multisets(orbits,8))
ts = [t for t in spectra if any(x.denominator==6 for x in t)]
assert len(set(spectra))==len(spectra)==4398 and len(ts)==3156
counts=Counter()
for t in ts:
    if len(components((Q(0),)+t))>1:
        counts[0,0]+=1
        continue
    n=lcm(*(x.denominator for x in t))
    least=min(movement(t,j) for j in range(1,n))
    D=gcd(8,*(t.count(x) for x in t if x.denominator in (2,3,6)))
    assert D in (1,2,4) and 1<=least<=7
    counts[least,D]+=1
    if least==7:
        assert n==6 and tuple(sorted((-x)%1 for x in t))!=t
print("total",len(spectra),"sixth",len(ts),"disconnected",counts[0,0])
for i in range(1,8):
    print("minimum",i,"D = 1,2,4",*(counts[i,j] for j in (1,2,4)))
assert counts[7,1]==36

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

for n in [14,15]:
    a=min(ordinary_floor(n))
    assert a>4*n
    print("A",n,"nonstandard ordinary floor",a)
for r in range(53,196):
    for b in (6,7,8):
        if r%b==0:
            assert r//b>2*(8-b)
    for k in (1,2,4):
        if r%k:
            continue
        s=r//k
        m=8//k
        for p in range(2,s+1):
            if s%p==0 and p*p<=s:
                assert p+s//p-2>m
        if k!=4:
            assert 2*(s-2*(m-1))**2>s*s and 2*(s-2*m)>s
print("block, tensor and trace checks passed")
