"""Finite audit for the short degree-floor argument. Python 3, SymPy 1.14."""
from math import comb, factorial, prod
from sympy.combinatorics import Permutation, PermutationGroup

left=set()
counts=[0,0]
for r in range(15,53):
    for h in range(2,(2*r+8)//19+1):
        assert r>h*h and 5*(r-1)+56>2*(2*r+8)
        if h>=3:
            assert r>8*h and 2*(r-2*h)**2>r*r and r>9*h-4
        for t in range(1,h+1):
            for e in range(1,h+1):
                k=t*e
                if k==1 or h%k or r%k:
                    continue
                counts[t==1]+=1
                s=r//k
                assert s>h
                extra=2*(t-1)*(e*s-h) if t>1 else (e+1)*(s-h)
                if 19*h+extra<=2*r+8:
                    left.add((t,e,h,s))
assert left=={(2,1,2,s) for s in range(13,27)}|{(1,2,2,s) for s in range(24,27)}
print('before budget: multiple types, single type',*counts)
for t,e in [(2,1),(1,2)]:
    print('surviving t e h',t,e,2,'s',sorted(s for i,j,h,s in left if (i,j)==(t,e)))


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n,top),0,-1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


rows=[]
for n in range(10,15):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        s=factorial(n)//hooks//(2 if p==dual else 1)
        if not 25<=s<=52:
            continue
        assert p!=dual
        if len(p)==2:
            def fixed(j):
                return sum(comb(2,i)*comb(n-4,j-2*i) for i in range(3) if j>=2*i)
            trace=fixed(p[1])-fixed(p[1]-1)
        else:
            assert p[1:]==(1,1)
            trace=((n-5)**2-(n-1))//2
        assert (s-abs(trace))%2==0 and (s-abs(trace))//2>10
        rows.append((p,s))
        print(p,'degree',s,'trace',trace,'minimum movement',(s-abs(trace))//2)
assert len(rows)==5


def transvection(v):
    dual=((v & 85)<<1)|((v & 170)>>1)
    return Permutation([x ^ (v*((x & dual).bit_count()%2)) for x in range(256)])


vectors=[1,4,16,64,85,228,174,232,135]
gens=[transvection(v) for v in vectors]
assert len(set(gens))==9 and all(g.order()==2 for g in gens)
assert all(g*h==h*g for g in gens[:5] for h in gens[:5])
order=PermutationGroup(gens).order()
assert order==2**16*prod(4**i-1 for i in range(1,5))==47377612800
print('nine transvections, first five commute, order',order)
