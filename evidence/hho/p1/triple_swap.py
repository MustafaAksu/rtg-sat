"""Replay the interval and the linear certificates. Standard library only."""
from collections import defaultdict
from math import comb, factorial, prod


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(top,n),0,-1):
        for tail in partitions(n-k,k):
            yield (k,)+tail


# Integer dual multipliers for entry count, u, E, p. Scale 1000.
weights={3:(2948,26517,6633,51),4:(3142,12000,4476,857),
         5:(3166,2944,3486,1833),6:(3600,2400,2200,2400),
         7:(3714,0,1690,3285),8:(4400,1200,1100,3600),
         9:(5000,2000,750,4000),10:(4909,309,654,5090),
         11:(5173,971,492,5826),12:(5357,483,370,6642),
         13:(5600,200,300,7400),14:(6500,729,260,7500),
         15:(7272,939,242,7727),16:(9129,1420,172,6870),
         17:(8777,1250,140,8222),18:(8777,969,140,9222),
         19:(9525,1268,113,9474)}


def certificate(k,s):
    A,B,C,D=weights[k]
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
                assert 1000*cost>=A+B*u+C*E+D*p
                count+=1
    gap=19*A+max(11,2*k)*B+2*(k*k-1)*C+2*s*D-1000*(2*k*s+8)
    assert gap>0
    return count,gap


left=defaultdict(list)
total=0
pairs=[]
for r in range(167,200):
    for h in range(2,(2*r+8)//19+1):
        assert h<=21 and r>9*h and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b:
                continue
            l=r//b
            assert h<4*b and l>3+h-b
            for q in (2,3):
                if l%q==0 and h%q==0 and h>=q*b:
                    assert l>h and l//q>=2*(2+h//q-b) and l//q>=5
            for D in range(2,h//b+1):
                assert l>2*(2*D+h-D*b)
                assert l>2*(4*D-1)
                assert 4*l>(2*D+2)**2
                if D==3:
                    pairs.append((r,h,b,l))
        for q in range(2,r):
            if r%q==0 and q*q<=r:
                assert q+r//q-2>h
            if q*q==r and q<=h:
                assert 2*(r-q)//2+17*h>2*r+8
            if 2<=q<=5:
                for j in range(3,8):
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
                assert (84<=s<=102 and a in (5,6) and t==2) or (s==10 and a==1) or (s>=11 and (a<=2 or 4*a*a<=s))
                if (a>2 and 4*a*a>s):
                    assert s>16*a and t==2
                assert s-a>(s+1)/2
                if t==1:
                    assert h%k==0 and h>=k
                left[t,e,h].append(s)
assert pairs
print('deficit three: r h b l',pairs)
print('multiple constituents',total,'after first budgets',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    assert values==list(range(min(values),max(values)+1))
    print('t e h',*key,'s',min(values),max(values))
for k in weights:
    tests=[certificate(k,s) for s in left[1,k,k]]
    print('k',k,'tests',sum(n for n,g in tests),'minimum gap x1000',min(g for n,g in tests))

rows=[]
for n in range(11,22):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        if not 167<=r<=199:
            continue
        assert p[1:] in [(2,),(1,1)] and n in (20,21)
        for m in range(2,n+1):
            f=n-m
            for t in ([1] if m==2 else range(m//2+1)):
                trace=f*(f-3)//2+t if p[1:]==(2,) else (f-1)*(f-2)//2-t
                if m==2:
                    assert (r-abs(trace))//2>=n-3
                else:
                    assert r-abs(trace)>=2*(n-6+3*(m-1))
        assert 19*(n-6)+6*(n-1)>2*r+8
        print(p,'degree',r,'cost floor',19*(n-6)+6*(n-1),'budget',2*r+8)
        rows.append(p)
assert len(rows)==4
