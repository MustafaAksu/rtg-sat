"""Exact generation check for Ω8+(2) on F2^8. Requires SymPy."""

from sympy.combinatorics import Permutation, PermutationGroup

def q(x):
    return sum(bool((x >> j) & 3) for j in (0,2,4,6)) % 2

def sym(v):
    assert q(v)
    return Permutation([x^v if q(x^v)==q(x) else x for x in range(256)])

def rotation(x,k):
    for j in range(0,2*k,2):
        a=(x>>j)&3
        x ^= (a ^ (0,2,3,1)[a]) << j
    return x

T={v:sym(v) for v in range(256) if q(v)}
certificates = [
    ['e2474b9c7851a1b801263be3', '801991272de84d2a2574874f', '3a51d245352e034e8aa32d62', 'e3682f1ecb981d981d618762'],
    ['87161e37a858a492ace1864b', '39982aece49cf280f8988746', 'f2532f4a03801d20086c518b', '02f804acd4d28ba2e3474a86'],
    ['3f1ae245c55386f198c6ce4e', '2d494003478e8f2a85588d03', 'e336fc7c0c5247dc1e3fcbb4', '0ccd3a98171bc9a4ec54d363'],
    ['c7872b52f18acaa46c3d2d78', '10396804688d85357163d43f', 'c954dcce871d46e445151ad2', '3e8a4d54c98db34546b26427'],
]
for k,words in enumerate(certificates,1):
    u=Permutation([rotation(x,k) for x in range(256)])
    assert u.order()==3 and all(q(u(x))==q(x) for x in range(256))
    gens=[u]
    conjugators=[]
    for word in words:
        g=Permutation(255)
        assert len(bytes.fromhex(word))==12
        for v in bytes.fromhex(word):
            g=g*T[v]
        conjugators.append(g)
        gens.append((~g)*u*g)
    subgroup=PermutationGroup(gens)
    size=subgroup.order()
    assert all(subgroup.contains(g) for g in conjugators)
    assert len(gens)==5 and size==174182400
    print('planes',k,'generators',len(gens),'order',size)
