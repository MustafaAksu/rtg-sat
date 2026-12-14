"""Run python3 -I evidence/hho/p1/sixth_pair_control.py from repository root.
Exact formal control. Infinite group, no Hurwitz period rank.
"""
import contextlib
import io
import runpy
from itertools import combinations
from functools import reduce

with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("evidence/hho/p1/hho_p1_anisotropic_core_claude.py")
Z,O,W = g['Z'],g['O'],g['mu'][2]
add,sub,mul,inv,conj = [g[k] for k in ('add','sub','mul','inv','conj')]
mm,rank,eye,msub,ctr = [g[k] for k in ('mm','rank','eye','msub','ctr')]
def total(xs): return reduce(add,xs,Z)
def diag(v): return [[a if i==j else Z for j in range(len(v))] for i,a in enumerate(v)]
def trace(m): return total(m[i][i] for i in range(len(m)))
def scale(a,x): return [mul(a,y) for y in x]
def col(x): return [[v] for v in x]
def outer(x,y): return mm(col(x),ctr(col(y)))
def plus(A,B): return [[add(x,y) for x,y in zip(a,b)] for a,b in zip(A,B)]

# X has nine rows. Its image is the desired cycle coordinate subspace.
X=[]
for j,k in combinations(range(3),2):
    for phase in (O,W):
        r=[Z]*3
        r[j],r[k]=O,phase
        X.append(r)
X+=eye(3)
F=[row+[sub(Z,x) for x in t] for row,t in zip(eye(6),X[:6])]
assert rank(F)==6 and mm(F,X)==[[Z]*3 for _ in range(6)]
forms=[sum(outer(r,r),[]) for r in X]
assert rank(forms)==9
assert rank(X[::2][:3])==rank(X[6:])==3
print("kernel dimension 3, edge rank 9, disjoint bases (1,3,5) and (7,8,9)")
# Four coordinates, six fixed coordinates and nine extra fixed coordinates.
I=eye(19)
core=[[1,5,0,0],[3,1,2,0],[4,0,4,4],[4,0,0,2]]
A=[diag([g['mu'][e] for e in es]+[O]*15) for es in core]
assert all(sum(es)%6==0 for es in core) and reduce(mm,A)==I
B=[]
weights=[O]*10
for i in range(9):
    v=[O]*4+[row[i] for row in F]+[Z]*9
    p=I[10+i]
    n=g['hdot'](v,v)
    weights.append(n)
    # J v=p, J p=-v, identity on orthogonal complement.
    j=msub(I,plus(outer(p,p),outer(v,p)))
    j=plus(j,outer(scale(inv(n),[sub(a,b) for a,b in zip(p,v)]),v))
    assert mm(j,col(v))==col(p) and mm(j,col(p))==col(scale(sub(Z,O),v))
    ji=mm(j,mm(j,j))
    assert mm(j,ji)==I
    B.extend([j,ji])
G=diag(weights)
S=A+B
assert all(mm(ctr(m),mm(G,m))==G for m in S)
assert reduce(mm,S)==I and not g['fixed'](S,19)
moves=[rank(msub(I,m)) for m in S]
assert moves==[2,3,3,2]+[2]*18
print("d=19, N=22, movement",sum(moves),"formal parabolic dimension",sum(moves)-38)
t=trace(mm(A[0],B[0]))
assert t==add((16,0),inv((g['F'](5),0)))
print("trace(A1 J1) =",t[0],"so the group is infinite")
