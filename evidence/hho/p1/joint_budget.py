"""Replay the interval and the linear certificates. Standard library only."""
from collections import defaultdict
from math import comb, factorial, prod


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(top,n),0,-1):
        for tail in partitions(n-k,k):
            yield (k,)+tail


# Coefficients of 1,u,E,p, all multiplied by 100.
weights={3:(290,1350,340,10), 4:(288,428,264,112),
         5:(350,416,129,150), 6:(355,107,103,244),
         7:(411,147,61,288), 8:(433,160,43,366),
         9:(452,115,26,447), 10:(550,96,19,450)}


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
                assert 100*cost>=A+B*u+C*E+D*p
                count+=1
    gap=19*A+max(11,2*k)*B+2*(k*k-1)*C+2*s*D-100*(2*k*s+8)
    assert gap>0
    return count,gap


left=defaultdict(list)
total=0
for r in range(90,110):
    for h in range(2,(2*r+8)//19+1):
        assert h<=11 and r>9*h and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b==0:
                assert h<2*b and r//b>2+2*(h-b)
        for q in range(2,r):
            if r%q==0 and q*q<=r:
                assert q+r//q-2>h
            if q*q==r and q<=h:
                assert q==h==10 and 2*45+17*h>2*r+8
        for t in range(1,h+1):
            for e in range(1,h+1):
                k=t*e
                if k==1 or h%k or r%k:
                    continue
                total+=1
                s=r//k
                a=h//k
                assert s>a*a and s>=h
                extra=2*(t-1)*(e*s-h) if t>1 else (e+1)*(s-h)
                if 19*h+extra>2*r+8:
                    continue
                assert (s==10 and a==1) or (s>=11 and (a<=2 or 4*a*a<=s))
                assert s-a>(s+1)/2
                if t==1:
                    assert h==k
                left[t,e,h].append(s)
print('multiple constituents',total,'after first budgets',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    assert values==list(range(min(values),max(values)+1))
    print('t e h',*key,'s',min(values),max(values))
for k in weights:
    tests=[certificate(k,s) for s in left[1,k,k]]
    print('k',k,'tests',sum(n for n,g in tests),'minimum gap x100',min(g for n,g in tests))

rows=[]
for n in range(10,17):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        assert r!=10
        if not 90<=r<=109:
            continue
        assert p!=dual
        if len(p)==2:
            def fixed(j):
                return sum(comb(2,i)*comb(n-4,j-2*i) for i in range(3) if j>=2*i)
            trace=fixed(p[1])-fixed(p[1]-1)
        else:
            assert p[1:]==(1,1)
            trace=((n-5)**2-(n-1))//2
        lower=(r-abs(trace))//2
        cap=2*((2*r+8)//19)
        assert lower>cap
        rows.append(p)
        print(p,'degree',r,'minimum movement',lower,'cap',cap)
assert len(rows)==5
