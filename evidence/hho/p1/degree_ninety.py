"""Standard library replay. Each cost below is excess over the least movement."""
from collections import defaultdict
from math import comb, factorial, prod


def options(k,s):
    for u in range(1,k+1):
        for d in range(min(k-1,u)+1):
            if d<u and k-d>u:
                continue
            cost=max(d*s, u*s if 2*u<=k else (k*(s-1)+1)//2)-k
            assert cost>0
            yield u,d,cost


def minimum(k,s):
    U,D=max(11,2*k),k+1
    # Shortest path on capped sums, allowing arbitrarily many active entries.
    table={(0,0):0}
    for i in range(U+1):
        for j in range(D+1):
            if (i,j) not in table:
                continue
            for u,d,cost in options(k,s):
                point=min(U,i+u),min(D,j+d)
                table[point]=min(table.get(point,10**6),table[i,j]+cost)
    return table[U,D]


def budget_replay(k,s,budget):
    # Independent orientation: maximize u for each spend and capped delta.
    D=k+1
    best=[[-1]*(D+1) for _ in range(budget+1)]
    best[0][0]=0
    for b in range(budget+1):
        for j,value in enumerate(best[b]):
            if value<0:
                continue
            for u,d,cost in options(k,s):
                if b+cost<=budget:
                    point=min(D,j+d)
                    best[b+cost][point]=max(best[b+cost][point],value+u)
    return max(row[D] for row in best)


left=defaultdict(list)
before=0
for r in range(53,90):
    for h in range(2,(2*r+8)//19+1):
        assert r>h*h and r>8*h and r>9*h-4 and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b==0:
                assert r//b>=3 and b+r//b-1>h and 2*b>h
                assert r//b>4+2*(h-b)
        for t in range(1,h+1):
            for e in range(1,h+1):
                k=t*e
                if k==1 or h%k or r%k:
                    continue
                before+=1
                s=r//k
                assert s>h
                extra=2*(t-1)*(e*s-h) if t>1 else (e+1)*(s-h)
                if 19*h+extra>2*r+8:
                    continue
                left[t,e,h].append(s)
                assert s>=11 and h//k<=2 and s-h//k>(s+1)//2
                if t==1:
                    assert e==h
print('multiple constituents',before,'after budgets',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    assert values==list(range(min(values),max(values)+1))
    print('t e h',*key,'s',min(values),max(values))
for (t,k,h),values in sorted(left.items()):
    if t!=1 or k<3:
        continue
    gaps=[]
    for s in values:
        B=2*k*s+8-19*k
        # Doubled coefficients for affine lower bounds on individual costs.
        A,C={3:(s-5,0),4:(s-4,4),5:(7,2*s-18),6:(8,2*s-20),
             7:(9,0),8:(6,0)}[k]
        assert all(2*c>=A*u+C*d for u,d,c in options(k,s))
        assert A*max(11,2*k)+C*(k+1)>2*B
        gaps.append(minimum(k,s)-B)
        assert budget_replay(k,s,B)<max(11,2*k)
    print('rank',k,'minimum excess gap',min(gaps))
    assert min(gaps)>0


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n,top),0,-1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


rows=0
for n in range(10,15):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        if not 53<=r<=89:
            continue
        assert p!=dual
        if len(p)==2:
            def fixed(j):
                return sum(comb(2,i)*comb(n-4,j-2*i) for i in range(3) if j>=2*i)
            trace=fixed(p[1])-fixed(p[1]-1)
        else:
            assert p[1:] in [(1,1),(1,1,1)]
            j=len(p)-1
            trace=sum((-1)**i*comb(2,i)*comb(n-3,j-i) for i in range(3))
        lower=(r-abs(trace))//2
        cap=2*((2*r+8)//19)
        assert lower>cap
        print(p,'degree',r,'minimum movement',lower,'cap',cap)
        rows+=1
assert rows==8
