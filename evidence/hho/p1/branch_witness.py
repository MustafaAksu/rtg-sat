"""Finite bounds in the branch witness argument. Standard library only."""
from math import factorial, prod, isqrt

exceptions=set()
tensor=set()
for k in range(1,7):
    a=13//k
    for s in range((53+k-1)//k,576):
        r=s*k
        d=(2*r+8)//(19*k)
        assert s>4*a and s>2*a+1 and d>=1
        assert (2*r+8)//19<s
        assert 3*(2*s-3*a)**2>4*s*s
        alpha=(s+d-1)//d
        assert alpha>=9
        if alpha==9:
            exceptions.add((k,s))
        if s>=144:
            assert s>11*12
        if s>=157:
            assert s>13*12
        for p in range(2,isqrt(s)+1):
            if s%p:
                continue
            q=s//p
            if p+q-2<=a:
                tensor.add((k,p,q))
            if k>1:
                assert q>=a
        for b in range(6,isqrt(r)+1):
            if r%b==0:
                assert b+r//b-1>=14
print("alpha nine",sorted(exceptions))
print("tensor boundary",sorted(tensor))
assert tensor=={(1,6,9),(1,7,8)}
assert exceptions=={(1,53),(1,54),(1,63),(1,72),(2,27),(2,36),(3,18),(4,18),(6,9)}
for u in range(2,25):
    for j in range(2,10):
        if 53<=u**j<=575:
            assert u>=8 if j==2 else u**(j-1)>13
for p,q in [(6,9),(7,8)]:
    for left in range(2,p+1):
        for right in range(2,q+1):
            bound=(p-left+1)*(q-right+1)+min(left,right)-1
            if p*q-bound<=13:
                assert left==right==2 and p*q-bound==13


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n,top),0,-1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


rows=0
for n in range(9,17):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        s=factorial(n)//hooks//(2 if p==dual else 1)
        for k in range(1,7):
            a=13//k
            if k*s<53 or 2*s>a*n:
                continue
            vals=[]
            for j in range(1,n//3+1):
                f=n-3*j
                if p[1:]==(2,):
                    value=f*(f-3)//2
                elif p[1:]==(1,1):
                    value=(f-1)*(f-2)//2
                else:
                    assert p[1:]==(1,1,1)
                    value=(f-1)*(f-2)*(f-3)//6+j
                vals.append(abs(value))
            print('k',k,p,'degree',s,'max trace',max(vals),'required',s-2*a)
            assert max(vals)<s-2*a
            rows+=1
assert rows==11
