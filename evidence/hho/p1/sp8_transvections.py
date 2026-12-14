"""Exact generation certificate for the branch-witness note. SymPy 1.14.0."""
from math import prod
from sympy.combinatorics import Permutation, PermutationGroup


def dual(v):
    return ((v & 85) << 1) | ((v & 170) >> 1)


def form(x,v):
    return (x & dual(v)).bit_count() % 2


def transvection(v):
    return Permutation([x ^ (v * form(x,v)) for x in range(256)])


vectors=[1,4,16,119,95,172,179,203,25]
generators=[transvection(v) for v in vectors]
assert all(g.order()==2 for g in generators)
assert all(g*h==h*g for g in generators[:3] for h in generators[:3])
order=PermutationGroup(generators).order()
assert order==2**16*prod(4**i-1 for i in range(1,5))==47377612800
print('generators',len(vectors),'first three commute, group order',order)
flat=[v for v in range(1,256) if not v & 170]
assert len(flat)==15 and all(form(x,y)==0 for x in flat for y in flat)
print('totally isotropic nonzero vectors',len(flat))
for k in range(1,7):
    for s in range((53+k-1)//k,576):
        d=(2*k*s+8)//(19*k)
        assert s>9*d-2
        if s<=9*d:
            print('k',k,'degree',s,'movement cap',d,'excess',9*d-s)
