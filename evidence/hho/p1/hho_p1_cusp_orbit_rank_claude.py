"""HHO P1, primitive side (LOG 00022): nilpotent-orbit rank at planar-tree cusps.

For a planar trivalent tree T on the recorded marking (a triangulation of the N-gon),
build the sigma-part of the cycle space of the dual graph of the admissible cover,
    Z = { (y_e) in (+)_e V^{I_e} : for every vertex v, sum_{e at v} +-P_v y_e = 0 },
with I_e = <E_e>, E_ab = P_b P_a^{-1}, P_v the h-orthogonal projection onto V^{H_v},
H_v = <E_ij, E_jk> for the triangle (i,j,k). dim Z = w(T).
Each internal edge e gives the Hermitian form H_e(y, y') = h(y_e, y'_e) on Z (the
Picard-Lefschetz logarithm N_e, up to a positive factor). The script prints
    w = dim Z  and  R(T) = dim_R span{H_e}  (= dim_C span{N_e}).
At a cusp with w = 4 and R(T) = 16 the nilpotent orbit has rank 16 (record, section 2).

Exact Q(omega) arithmetic, standard library only; no LIT, HCG or earlier HHO engine is
imported (the arithmetic and data constructions are copied from
evidence/hho/d-witt/hho_sd005_triangle_defect_exact_claude.py). Run from the repo root:

    python3 -I evidence/hho/p1/hho_p1_cusp_orbit_rank_claude.py
"""
import json, itertools, hashlib, random
from fractions import Fraction as F
from functools import lru_cache

Z = (F(0), F(0)); O = (F(1), F(0))           # a + b*omega, omega^2 = -1 - omega
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def mul(x, y):
    a, b = x; c, d = y
    return (a * c - b * d, a * d + b * c - b * d)
def conj(x): a, b = x; return (a - b, -b)
def inv(x):
    a, b = x; n = a * a - a * b + b * b; c = conj(x); return (c[0] / n, c[1] / n)
def kpow(x, e):
    r = O
    for _ in range(e): r = mul(r, x)
    return r
def eye(n): return [[O if i == j else Z for j in range(n)] for i in range(n)]
def mm(A, B):
    R = [[Z] * len(B[0]) for _ in range(len(A))]
    for i, row in enumerate(A):
        for t, a in enumerate(row):
            if a == Z: continue
            for j, b in enumerate(B[t]):
                if b != Z: R[i][j] = add(R[i][j], mul(a, b))
    return R
