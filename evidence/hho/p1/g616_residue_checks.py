"""Offline arithmetic checks for the P1 monomial residue note. Python 3.9+."""
import ast
from fractions import Fraction
from pathlib import Path

# Parse the frozen tuple definitions without executing the determinant engine.
source = Path(__file__).resolve().parents[1] / "code" / "g616.py"
bindings = {n.targets[0].id: n.value for n in ast.parse(source.read_text(encoding="utf-8")).body
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
base = ast.literal_eval(bindings["base"])
cases = bindings["cases"]
expected = {"P1": (16, 4, 3, 10), "P2": (16, 4, 3, 10), "P3": (14, 6, 2, 9),
            "Q0": (16, 4, 3, 10), "Q2": (16, 4, 3, 10)}
assert set(k.value.split()[0] for k in cases.keys) == set(expected) and len(cases.keys) == 5
for key, expr in zip(cases.keys, cases.values):
    name = key.value.split()[0]
    assert isinstance(expr.op, ast.Add) and expr.right.func.id == "pairs"
    arg, = expr.right.args
    if isinstance(arg, ast.Subscript):
        assert arg.value.id == "base" and ast.unparse(arg) == "base[:7]"
        edges = base[:7]
    else:
        assert arg.id == "base"
        edges = base
    seen = {0}
    for _ in range(5):
        for i, j, twist in edges:
            assert 0 <= i < j < 6
            if i in seen or j in seen:
                seen.update([i, j])
    assert len(seen) == 6
    for diag in expr.left.elts:
        assert diag.func.id == "D" and diag.args[1].value % 6
    t, s = 2 * len(edges), len(expr.left.elts)
    assert t+s == 20 and t % 2 == 0
    genus = 1 + (t-12)//2
    degree = 4*genus-4+s
    dimension = degree+1-genus
    assert (t, s, genus, dimension) == expected[name]
    assert t-degree == 4 and dimension < 16
    print(name, "t s genus degree h0 sufficient_points kernel_lower_bound",
          t, s, genus, degree, dimension, degree+1, 16-dimension)

# In z=w^2 the two local branches give (w^k+(-w)^k)/(4w^2).
for k in range(41):
    coeff = Fraction(1+(-1)**k, 4)
    if k == 0:
        assert coeff == Fraction(1, 2)
    else:
        assert not coeff or (k-2) % 2 == 0 and k >= 2
# In z=w^e the two opposite nontrivial eigendifferentials have
# minimal product exponent e-2, the pullback order of dz^2/z.
for e in (2, 3, 6):
    for a in range(1, e):
        assert (a-1)+(e-a-1) == e-2
print("Local monomial checks passed. No period ranks computed.")
