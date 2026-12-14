"""Exact phase arithmetic in Q/Z. Run python3 -I evidence/hho/p1/movement_three.py."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, combinations
from functools import lru_cache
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



@lru_cache(None)
def screen(t):
    block = len(components((Q(0),)+t))>1
    n = lcm(*(x.denominator for x in t))
    refl = any(sum((x*k)%1 != 0 for x in t)==1 for k in range(1,n+1))
    return ('pass','power','block','both')[2*block+refl]

orbits={orbit(Q(k,n)) for n in range(2,73) for k in range(1,n) if gcd(n,k)==1}
small=sorted(o for o in orbits if len(o)<=3)
triples=sorted({tuple(sorted(x+y+z)) for x in small for y in small+[()] for z in small+[()] if len(x+y+z)==3})
print('K triples',len(triples),dict(Counter(map(screen,triples))))
for t in triples:
    if screen(t)=='pass':
        print(*(str(x) for x in t),'order',lcm(*(x.denominator for x in t)), 'det phase',sum(t)%1)

def edge(i,j,t):
    return tuple((t*((k==i)-(k==j)))%1 for k in range(4))

active=tuple(Q(e,6) for e in (1,3,4,4))
single, double = (sorted(tuple(edge(i,j,t) for t in o)
                   for o in small if len(o)==r for i,j in combinations(range(4),2)) for r in (1,2))
def lifts(n):
    for k in range(n//2+1):
        for a in combinations_with_replacement(single,n-2*k):
            for b in combinations_with_replacement(double,k):
                cols=(active,)+sum(a+b,())
                if all(sum(bool(x) for x in row)<=3 for row in zip(*cols)):
                    yield cols

def image(cols):
    zero=(Q(0),)*len(cols)
    seen={zero}
    queue=[zero]
    gens=list(zip(*cols))
    while queue:
        x=queue.pop()
        for row in gens:
            y=tuple((a+b)%1 for a,b in zip(x,row))
            if y not in seen:
                queue.append(y)
                seen.add(y)
    return seen

def test(row):
    return screen(tuple(sorted(x for x in row if x)))=='pass'

assert len(triples)==54
assert Counter(map(screen,triples)) == {'block':16,'both':4,'power':13,'pass':21}
assert {lcm(*(x.denominator for x in t)) for t in triples if screen(t)=='pass'} == {2,3,4,6,9,12}
expected = [(1,0,0,0),(30,0,0,0),(483,0,0,0),(2540,32,8,2),(2847,154,8,0)]
for n in range(5):
    counts=Counter()
    for cols in lifts(n):
        rows=list(zip(*cols))
        counts['raw']+=1
        if not all(map(test,rows)):continue
        counts['local']+=1
        group=image(cols)
        passed = all(map(test,group))
        # For this complete subgroup compare to direct reflection and cut detection.
        def bad(w):
            live = [x for x in w if x]
            if len(live)==1:
                return True
            for cut in range(1,1<<len(live)):
                if all(not prime_power((x-y).denominator)
                       for i,x in enumerate(live) if cut>>i&1
                       for j,y in enumerate(live+[Q(0)]) if not (cut>>j&1)):
                    return True
            return False
        assert passed == (not any(bad(w) for w in group))
        if not passed:continue
        # Record further necessary features of every surviving multiset.
        assert all(6*x%1==0 for col in cols for x in col)
        assert len(group)=={3:18,4:54}[n]
        assert sorted(sum(x!=0 for x in row) for row in rows)=={3:[2,2,3,3],4:[3]*4}[n]
        assert sum(any(x==Q(1,2) or x.denominator==6 for x in col) for col in cols)==2
        assert all(not any(x.denominator%2==0 for x in col[2:]) for col in cols)
        counts['joint']+=1
        sl=all(sum(row)%1==0 for row in rows)
        counts['SL']+=int(sl)
        print('pass', ' '.join(','.join(str(x) for x in col) for col in cols[1:]),len(group),sl)
    assert tuple(counts[key] for key in ('raw','local','joint','SL'))==expected[n]
    print(n,dict(counts))