def msub(A, B): return [[sub(a, b) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]
def rank(rows):
    M = [r[:] for r in rows]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != Z), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = inv(M[r][c]); M[r] = [mul(iv, v) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != Z:
                f = M[i][c]; M[i] = [sub(v, mul(f, w)) for v, w in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def refl(v):                                   # x -> x - 2 h(x,v)/h(v,v) v
    hvv = Z
    for x in v: hvv = add(hvv, mul(x, conj(x)))
    c = mul((F(2), F(0)), inv(hvv))
    return [[sub(O if i == j else Z, mul(c, mul(v[i], conj(v[j])))) for j in range(len(v))]
            for i in range(len(v))]
def load_W(path):
    d = json.load(open(path))
    assert d['tuple'].startswith('(s1,s1,...,s10,s10)'), d['tuple']
    roots = [[(F(a), F(b)) for a, b in r] for r in d['roots']]
    return [m for v in roots for m in (refl(v), refl(v))], roots

z6 = (F(1), F(1)); mu = [kpow(z6, e) for e in range(6)]    # zeta6 = 1 + omega
def D(i, e): M = eye(6); M[i][i] = mu[e]; return M
def T(i, j, a):
    M = eye(6); M[i][i] = Z; M[j][j] = Z; M[i][j] = mu[a % 6]; M[j][i] = mu[(-a) % 6]; return M
def pairs(spec): return [m for (i, j, a) in spec for m in (T(i, j, a), T(i, j, a))]
bs = [(0,1,1),(1,2,0),(2,3,2),(3,4,0),(4,5,1),(0,5,3),(1,3,1),(2,4,5)]
G616 = {'P1': [D(0,3),D(0,1),D(0,4),D(0,4)] + pairs(bs),
        'P2': [D(3,3),D(3,2),D(3,2),D(3,5)] + pairs(bs),
        'P3': [D(0,3),D(1,3),D(1,3),D(0,1),D(0,4),D(0,4)] + pairs(bs[:7]),
        'Q0': [D(0,1),D(0,5),D(2,1),D(2,5)] + pairs(bs),
        'Q2': [D(0,3),D(0,3),D(4,1),D(4,5)] + pairs(bs)}


def kernel(M, ncols):
    """basis of {x : M x = 0} over Q(omega)"""
    A = [r[:] for r in M]; piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(A)) if A[i][c] != Z), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; iv = inv(A[r][c]); A[r] = [mul(iv, v) for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != Z:
                f = A[i][c]; A[i] = [sub(v, mul(f, w)) for v, w in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == len(A): break
    basis = []
    for fc in (c for c in range(ncols) if c not in piv):
        x = [Z] * ncols; x[fc] = O
        for i, pc in enumerate(piv): x[pc] = sub(Z, A[i][fc])
        basis.append(x)
    return basis
def hdot(x, y):
    s = Z
    for a, b in zip(x, y): s = add(s, mul(a, conj(b)))
    return s
def ctr(A): return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def fixed(gens, d): return kernel([row for g in gens for row in msub(g, eye(d))], d)
def projector(B, d):
    """h-orthogonal projection onto span(B), h the standard form (the data are unitary for it)"""
    k = len(B)
    A = [[hdot(B[j], B[i]) for j in range(k)] + [O if i == j else Z for j in range(k)] for i in range(k)]
    for c in range(k):
        p = next(i for i in range(c, k) if A[i][c] != Z); A[c], A[p] = A[p], A[c]
        iv = inv(A[c][c]); A[c] = [mul(iv, v) for v in A[c]]
        for i in range(k):
            if i != c and A[i][c] != Z:
                f = A[i][c]; A[i] = [sub(v, mul(f, w)) for v, w in zip(A[i], A[c])]
    Gi = [row[k:] for row in A]
    P = [[Z] * d for _ in range(d)]
    for j in range(k):
        for i in range(k):
            for a in range(d):
                t = mul(B[j][a], Gi[j][i])
                if t != Z:
                    for b in range(d): P[a][b] = add(P[a][b], mul(t, conj(B[i][b])))
    return P
def apply(A, x):
    out = []
    for row in A:
        s = Z
        for a, b in zip(row, x): s = add(s, mul(a, b))
        out.append(s)
    return out

def cusp(gs, tris):
    N = len(gs); d = len(gs[0]); I = eye(d)
    P = [I]
    for g in gs: P.append(mm(P[-1], g))
    assert P[N] == I, 'product != 1'
    for g in gs: assert mm(g, ctr(g)) == I, 'not unitary for the standard form'
    E = lambda a, b: mm(P[b], ctr(P[a]))
    diags = sorted({(a, b) for t in tris for a, b in itertools.combinations(t, 2) if (b - a) % N not in (1, N - 1)})
    assert len(tris) == N - 2 and len(diags) == N - 3
    Eb = {e: fixed([E(*e)], d) for e in diags}
    off = {}; n = 0
    for e in diags: off[e] = n; n += len(Eb[e])
    rows = []
    for (i, j, k) in tris:
        Pv = projector(fixed([E(i, j), E(j, k)], d), d)
        blocks = [((a, b), 1 if a < [x for x in (i, j, k) if x not in (a, b)][0] < b else -1)
                  for a, b in itertools.combinations((i, j, k), 2) if (a, b) in off]
        for r_ in range(d):
            row = [Z] * n
            for e, sg in blocks:
                for c, bv in enumerate(Eb[e]):
                    v = apply(Pv, bv)[r_]
                    row[off[e] + c] = add(row[off[e] + c], v if sg > 0 else sub(Z, v))
            rows.append(row)
    Zb = kernel(rows, n); w = len(Zb)
    def comp(z, e):
        v = [Z] * d
        for c, bv in enumerate(Eb[e]):
            if z[off[e] + c] != Z: v = [add(x, mul(z[off[e] + c], y)) for x, y in zip(v, bv)]
        return v
    vecs = []
    for e in diags:
        cs = [comp(z, e) for z in Zb]
        H = [[hdot(cs[a], cs[b]) for b in range(w)] for a in range(w)]
        vec = []
        for a in range(w):
            assert H[a][a][1] == 0 and H[a][a][0] >= 0
            vec.append(H[a][a][0])
            for b in range(a + 1, w): vec.extend(H[a][b])
        vecs.append(vec)
    M = [r[:] for r in vecs]; rk = 0
    for c in range(len(M[0]) if M and M[0] else 0):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return w, rk

def fan(vs): return [tuple(sorted((vs[0], vs[i], vs[i + 1]))) for i in range(1, len(vs) - 1)]
def random_tri(N, rng):
    def rec(vs):
        if len(vs) < 3: return []
        if len(vs) == 3: return [tuple(sorted(vs))]
        k = rng.randrange(1, len(vs) - 1)
        return [tuple(sorted((vs[0], vs[k], vs[-1])))] + rec(vs[:k + 1]) + rec(vs[k:])
    return rec(list(range(N)))

N = 20
ears = [tuple(sorted((2 * k, 2 * k + 1, (2 * k + 2) % N))) for k in range(10)]
CHERRY_FAN = ears + fan(list(range(0, N, 2)))
W5_TREE = [(0, 1, 2), (0, 2, 8), (0, 8, 18), (0, 18, 19), (2, 3, 4), (2, 4, 6), (2, 6, 8), (4, 5, 6),
           (6, 7, 8), (8, 9, 10), (8, 10, 18), (10, 11, 12), (10, 12, 14), (10, 14, 16), (10, 16, 18),
           (12, 13, 14), (14, 15, 16), (16, 17, 18)]
lines = []
for lab, name, T in [('W5', 'g34_cert_tuple5_balanced', W5_TREE), ('W6', 'g34_cert_W6_comb', CHERRY_FAN),
                     ('W7', 'g34_cert_W7_comb', CHERRY_FAN)]:
    p = f'evidence/hcg/g34/{name}.json'
    gs = load_W(p)[0]
    lines.append(f'{lab}: certificate tree {cusp(gs, T)}; cherry+fan {cusp(gs, CHERRY_FAN)}; '
                 f'fan {cusp(gs, fan(list(range(N))))}   (w, R(T)); input sha256={sha(p)}')
rng = random.Random(20261214)
for lab, gs in G616.items():
    n = len(gs); vals = [cusp(gs, fan(list(range(n))))]
    if n == 20: vals.append(cusp(gs, CHERRY_FAN))
    vals += [cusp(gs, random_tri(n, rng)) for _ in range(25)]
    lines.append(f'{lab}: w={sorted({v[0] for v in vals})}; max R(T) over {len(vals)} trees = {max(v[1] for v in vals)}')
lines.append('g616.py sha256 (construction source, not imported): ' + sha('evidence/hho/code/g616.py'))
lines.append('Exact Q(omega). Graph-side numbers only: not realization, not the LMHS itself, not (D) without the record\'s hypotheses.')
print('\n'.join(lines))
