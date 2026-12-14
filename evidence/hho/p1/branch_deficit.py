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
    (3, 100, 113): (29702, 485049, 121311, 297),
    (4, 75, 80): (31666, 211666, 84444, 8333),
    (4, 81, 85): (31600, 227800, 91766, 8400),
    (5, 60, 64): (32000, 50666, 64666, 18000),
    (5, 65, 68): (31428, 31904, 73333, 18571),
    (6, 50, 53): (37546, 55705, 40674, 22453),
    (6, 54, 56): (37073, 48861, 45406, 22926),
    (7, 43, 48): (39130, 0, 32572, 30869),
    (8, 38, 42): (42857, 0, 24081, 37142),
    (9, 34, 37): (46451, 0, 18346, 43548),
    (10, 30, 34): (52727, 21454, 12545, 47272),
    (11, 28, 30): (58000, 28666, 9666, 52000),
    (12, 25, 28): (58709, 6774, 8387, 61290),
    (13, 24, 26): (60000, 4615, 7307, 70000),
    (14, 22, 24): (66086, 18260, 5217, 73913),
    (15, 20, 22): (66315, 7960, 4490, 83684),
    (16, 19, 21): (71428, 11428, 3571, 88571),
    (17, 18, 20): (69230, 6837, 3247, 100769),
    (18, 17, 18): (77407, 6888, 2814, 102592),
    (19, 16, 17): (85714, 10779, 2597, 104285),
    (20, 15, 17): (96923, 5419, 2569, 103076),
    (21, 15, 16): (108051, 14935, 2077, 101948),
    (22, 14, 15): (106097, 11951, 1829, 113902),
    (23, 14, 14): (112808, 15381, 1586, 117191),
    (24, 13, 14): (113131, 9797, 1414, 126868),
    (25, 12, 13): (112075, 9103, 1273, 137924),
    (26, 12, 13): (118194, 8961, 1264, 141805),
    (27, 12, 12): (129140, 12656, 1132, 140859),
    (28, 11, 12): (142006, 8685, 1038, 137993),
    (29, 11, 11): (150447, 11492, 895, 139552),
    (30, 10, 11): (141559, 9916, 766, 158440),
    (31, 10, 10): (152958, 12167, 692, 157041),
    (32, 10, 10): (157457, 11393, 713, 162542),
    (33, 10, 10): (165517, 12068, 689, 164482),
    (34, 10, 10): (173646, 12707, 667, 166353),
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
tensor=set()
tight=set()
for r in range(300,341):
    for h in range(2,(2*r+8)//19+1):
        assert h<=36 and r>9*h and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b:
                continue
            l=r//b
            assert h<7*b
            if l<=3+h-b:
                tight.add((r,h,b))
                budget=2*r+8
                for length in range(19,budget//h+1):
                    assert length<2*l-2
                    for d in range(2,l):
                        surcharge=l-2*d-1 if l>2*(4*d-1) else 0
                        assert (d*b+surcharge-h)*(2*l-2-length)>(budget-length*h)*(d-1)
            for q in range(2,h//b+1):
                if l%q or h%q:
                    continue
                if 19*h+2*(q-1)*(r//q-h)>2*r+8:
                    continue
                assert q==2 and l>h and h//q<2*b
                assert l//q>2*(2+h//q-b) and l//q>=5
                coarse.add((r,h,b,q))
            for D in range(1,h//b+1):
                block_counts[D]+=1
                if D>=2:
                    assert l>2*D+1+h-D*b
                    assert l>2*(4*D-1)
                    assert l>(D+1)**2
        for q in range(2,r):
            if r%q==0 and q*q<=r:
                p=r//q
                if q+p-2<=h:
                    tensor.add((r,h,q,p))
                    assert q>=11 and p+2*q-4>h and 2*r+8-18*h<r//2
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
                    assert (a==3 and 29<=s<=35) or (a==4 and s in (56,63)) or (83<=s<=170 and s>16*a)
                assert s-a>(s+1)/2
                if t==1:
                    assert h%k==0 and h>=k
                left[t,e,h].append(s)
assert square=={(324,h,18) for h in (18,19,20)}
assert 4*153+15*18>656 and 656-153-17*18==197
assert 656-2*153-16*18<162
assert 2*127-9>13*18 and 153+9-14*13//2<127
print('tight swap triples',len(tight))
print('factorwise tensor',sorted(tensor))
print('square boundary',sorted(square))
print('block counts',dict(block_counts),'remaining groupings',len(coarse))
print('initial types',total,'surviving first tests',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    print('t e h',*key,'s',*values)
cases={(e,s) for (t,e,h),values in left.items() if t==1 and e>=3 for s in values}
assert all(3<=e<=34 for e,s in cases)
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
for n in range(11,28):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        assert not 29<=r<=35
        if n>=15:
            assert r not in (56,63)
        if n>=18 and 83<=r<=170:
            assert n<=20 and p!=dual and (r-abs(transposition(p)))//2>10
            print('type',p,r,'swap minimum',(r-abs(transposition(p)))//2)
        if not 300<=r<=340:
            continue
        assert p!=dual
        if n<20:
            lower=(r-abs(transposition(p)))//2
            cap=(2*r+8)//19
            assert lower>cap
            print(p,'degree',r,'minimum swap movement',lower,'cap',cap)
        else:
            assert p[1:] in [(2,),(1,1)] and n in (26,27)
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
assert len(rows)==6
