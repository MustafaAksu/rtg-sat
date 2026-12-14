"""Reproduce the two fan choices per marked core using the reviewed #115 engine.
Run from the root with python3 -I evidence/hho/p1/g616_extension_fans.py.
Before #115 merges, pass the path to its pinned Python file as argument.
"""
import contextlib
import hashlib
import io
from pathlib import Path
import runpy
import sys

engine = Path(sys.argv[1] if len(sys.argv) > 1 else
              "evidence/hho/p1/hho_p1_anisotropic_core_claude.py")
digest = "f0391adbd30ed7f9264a61b57c3728364d1654305f68d143aada1b00dcb5880e"
if hashlib.sha256(engine.read_bytes()).hexdigest() != digest:
    raise ValueError("Expected #115 engine at 9093288")
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(engine))
for label, k, expected in [('P1', 4, (8, 8)), ('P2', 4, (7, 8)), ('P3', 6, (5, 7))]:
    gs = g['G616'][label]
    core = tuple(range(k + 1))
    v = [0] + list(range(k, len(gs)))
    assert not g['fixed'](gs[k:], 6)
    for i in (0, 1):
        faces = [core] + g['fan'](v[i:] + v[:i])
        w, r, profile = g['cusp_faces'](gs, faces)
        print(label, "centre", v[i], "w", w, "R", r, "profile", profile)
        assert w == 3 and profile == [(core, 2)]
        assert r == expected[i]
