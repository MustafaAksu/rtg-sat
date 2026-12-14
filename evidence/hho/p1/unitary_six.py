"""Conjugate generation in PSU6(2) on isotropic lines. SymPy 1.14.0."""
from sympy.combinatorics import Permutation, PermutationGroup
from functools import reduce
from operator import xor
from math import prod, factorial


def scale(x):
    # Multiply by w, where w^2=w+1, in each two-bit coordinate.
    return ((x & 1365)<<1) ^ ((x & 2730)>>1) ^ (x & 2730)


def line(x):
    return min(x,scale(x),scale(scale(x)))


def dot(x,y):
    # linear in x
    return reduce(xor, (mul[(x>>i)&3][conj[(y>>i)&3]] for i in range(0,12,2)))


mul=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
conj=[0,1,3,2]
points=[x for x in range(1,4096) if line(x)==x and not dot(x,x)]
assert len(points)==693
idx={v:i for i,v in enumerate(points)}


def action(f):
    return Permutation([idx[line(f(x))] for x in points])


def trans(v):
    assert v in idx
    multiples=[0,v,scale(v),scale(scale(v))]
    return action(lambda x:x^multiples[dot(x,v)])


def diag(d):
    return action(lambda x:sum(mul[c][(x>>(2*i))&3]<<(2*i) for i,c in enumerate(d)))


words=[
    [1585, 86, 1071, 482, 1711, 1639, 1917, 287],
    [1293, 90, 472, 1410, 87, 448, 1602, 1462],
    [476, 1517, 1799, 18, 1797, 1662, 1163, 376],
    [2000, 1161, 295, 299, 1859, 1533, 1798, 1705],
]
gs=[reduce(lambda a,b:a*b,map(trans,word)) for word in words]
for d in [(1,1,1,1,2,3),(1,1,1,2,2,2),(1,1,2,2,3,3)]:
    z=diag(d)
    assert z.order()==3
    group=PermutationGroup([z]+[(~g)*z*g for g in gs])
    assert group.order()==9196830720 and all(group.contains(g) for g in gs)
    print(d, 'lines',len(points),'generators',5,'order',group.order())


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n,top),0,-1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


remaining=[]
for n in range(10,16):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        s=factorial(n)//hooks//(2 if p==dual else 1)
        if 53<=s<=11*n//2:
            remaining.append((p,s))
            vals=[]
            for j in range(1,n//3+1):
                f=n-3*j
                vals.append(f*(f-3)//2 if p[1]==2 else (f-1)*(f-2)//2)
            print(p,s,'max abs trace',max(map(abs,vals)))
            assert max(map(abs,vals))<s-22
assert remaining==[((10,2),54),((10,1,1),55),((11,2),65),((11,1,1),66),((12,2),77)]
for r in range(53,400):
    assert 4*(2*r-33)**2>4*r*r
    assert 3*(2*r-33)**2>4*r*r
    assert 2*(r-22)>r and 4*r>13**2
    for b in range(6,r):
        if r%b==0:
            assert b+r//b-1>=14
    if r>=81:
        assert r>8*10 and r>7*11
print('degree checks passed')
