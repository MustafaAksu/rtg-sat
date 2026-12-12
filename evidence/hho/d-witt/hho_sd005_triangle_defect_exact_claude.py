"""HHO receiver check of LIT SD-005 (pipes/HHO/20261204-LIT-witt-constancy-triangle-defect.md).

Exact Q(omega) triangle defects and planar-triangulation extrema for the eight
recorded fixed markings: W5, W6, W7 (HCG certificates) and G(6,1,6) P1-P3, Q0, Q2
(constructions as in evidence/hho/code/g616.py). Standard library only; no LIT
or earlier HHO engine is imported. Run from the repository root:

    python3 -I evidence/hho/d-witt/hho_sd005_triangle_defect_exact_claude.py

Definitions (public offer): P_i = g_1...g_i (P_0 = P_N = I); r_ij = rank(P_i - P_j);
h_ijk = rank of [P_i - P_j ; P_i - P_k]; delta_ijk = r_ij + r_jk + r_ik - 2 h_ijk;
w(T) = (1/2) sum_j rank(g_j - I) - d + dim V^G - (1/2) sum_{triangles of T} delta.
This is the combinatorial graph number of register B.8 only; nothing about
realization, LMHS, isotropy or (D).
"""
import json, itertools, hashlib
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

def analyse(gs):
    N = len(gs); d = len(gs[0]); I = eye(d)
    P = [I]
    for g in gs: P.append(mm(P[-1], g))
    assert P[N] == I, 'product != 1'
    P = P[:N]
    dVG = d - rank([row for g in gs for row in msub(g, I)])
    sumc = sum(rank(msub(g, I)) for g in gs)
    Dif = {(i, j): msub(P[i], P[j]) for i in range(N) for j in range(i + 1, N)}
    r = {k: rank(v) for k, v in Dif.items()}
    delta = {(i, j, k): r[(i, j)] + r[(j, k)] + r[(i, k)] - 2 * rank(Dif[(i, j)] + Dif[(i, k)])
             for i, j, k in itertools.combinations(range(N), 3)}
    @lru_cache(None)
    def ext(i, j):
        if j == i + 1: return (0, 0)
        c = [(ext(i, k)[0] + ext(k, j)[0] + delta[(i, k, j)],
              ext(i, k)[1] + ext(k, j)[1] + delta[(i, k, j)]) for k in range(i + 1, j)]
        return (min(x for x, _ in c), max(y for _, y in c))
    mn, mx = ext(0, N - 1)
    hist = {}
    for v in delta.values(): hist[v] = hist.get(v, 0) + 1
    w0 = F(sumc, 2) - d + dVG
    return (N, d, dVG, sumc, dict(sorted(hist.items())), min(delta.values()), mn, mx,
            w0 - F(mx, 2), w0 - F(mn, 2))

def fmt(name, res, extra=''):
    N, d, dVG, sumc, hist, neg, mn, mx, wmin, wmax = res
    return (f'{name}: N={N} d={d} dimV^G={dVG} sum rank(g-I)={sumc} product=I PASS; '
            f'triangles={sum(hist.values())} delta histogram={hist} min delta={neg}; '
            f'planar sum-delta min/max={mn}/{mx}; planar w min/max={wmin}/{wmax}{extra}')

lines = []
for lab, name in [('W5', 'g34_cert_tuple5_balanced'), ('W6', 'g34_cert_W6_comb'), ('W7', 'g34_cert_W7_comb')]:
    p = f'evidence/hcg/g34/{name}.json'
    gs, roots = load_W(p)
    trip = sum(1 for a, b, c in itertools.combinations(roots, 3) if rank([a, b, c]) == 3)
    lines.append(fmt(lab, analyse(gs),
                     f'; root rank={rank(roots)}; independent root triples={trip}/120; input sha256={sha(p)}'))
for lab, gs in G616.items():
    lines.append(fmt(lab, analyse(gs)))
lines.append('g616.py sha256 (construction source, not imported): ' + sha('evidence/hho/code/g616.py'))
lines.append('Exact Q(omega) arithmetic; combinatorial w(T) only; not realization, LMHS, isotropy or (D).')
print('\n'.join(lines))
