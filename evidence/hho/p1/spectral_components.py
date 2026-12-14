"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/spectral_components.py."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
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


def test(pair):
    support = (Q(0),) + pair
    parts = components(support)
    for part in parts:
        assert all(set(orbit(x)) <= part for x in part)
    n = lcm(*(x.denominator for x in pair))
    reflection = False
    for k in range(1, n+1):
        after = components([(k*x) % 1 for x in support])
        for part in parts:
            assert any({(k*x) % 1 for x in part} <= b for b in after)
        reflection |= sum((k*x) % 1 != 0 for x in pair) == 1
    if len(parts) > 1:
        if reflection:
            return "both"
        return "block"
    if reflection:
        return "reflection power"
    return "unresolved"


# phi(n) <= 4 implies n <= 32 by phi(n)^2 >= n/2.
orbits = {orbit(Q(k, n)) for n in range(2, 33) for k in range(1, n) if gcd(n,k)==1}
singles = sorted(o[0] for o in orbits if len(o)==1)
pairs = sorted(set(combinations_with_replacement(singles, 2)) |
               {o for o in orbits if len(o)==2})
counts = Counter()
for pair in pairs:
    label = test(pair)
    print(*(str(x) for x in pair), label)
    counts[label] += 1
assert counts == {"block":5, "both":2, "reflection power":6, "unresolved":5}
print("K-rational moving pairs:",len(pairs),dict(counts))
# Order alone can lose information. 1/3 and 5/6 have ratio order 2.
for pair in [(Q(1,3),Q(1,6)),(Q(1,3),Q(5,6))]:
    print("full support",*(str(x) for x in pair),"components",len(components(pair)))
