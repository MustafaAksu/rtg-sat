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
    (3, 67, 78): (29565, 315217, 81304, 434),
    (3, 79, 89): (29629, 375185, 96296, 370),
    (4, 50, 58): (31384, 139076, 54923, 8615),
    (4, 59, 67): (31578, 163684, 65789, 8421),
    (5, 40, 43): (31428, 29523, 42380, 18571),
    (5, 44, 46): (31578, 29473, 47368, 18421),
    (5, 47, 50): (30666, 10888, 53555, 19333),
    (5, 51, 53): (30625, 11041, 58541, 19375),
    (6, 34, 39): (36000, 24000, 28000, 24000),
    (6, 40, 44): (36666, 35555, 32777, 23333),
    (7, 29, 33): (38750, 0, 20937, 31250),
    (7, 34, 38): (40000, 20000, 23333, 30000),
    (8, 25, 29): (44827, 16896, 13448, 35172),
    (8, 30, 33): (43636, 14545, 17272, 36363),
    (9, 23, 26): (51428, 27714, 9428, 38571),
    (9, 27, 29): (52500, 35500, 11375, 37500),
    (10, 20, 23): (49411, 6058, 8029, 50588),
    (10, 24, 26): (53571, 25714, 8928, 46428),
    (11, 19, 24): (52500, 0, 6875, 57500),
    (12, 17, 22): (54782, 434, 5217, 65217),
    (13, 16, 20): (56666, 6190, 4047, 73333),
    (14, 15, 19): (59280, 0, 3489, 80719),
    (15, 14, 17): (64000, 2000, 3000, 86000),
    (16, 13, 16): (77272, 5454, 2575, 82727),
    (17, 12, 15): (85087, 10487, 2160, 84912),
    (18, 12, 14): (88000, 10000, 2000, 92000),
    (19, 11, 14): (91296, 3832, 1729, 98703),
    (20, 10, 13): (89492, 5652, 1340, 110507),
    (21, 10, 12): (97056, 6850, 1272, 112943),
    (22, 10, 12): (103917, 7319, 1237, 116082),
    (23, 10, 11): (112149, 8691, 1168, 117850),
    (24, 10, 11): (120477, 9931, 1107, 119522),
    (25, 10, 10): (134117, 14705, 882, 115882),
    (26, 10, 10): (137910, 14626, 820, 122089),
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
for r in range(200,270):
    for h in range(2,(2*r+8)//19+1):
        assert h<=28 and r>9*h and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b:
                continue
            l=r//b
            assert h<5*b and l>3+h-b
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
                    assert l>2*(2*D+h-D*b)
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
                    assert s>16*a and s<=134
                assert s-a>(s+1)/2
                if t==1:
                    assert h%k==0 and h>=k
                left[t,e,h].append(s)
assert square=={(256,16,16)}
assert 4*120+15*16>520 and 2*120+18*16>520
assert all(m+120-m*(16-m)<128 for m in range(16))
print('square boundary',sorted(square))
print('block counts',dict(block_counts),'remaining groupings',len(coarse))
print('initial types',total,'surviving first tests',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    print('t e h',*key,'s',*values)
cases={(e,s) for (t,e,h),values in left.items() if t==1 and e>=3 for s in values}
assert all(3<=e<=26 for e,s in cases)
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
for n in range(11,25):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        if not 200<=r<=269:
            continue
        assert p!=dual
        if n<20:
            chi=transposition(p)
            lower=(r-abs(chi))//2
            cap=(2*r+8)//19
            assert lower>cap
            print(p,'degree',r,'minimum swap movement',lower,'cap',cap)
        else:
            assert p[1:] in [(2,),(1,1)] and n in (22,23,24)
            assert r-abs(transposition(p))>=2*(n-3)
            for m in range(3,n+1):
                f=n-m
                for t in range(m//2+1):
                    trace=f*(f-3)//2+t if p[1:]==(2,) else (f-1)*(f-2)//2-t
                    assert r-abs(trace)>=2*(n-3)+(n-15)*(m-2)
            twice=19*(n+9)+2*(n-15)*(n-1)
            assert twice>2*(2*r+8)
            print(p,'degree',r,'twice cost floor',twice,'twice budget',2*(2*r+8))
        rows.append(p)
assert len(rows)==10
