"""HHO P1, LOG CLAIM 00031: the anisotropic core of the nonsplit G(6,1,6) data.

For P1, P2, P3 (recorded class [2]) take the boundary stratum whose dual tree has one
non-trivalent vertex ("core face") carrying all diagonal reflections, the rest fanned.
Printed per datum:
  - w = dim Z (graph part W0), R = dim_R span of the edge forms (as in
    hho_p1_cusp_orbit_rank_claude.py, extended to polygonal faces);
  - every face with nonzero parabolic dimension  sum_s rank(1-g_s) - 2(d - dim V^{H_v});
  - the HCG section 6.24(a) local-formula value [(-1)^n prod a_i b_i] of the core datum
    (its own elements, on the complement of their common fixed space) and of the whole datum,
    with the class in Q^x/N(K^x) (sign times primes = 2 mod 3 with odd exponent);
  - the rank-1 exponent data of each line of the core and its Deligne-Mostow signature
    (sum of exponents/6 - 1, N_line - 1 - sum).
Exact Q(omega), standard library only; the arithmetic and data constructions are copied from
evidence/hho/d-witt/hho_sd005_triangle_defect_exact_claude.py via the #113 script. Run from the repo root:

    python3 -I evidence/hho/p1/hho_p1_anisotropic_core_claude.py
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

def fan(vs): return [tuple(sorted((vs[0], vs[i], vs[i + 1]))) for i in range(1, len(vs) - 1)]
def random_tri(N, rng):
    def rec(vs):
        if len(vs) < 3: return []
        if len(vs) == 3: return [tuple(sorted(vs))]
        k = rng.randrange(1, len(vs) - 1)
        return [tuple(sorted((vs[0], vs[k], vs[-1])))] + rec(vs[:k + 1]) + rec(vs[k:])
    return rec(list(range(N)))
from fractions import Fraction as Fr

def cusp_faces(gs, faces):
    Nn = len(gs); d = len(gs[0]); I = eye(d)
    P = [I]
    for g in gs: P.append(mm(P[-1], g))
    assert P[Nn] == I, 'product != 1'
    for g in gs: assert mm(g, ctr(g)) == I, 'not unitary'
    E = lambda a, b: mm(P[b], ctr(P[a]))
    sides = lambda f: [(f[t], f[(t + 1) % len(f)]) for t in range(len(f))]
    isdiag = lambda a, b: (b - a) % Nn not in (1, Nn - 1)
    diags = sorted({tuple(sorted(s)) for f in faces for s in sides(f) if isdiag(*s)})
    assert len(diags) == len(faces) - 1
    assert sum(len(f) - 2 for f in faces) == Nn - 2, 'faces do not tile the polygon'
    Eb = {e: fixed([E(*e)], d) for e in diags}
    off = {}; n = 0
    for e in diags: off[e] = n; n += len(Eb[e])
    rows = []; prof = []
    for f in faces:
        els = [E(a, b) for a, b in sides(f)]
        fixH = fixed(els, d)
        Pv = projector(fixH, d) if fixH else [[Z] * d for _ in range(d)]
        dpar = sum(rank(msub(x, I)) for x in els) - 2 * (d - len(fixH))
        if dpar: prof.append((f, dpar))
        blocks = []
        for s in sides(f):
            if not isdiag(*s): continue
            a, b = sorted(s)
            blocks.append(((a, b), 1 if any(a < x < b for x in f) else -1))
        for r_ in range(d):
            row = [Z] * n
            for e, sg in blocks:
                for c, bv in enumerate(Eb[e]):
                    v = apply(Pv, bv)[r_]
                    row[off[e] + c] = add(row[off[e] + c], v if sg > 0 else sub(Z, v))
            rows.append(row)
    Zb = kernel(rows, n) if n else []
    w = len(Zb)
    def comp(z, e):
        v = [Z] * d
        for c, bv in enumerate(Eb[e]):
            if z[off[e] + c] != Z: v = [add(x, mul(z[off[e] + c], y)) for x, y in zip(v, bv)]
        return v
    vecs = []
    for e in diags:
        cs_ = [comp(z, e) for z in Zb]
        H = [[hdot(cs_[a], cs_[b]) for b in range(w)] for a in range(w)]
        vec = []
        for a in range(w):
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
                f_ = M[i][c] / M[rk][c]; M[i] = [x - f_ * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return w, rk, prof

def kdet(M):
    n = len(M); A = [r[:] for r in M]; det = O
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c] != Z), None)
        if p is None: return Z
        if p != c: A[c], A[p] = A[p], A[c]; det = sub(Z, det)
        det = mul(det, A[c][c]); iv = inv(A[c][c])
        for i in range(c + 1, n):
            if A[i][c] != Z:
                f_ = mul(A[i][c], iv); A[i] = [sub(x, mul(f_, y)) for x, y in zip(A[i], A[c])]
    return det

def local_value(els):
    """HCG 6.24(a): (-1)^n prod a_i b_i, a_i = det(h|E_i), b_i = det((1-g_i)|E_i), E_i = im(1-g_i),
    on the complement of the common fixed space (h positive definite; product one required)."""
    d = len(els[0]); I = eye(d)
    Pr = I
    for g in els: Pr = mm(Pr, g)
    assert Pr == I
    tot = O; R_ = 0
    for g in els:
        A = msub(I, g)
        Bs = []
        for j in range(d):
            c = [A[i][j] for i in range(d)]
            if rank(Bs + [c]) > len(Bs): Bs.append(c)
        k = len(Bs); R_ += k
        if k == 0: continue
        a = kdet([[hdot(Bs[j], Bs[i]) for j in range(k)] for i in range(k)])
        X = []
        for v in (apply(A, b) for b in Bs):
            s = kernel([[Bs[j][i] for j in range(k)] + [sub(Z, v[i])] for i in range(d)], k + 1)
            assert len(s) == 1
            lam = inv(s[0][-1]); X.append([mul(lam, s[0][j]) for j in range(k)])
        b = kdet([[X[j][i] for j in range(k)] for i in range(k)])
        tot = mul(tot, mul(a, b))
    dd = d - len(fixed(els, d))
    n2 = R_ - 2 * dd
    assert n2 % 2 == 0 and tot[1] == 0
    return (-1) ** (n2 // 2) * tot[0], n2

def cls(r):
    r = Fr(r); out = -1 if r < 0 else 1
    for q in (abs(r.numerator), r.denominator):
        p = 2
        while p * p <= q:
            e = 0
            while q % p == 0: q //= p; e += 1
            if e % 2 and p % 3 == 2: out *= p
            p += 1
        if q > 1 and q % 3 == 2: out *= q
    return f'[{out}]'

def line_data(els):
    """exponents mod 6 of diagonal elements on each coordinate line (els diagonal with entries zeta6^e)"""
    out = {}
    for g in els:
        assert all(g[i][j] == Z for i in range(6) for j in range(6) if i != j), 'not diagonal'
        for i in range(6):
            e = next(e for e in range(6) if g[i][i] == mu[e])
            if e: out.setdefault(i, []).append(e)
    return {i: (es, Fr(sum(es), 6) - 1, len(es) - 1 - Fr(sum(es), 6)) for i, es in out.items()}

lines = []
CORE = {'P1': 4, 'P2': 4, 'P3': 6}          # the diagonal entries come first in g616.py
for lab, k in CORE.items():
    gs = G616[lab]; Nn = len(gs)
    face = tuple(range(k + 1))
    faces = [face] + fan([0] + list(range(k, Nn)))
    w, Rk, prof = cusp_faces(gs, faces)
    cv, cn2 = local_value(gs[:k]); gv, gn2 = local_value(gs)
    lines.append(f'{lab}: core face {face}, rest fanned from 0: w={w}, R={Rk}; faces with nonzero parabolic dim: {prof}')
    lines.append(f'    core datum (first {k} entries): dim {cn2}, local value {cv}, class {cls(cv)}; '
                 f'line exponents (exponents, sum/6 - 1, N-1-sum/6): {line_data(gs[:k])}')
    lines.append(f'    whole datum: dim {gn2}, local value {gv}, class {cls(gv)}; '
                 f'check class(core) = class(whole) x [-1]^((dim whole - dim core)/2): '
                 f'{cls(cv) == cls(gv * (-1) ** ((gn2 - cn2) // 2))}')
for lab in ['Q0', 'Q2']:
    gs = G616[lab]; gv, gn2 = local_value(gs)
    lines.append(f'{lab}: whole datum dim {gn2}, class {cls(gv)}; diagonal line exponents {line_data(gs[:4])}')
lines.append('g616.py sha256 (construction source, not imported): ' + sha('evidence/hho/code/g616.py'))
lines.append('Exact Q(omega). Graph-side and local-formula numbers only: not realization, not the LMHS itself.')
print('\n'.join(lines))
