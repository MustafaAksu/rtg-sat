"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_four.py."""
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


def classes(t):
    if len(components((Q(0),)+t))>1:
        return 'disconnected'
    powers = [tuple(x*j%1 for x in t if x*j%1)
              for j in range(1,lcm(*(x.denominator for x in t)))]
    least = min(map(len,powers))
    assert 1 <= least < len(t)
    # Upper limit on the number of constituents of the normal closure.
    bound = gcd(len(t), *(t.count(x) for x in t if x.denominator in (2,3,6)))
    assert bound <= 2
    if least==1:
        return 'reflection'
    return f'minimum {least}, divisor {bound}'


# phi(n) <= 8 implies n <= 128. See #122 for the CRT orbit rule.
orbits = sorted({orbit(Q(1,n)) for n in range(2,129)} |
                {orbit(Q(-1,n)) for n in range(2,129)})
orbits = [o for o in orbits if len(o)<=4]
for m in range(1,5):
    spectra = list(multisets(orbits,m))
    assert len(set(spectra))==len(spectra)
    target = [t for t in spectra if any(x.denominator==6 for x in t)]
    print('movement',m,'total',len(spectra),'with primitive sixth',len(target))
    print(sorted(Counter(classes(t) for t in target).items()))
    if m==4:
        assert (len(spectra),len(target))==(150,90)
        for t in target:
            if classes(t).endswith('divisor 2'):
                print('possible doubling:',*(str(x) for x in t))
