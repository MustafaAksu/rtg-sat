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
weights={3:(293,1853,488,6), 4:(290,627,363,109), 5:(300,0,275,200),
         6:(366,205,152,233), 7:(400,200,100,300), 8:(421,119,75,378),
         9:(461,107,51,438), 10:(515,121,36,484), 11:(494,17,29,605),
         12:(577,54,25,622), 13:(671,95,22,628), 14:(760,120,20,640),
         15:(836,153,15,663)}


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
pairs=[]
for r in range(121,151):
    for h in range(2,(2*r+8)//19+1):
        assert h<=16 and r>9*h and 2*(r-2*h)**2>r*r
        for b in range(6,h+1):
            if r%b==0:
                assert h<3*b and r//b>2+2*(h-b)
                if 2*b<=h:
                    pairs.append((r,h,b,r//b))
                    assert r//b>2*(4+h-2*b)
                    assert r//b>14
                    if r%(2*b)==0 and h%2==0:
                        assert 4*(h//2-b)<2*b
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
                assert s>a*a and s>=10
                extra=2*(t-1)*(e*s-h) if t>1 else (e+1)*max(0,s-h)
                if 19*h+extra>2*r+8:
                    continue
                assert (s==10 and a==1) or (s>=11 and (a<=2 or 4*a*a<=s))
                assert s-a>(s+1)/2
                if t==1:
                    assert h in (k,2*k)
                left[t,e,h].append(s)
assert pairs
print('deficit two: r h b l',pairs)
print('multiple constituents',total,'after first budgets',sum(map(len,left.values())))
for key,values in sorted(left.items()):
    assert values==list(range(min(values),max(values)+1))
    print('t e h',*key,'s',min(values),max(values))
for k in weights:
    tests=[certificate(k,s) for s in left[1,k,k]]
    print('k',k,'tests',sum(n for n,g in tests),'minimum gap x100',min(g for n,g in tests))

rows=[]
for n in range(11,19):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        r=factorial(n)//hooks//(2 if p==dual else 1)
        assert r!=10
        if not 121<=r<=150:
            continue
        if p==dual:
            print(p,'degree',r,'self-conjugate: no outer extension')
            rows.append(p)
            continue
        if len(p)==2:
            def fixed(j):
                return comb(n-2,j)+(comb(n-2,j-2) if j>=2 else 0)
            trace=fixed(p[1])-fixed(p[1]-1)
        else:
            assert p[1:]==(1,1)
            trace=comb(n-2,2)-(n-2)
        assert (r-abs(trace))%2==0
        lower=(r-abs(trace))//2
        cap=(2*r+8)//19
        assert lower>cap
        rows.append(p)
        print(p,'degree',r,'minimum transposition movement',lower,'cap',cap)
assert len(rows)==5
