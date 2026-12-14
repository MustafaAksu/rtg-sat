"""Exact scalar incidence checks for both core fans. Run from repository root."""
import contextlib
import io
import runpy
from itertools import combinations

with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("evidence/hho/p1/hho_p1_anisotropic_core_claude.py")
zero, mm, ctr, dot, fixed = (g[k] for k in ("Z", "mm", "ctr", "hdot", "fixed"))


def audit(label, k, shift):
    gs = g["G616"][label]
    vertices = [0] + list(range(k, len(gs)))
    faces = [tuple(range(k+1))] + g["fan"](vertices[shift:] + vertices[:shift])
    w, R, profile = g["cusp_faces"](gs, faces)
    assert profile == [(faces[0], 2)]
    prefix = [g["eye"](6)]
    for s in gs:
        prefix.append(mm(prefix[-1], s))

    def element(a, b):
        return mm(prefix[b], ctr(prefix[a]))

    def sides(f):
        return list(zip(f, f[1:] + f[:1]))

    def basis(matrices):
        B = fixed(matrices, 6)
        for x, y in combinations(B, 2):
            assert all(a == zero or b == zero for a, b in zip(x, y))
        return B

    edges = sorted({tuple(sorted((a, b))) for f in faces for a, b in sides(f)
                    if abs(a-b) not in (1, len(gs)-1)})
    cols = [(e, x) for e in edges for x in basis([element(*e)])]
    rows = []
    for f in faces:
        signs = {tuple(sorted((a, b))): (1 if b < a else -1) for a, b in sides(f)}
        for v in basis([element(*s) for s in sides(f)]):
            row = []
            for e, x in cols:
                z = dot(x, v) if e in signs else zero
                row.append(g["sub"](zero, z) if signs.get(e) == -1 else z)
            rows.append(row)
    cycles = g["kernel"](rows, len(cols))
    assert len(cycles) == w == 3
    live = [i for i in range(len(cols)) if any(y[i] != zero for y in cycles)]
    degrees = [sum(row[i] != zero for row in rows) for i in live]
    assert max(degrees) <= 2
    missing = sum(2-d for d in degrees)
    components = {i: i for i in live}
    h = b = 0
    for row in rows:
        nz = [i for i in live if row[i] != zero]
        assert len(nz) != 1
        if len(nz) == 2:
            b += 1
            u, v = (components[i] for i in nz)
            components = {i: (u if t == v else t) for i, t in components.items()}
        h += len(nz) >= 3
    n, c = len(live), len(set(components.values()))
    assert b >= n-c and w >= c-h and R <= c and c+missing <= 3*w
    print(label, vertices[shift], "n b c h missing R", n, b, c, h, missing, R,
          "R+missing", R+missing)


for name, k in [('P1', 4), ('P2', 4), ('P3', 6)]:
    for centre in (0, 1):
        audit(name, k, centre)
