"""HHO P1, LOG CLAIM 00035: rank-one mu_6 cores.

(1) Classification. For a rank-one character of mu_6 at four points with exponents e_s in {1..5}
    and sum 12 (Deligne-Mostow signature (sum/6 - 1, 3 - sum/6) = (1,1)), print the HCG
    section 6.24(a) local-formula value (-1)^n prod (1 - zeta6^e_s) (a_s = 1, n = 1) and its class
    in Q^x/N(K^x), K = Q(omega): sign times the primes = 2 mod 3 with odd exponent.
(2) C6 data (register row HHO-NUM-WITT-C6, chi_1 faithful). For each 4-subset with exponent sum 12
    put it in one core face (polygon vertices 0..4, closing edge trivial); the other six leaves
    are triangulated in every way (42 triangulations of the 7-gon). Print the core class and whether
    some triangulation gives w = 3 with all parabolic dimension on the core face.
    w = #internal edges with trivial product - #faces whose group is trivial (rank one, V^G = 0),
    the formula of evidence/hho/d-witt/witt_graph_c6_bruteforce_claude.py.
    For an abelian group all orderings lie in one component (register braid convention).
Exact arithmetic, standard library only. Usage: python3 -I hho_p1_rank1_cores_claude.py
"""
import itertools
from fractions import Fraction as F

def mul(x, y):                      # a + b*omega, omega^2 = -1 - omega
    a, b = x; c, d = y
    return (a * c - b * d, a * d + b * c - b * d)
ONE = (F(1), F(0))
Z6 = [ONE]
for _ in range(5): Z6.append(mul(Z6[-1], (F(1), F(1))))     # zeta6 = 1 + omega
assert mul(Z6[5], (F(1), F(1))) == ONE

def value(es):
    v = ONE
    for e in es: v = mul(v, (ONE[0] - Z6[e][0], -Z6[e][1]))
    n = (len(es) - 2) // 2
    assert v[1] == 0, v
    return (-1) ** n * v[0]
def cls(r):
    r = F(r); out = -1 if r < 0 else 1
    for q in (abs(r.numerator), r.denominator):
        p = 2
        while p * p <= q:
            e = 0
            while q % p == 0: q //= p; e += 1
            if e % 2 and p % 3 == 2: out *= p
            p += 1
        if q > 1 and q % 3 == 2: out *= q
    return out

lines = ['(1) four-point rank-one mu6 data with exponent sum 12 (signature (1,1)):']
for es in itertools.combinations_with_replacement(range(1, 6), 4):
    if sum(es) != 12: continue
    v = value(es); c = cls(v)
    conj = tuple(sorted(6 - e for e in es))
    lines.append(f'    {es}: value {v}, class [{c}], {"ANISOTROPIC" if c != -1 else "isotropic (class [-1])"}; conjugate {conj}')

def all_tris(vs):
    if len(vs) < 3: yield []; return
    if len(vs) == 3: yield [tuple(vs)]; return
    for k in range(1, len(vs) - 1):
        for L in all_tris(vs[:k + 1]):
            for R in all_tris(vs[k:]):
                yield [(vs[0], vs[k], vs[-1])] + L + R
def evaluate(ex, order, faces):
    n = len(ex); val = lambda S: sum(ex[i] for i in S) % 6
    edges = {}; triv_faces = 0; prof = []
    for f in faces:
        pts = []
        for a, b in zip(f, f[1:] + f[:1]):
            if (b - a) % n == 1: pts.append(frozenset([order[a]]))
            else:
                lo, hi = min(a, b), max(a, b)
                inside = frozenset(order[t] for t in range(lo, hi))
                pts.append(inside if not any(lo < x < hi for x in f) else frozenset(range(n)) - inside)
                key = min(inside, frozenset(range(n)) - inside, key=sorted)
                edges[key] = val(inside) == 0
        vals = [val(S) for S in pts]
        triv = all(v == 0 for v in vals); triv_faces += triv
        prof.append(sum(1 for v in vals if v) - (0 if triv else 2))
    return sum(edges.values()) - triv_faces, prof

CASES = {'C6 separator (2^5,3,4^3,5), recorded class [2]': [2] * 5 + [3] + [4] * 3 + [5],
         'C6 (3^8,1,5), recorded class [1]': [3] * 8 + [1, 5],
         'C6 (3^8,2,4), recorded class [1]': [3] * 8 + [2, 4]}
lines.append('(2) C6 data: 4-point cores with exponent sum 12, core class, and whether a stratum has w = 3 with Gr1 only on the core:')
for lab, ex in CASES.items():
    n = len(ex); assert sum(ex) % 6 == 0 and n == 10
    lines.append(f'  {lab}: whole-datum class [{cls(value(ex))}] (dim {n - 2})')
    seen = set()
    for S in itertools.combinations(range(n), 4):
        es = tuple(sorted(ex[i] for i in S))
        if sum(es) != 12 or es in seen: continue
        seen.add(es)
        order = tuple(S) + tuple(i for i in range(n) if i not in S)
        best = (False, -1)
        for tri in all_tris([0] + list(range(4, n))):
            w, prof = evaluate(ex, order, [(0, 1, 2, 3, 4)] + tri)
            best = max(best, (prof[0] == 2 and all(p == 0 for p in prof[1:]) and w == 3, w))
        lines.append(f'    core {es}: class [{cls(value(es))}]; w=3 with Gr1 only on the core: {best[0]}; max w over the 42 rest triangulations: {best[1]}')
lines.append('Exact arithmetic. Graph-side and local-formula numbers only: not realization, not the LMHS itself.')
print('\n'.join(lines))
