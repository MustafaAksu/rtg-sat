"""Exact monomial Hurwitz replay for P1 and P2. Run with python3 -I from root."""
import hashlib
from collections import deque, Counter
from pathlib import Path

source = Path('evidence/hho/code/g616.py')
assert hashlib.sha256(source.read_bytes()).hexdigest() == 'b07a560a751a3dd3871fb0397efc8dfe97776beb678160ba07f7b56f27baff7a'
base = [(0,1,1),(1,2,0),(2,3,2),(3,4,0),(4,5,1),(0,5,3),(1,3,1),(2,4,5)]
# Column j is zeta^a e_i for the pair (i,a).
I = tuple((j,0) for j in range(6))
def mul(g,h): return tuple((g[i][0],(a+g[i][1])%6) for i,a in h)
def inv(g):
    r = list(I)
    for j,(i,a) in enumerate(g): r[i]=(j,-a%6)
    return tuple(r)
def swap(i,j,a):
    r=list(I)
    r[i]=(j,-a%6)
    r[j]=(i,a%6)
    return tuple(r)
def diag(i,a):
    r=list(I)
    r[i]=(i,a)
    return tuple(r)
def support(g): return tuple(j for j,(i,a) in enumerate(g) if i!=j)
def product(gs):
    x=I
    for g in gs: x=mul(x,g)
    return x

for name,c,ex in [('P1',0,[3,1,4,4]),('P2',3,[3,2,2,5])]:
    gs=[diag(c,a) for a in ex]+[swap(*t) for t in base for _ in range(2)]
    assert product(gs)==I
    word=[]
    def braid(i):
        g,h=gs[i:i+2]
        gs[i:i+2]=[mul(mul(g,h),inv(g)),g]
        word.append(i+1)
    def exchange(i):
        # Exchange adjacent product-one blocks at block indices i,i+1.
        j=4+2*i
        for t in [j+1,j,j+2,j+1]: braid(t)
    def conjugate(target,actor):
        before=gs[:]
        ids=list(range(8))
        moves=[]
        for pos,b in enumerate([actor,target]):
            j=ids.index(b)
            while j>pos:
                exchange(j-1)
                moves.append(j-1)
                ids[j-1],ids[j]=ids[j],ids[j-1]
                j-=1
        for t in [5,6,6,5]: braid(t)
        for t in reversed(moves): exchange(t)
        g,h=before[4+2*actor],before[4+2*target]
        before[4+2*target:6+2*target]=[mul(mul(g,h),inv(g))]*2
        assert before==gs
    def steer(target,leaf):
        start=gs[4+2*target]
        todo=deque([(start,[])])
        seen={start}
        while todo:
            x,path=todo.popleft()
            if set(support(x))=={c,leaf}:
                for a in path: conjugate(target,a)
                assert gs[4+2*target]==x
                print('block',target,'actors',path,'leaf',leaf,'column phase',x[c][1])
                return
            for j,g in enumerate(gs[4::2]):
                if j==target: continue
                y=mul(mul(g,x),inv(g))
                if y not in seen:
                    seen.add(y)
                    todo.append((y,path+[j]))
        raise ValueError('unreachable')
    print(name,'centre',c)
    for i in range(c-1,-1,-1): steer(i,i)
    for i in range(c,5): steer(i,i+1)
    for i,leaf in enumerate([x for x in range(6) if x!=c][:3],5): steer(i,leaf)
    assert product(gs)==I and gs[:4]==[diag(c,a) for a in ex]
    counts=Counter()
    for x,y in zip(gs[4::2],gs[5::2]):
        assert x==y and mul(x,x)==I and c in support(x)
        counts[x[c][0]]+=1
    assert sorted(counts.values())==[1,1,2,2,2]
    print('positive braid length',len(word),'multiplicities',sorted(counts.items()))
    print('w',sum(counts.values())-len(counts),'R',sum(m>1 for m in counts.values()))
