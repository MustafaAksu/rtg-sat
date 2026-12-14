"""Replay the interval and the linear certificates. Standard library only."""
from collections import defaultdict
from math import comb, factorial, prod


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(top,n),0,-1):
        for tail in partitions(n-k,k):
            yield (k,)+tail


# (rank, first degree, last degree) -> multipliers of 1, u, E, p
weights={
    (3, 90, 99): (29666, 435000, 108833, 333),
    (4, 68, 74): (32000, 201000, 74500, 8000),
    (5, 54, 59): (32222, 50740, 57129, 17777),
    (6, 45, 49): (38333, 60277, 35138, 21666),
    (7, 39, 42): (39047, 0, 29246, 30952),
    (8, 34, 37): (44230, 18461, 19807, 35769),
    (9, 30, 33): (46500, 5500, 15500, 43500),
    (10, 27, 29): (52500, 12750, 11375, 47500),
    (11, 25, 27): (58709, 23548, 8387, 51290),
    (12, 23, 24): (57931, 5172, 7586, 62068),
    (13, 21, 23): (62857, 12448, 5612, 67142),
    (14, 20, 21): (63750, 9500, 4875, 76250),
    (15, 18, 19): (67857, 17142, 3392, 82142),
    (16, 17, 18): (69230, 8461, 3076, 90769),
    (17, 16, 17): (73333, 11333, 2666, 96666),
    (18, 15, 16): (83600, 5960, 2660, 96400),
    (19, 15, 15): (92307, 9580, 2447, 97692),
    (20, 14, 14): (101351, 14324, 2027, 98648),
    (21, 13, 14): (104426, 10655, 1721, 105573),
    (22, 13, 13): (108888, 11777, 1555, 111111),
    (23, 12, 13): (105050, 11010, 1313, 124949),
    (24, 12, 12): (109751, 12302, 1173, 130248),
    (25, 11, 11): (128892, 11060, 1053, 121107),
    (26, 11, 11): (133666, 9656, 1092, 126333),
    (27, 10, 11): (134117, 11176, 882, 135882),
    (28, 10, 10): (141559, 12980, 766, 138440),
    (29, 10, 10): (145073, 12936, 716, 144926),
}
scale=10000


def certificate(k,s):
    (A,B,C,D),=[w for (rank,lo,hi),w in weights.items() if rank==k and lo<=s<=hi]
    count=0
    for u in range(k+1):
        for m in partitions(u,k):
            E=k*k-(k-u)**2-sum(x*x for x in m)
            for p in range(s+1):
                if not u+p:
                    continue
                f=s-p
                match=(k-u)*f
                capacity=p
                for x in m:
                    take=min(capacity,f+1)
                    match+=x*take
                    capacity-=take
                cost=max(k,k*s-match)
                assert scale*cost>=A+B*u+C*E+D*p
                count+=1
    gap=19*A+max(11,2*k)*B+2*(k*k-1)*C+2*s*D-scale*(2*k*s+8)
    assert gap>0
    return count,gap


left=defaultdict(list)
total=0
coarse=set()
square=set()
block_counts=defaultdict(int)
for r in range(270,300):
    for h in range(2,(2*r+8)//19+1):
        assert h<=31 and r>9*h and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b:
                continue
            l=r//b
            assert h<6*b and l>3+h-b
            for q in range(2,h//b+1):
                if l%q or h%q:
                    continue
                if 19*h+2*(q-1)*(r//q-h)>2*r+8:
                    continue
                assert q==2 and l>h and h//q<2*b
                assert l//q>=2*(2+h//q-b) and l//q>=5
                coarse.add((r,h,b,q))
            for D in range(1,h//b+1):
                block_counts[D]+=1
                if D>=2:
                    assert l>2*D+2*(h-D*b)
                    assert l>2*(4*D-1)
                    assert l>(D+1)**2
        for q in range(2,r):
            if r%q==0 and q*q<=r:
                assert q+r//q-2>h
            if q*q==r and q<=h:
                if r-q+17*h<=2*r+8:
                    square.add((r,h,q))
            if 2<=q<=6:
                for j in range(3,9):
                    if q**j==r:
                        assert q**(j-1)>h
        for t in range(1,h+1):
            for e in range(1,h+1):
                k=t*e
                if k==1 or h%k or r%k:
                    continue
                total+=1
                s=r//k
                a=h//k
                extra=2*(t-1)*(e*s-h) if t>1 else (e+1)*max(0,s-h)
                if 19*h+extra>2*r+8:
                    continue
                assert s>a*a and s>=10
                assert s==10 and a==1 or s>=11
                if (a>2 and 4*a*a>s):
                    assert (a==3 and 29<=s<=35) or (135<=s<=149 and 6<=a<=9 and s>16*a)
                assert s-a>(s+1)/2
                if t==1:
                    assert h%k==0 and h>=k
                left[t,e,h].append(s)
assert square=={(289,17,17),(289,18,17)}
assert 4*136+15*17>586
assert 2*152+17*17>586
assert all(m+136-m*(17-m)<=137 for m in range(17))
assert 586-2*136-16*17==42 and 17*(17-9)>42
print('square boundary',sorted(square))
print('block counts',dict(block_counts),'remaining groupings',len(coarse))
print('initial types',total,'surviving first tests',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    print('t e h',*key,'s',*values)
cases={(e,s) for (t,e,h),values in left.items() if t==1 and e>=3 for s in values}
assert all(3<=e<=29 for e,s in cases)
for k in sorted({e for e,s in cases}):
    tests=[certificate(k,s) for e,s in sorted(cases) if e==k]
    print('k',k,'tests',sum(n for n,g in tests),'minimum gap x10000',min(g for n,g in tests))


from functools import lru_cache


@lru_cache(None)
def transposition(p):
    if sum(p)==2:
        return 1 if p==(2,) else -1
    return sum(transposition(tuple(x for x in p[:i]+(m-1,)+p[i+1:] if x))
               for i,m in enumerate(p) if i+1==len(p) or m>p[i+1])


rows=[]
for n in range(11,27):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        assert not 29<=r<=35
        if n>=18 and 135<=r<=149:
            assert n==18 and p!=dual and (r-abs(transposition(p)))//2>9
            print('type',p,r,'swap minimum',(r-abs(transposition(p)))//2)
        if not 270<=r<=299:
            continue
        assert p!=dual
        if n<20:
            lower=(r-abs(transposition(p)))//2
            cap=(2*r+8)//19
            assert lower>cap
            print(p,'degree',r,'minimum swap movement',lower,'cap',cap)
        else:
            assert p[1:] in [(2,),(1,1)] and n in (25,26)
            assert r-abs(transposition(p))>=2*(n-3)
            for m in range(3,n+1):
                f=n-m
                for t in range(m//2+1):
                    trace=f*(f-3)//2+t if p[1:]==(2,) else (f-1)*(f-2)//2-t
                    for deficit in range((m+1)//2,m):
                        lower2=max(r-abs(trace),2*r-(n-1)*(n-deficit+1))
                        assert lower2>=2*(n-10+7*deficit)
            cost=19*(n-10)+14*(n-1)
            assert cost>2*r+8
            print(p,'degree',r,'cost floor',cost,'budget',2*r+8)
        rows.append(p)
assert len(rows)==7
