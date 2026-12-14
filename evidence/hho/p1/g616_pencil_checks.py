"""Check diagonal weights and dimension arithmetic only. Python 3.9+."""
import ast
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "code" / "g616.py"
tree = ast.parse(source.read_text(encoding="utf-8"))
cases, = [n.value for n in tree.body if isinstance(n, ast.Assign)
          and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "cases"]
expected = {"P1": 10, "P2": 10, "P3": 9, "Q0": 10, "Q2": 10}
names = []
for k, expr in zip(cases.keys, cases.values):
    name = k.value.split()[0]
    names.append(name)
    assert isinstance(expr.op, ast.Add)
    assert expr.right.func.id == "pairs"
    swaps = {"base": 16, "base[:7]": 14}[ast.unparse(expr.right.args[0])]
    assert all(call.func.id == "D" for call in expr.left.elts)
    raw = [ast.literal_eval(call.args[1]) for call in expr.left.elts]
    s = len(raw)
    assert swaps+s == 20
    g = (swaps-10)//2
    for sign in (1, -1):
        a = [(sign*i) % 6 for i in raw]
        assert all(a) and sum(a) == 3*s and s >= g
        assert any(2*i != 6 for i in a)
        degree = 2*g-2 + sum(a)//6
        assert degree == g+3 and degree+1-g == 4
        target = 2*degree+1-g
        assert target == expected[name]
        assert target-2 == 8-(2+1-g)
    print(name, raw, "g", g, "degree", degree, "target", target, "kernel if onto", 16-target)
assert sorted(names) == sorted(expected)
for e in (1, 2, 3, 6):
    for j in range(e):
        k, l = (j-1) % e, (-j-1) % e
        assert k+l == (e-2 if j else 2*e-2)
        assert 6*(e-1-k) == e*((-6*j//e) % 6)
print("Local exponents and dimension checks passed. No geometric rank computation.")
