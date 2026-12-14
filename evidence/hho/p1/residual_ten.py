"""Exact residual certificates. Run python3 -I from root with SymPy 1.14.0.
The O8 order-three words are from #131. Others are new fixed witnesses.
"""
import json
from pathlib import Path
from math import factorial, prod
from sympy.combinatorics import Permutation as P, PermutationGroup as PG


def q(x):
    return sum(bool((x>>j)&3) for j in (0,2,4,6))%2


def polar(x,y):
    return q(x)^q(y)^q(x^y)


def trans(v):
    return P([x^(v*polar(x,v)) for x in range(n)])


def rotate(i):
    return trans(4**i)*trans(2*4**i)


def alt(v,w):
    return P([x^(v*polar(x,w))^(w*polar(x,v)) for x in range(n)])


def check(name,u,words,order,orthogonal):
    conjugators=[]
    for word in words:
        g=P(n-1)
        for v in bytes.fromhex(word):
            assert 0<v<n and (not orthogonal or q(v)==1)
            g=g*trans(v)
        conjugators.append(g)
    if orthogonal:
        assert all(q(u(x))==q(x) for x in range(n))
    gens=[u]+[(~g)*u*g for g in conjugators]
    group=PG(gens)
    assert group.order()==order and all(group.contains(g) for g in conjugators)
    print(name, "element order", u.order(), "generators",len(gens),"group order",order)


sp6 = [
    ['1f0d3e3a3035023107191f10', '231d021321322e123a302c11', '373a192d3a3a2a2a09352e21', '36343d2e2025041910090733'],
    ['0717281528102c2b33190c18', '32063b31350b2d070e0d3b31', '2121283017193c0f01373c1c', '2c060301041b012a1d0f3120'],
    ['2f022335232f041030201612', '183136301429103a1c0e3829', '121411313f2607210c2f030c', '3739021103081526042d3f1c'],
]
sp8 = [
    ['01b28ae4f0a8bf8c87e3c25aeb27d3da', '463b4c7e510430df89111c41f4fe0174', 'c60d9411a097bd6863974985aa44bfe7', '4c67a11eef7ee1c7a13136b95c337585', '3d5ba4ec5144c98fabbdc701383c49b1'],
    ['4fbf33103cd8c2ed186a9b66487b10b2', 'd07e2e033be48f0222b76da8b127b13d', '615f570c6394c6ebc66499cb3c3ee798', '3b2e21eed49fffc61a8394302ef47572', '8e79f19d5f0832157acbe0428a294705'],
    ['7731e81f13ef570a6bc81b70b6ddd6f7', 'bb78a3fcd4dbec6828c81bbfa81184f5', 'cbedf1baa201a7c946871087c30d5442', '07c06127fce96dcd4b18584223f91a54', '410731350b670d1215586dedd4979f61'],
    ['66753adbf184e3426304eb39409429fc', '550e073363d2321304a9692140129cf2', '721a25e18443e34d81fc8896563e42f2', 'fcf43affab71b3ba826fca9a86ef4a8a', 'f80368c389a557073ce887458604c907'],
]
o2 = [
    ['0192cdf83bb3bc8a9c6c2b03', '93082a5cec0c8dc553935335', '374ea8f8638f0291c68b6371', '3754470c78a335b12625a8d4'],
    ['1e251787d8a2946cac408a87', '8d19851e01924b9c588ec00c', '913ee84e253bc936a804ec6c', 'ced23e4963b240d8262f2b92'],
    ['542e0c628a86fce3c03a0326', 'f11ac0408aa14d0c0c19161a', '789cd8cddc1ecfe1cb2fcef3', '891054c07262d28fa22b89c5'],
    ['cbe2e3cdce94f1dc93e4a245', '1015532fd3273d372098e863', '2f4e54036320c09c3716fc4d', '62b44a178789ce71b1f85410'],
]
o3 = [
    ['e2474b9c7851a1b801263be3', '801991272de84d2a2574874f', '3a51d245352e034e8aa32d62', 'e3682f1ecb981d981d618762'],
    ['87161e37a858a492ace1864b', '39982aece49cf280f8988746', 'f2532f4a03801d20086c518b', '02f804acd4d28ba2e3474a86'],
    ['3f1ae245c55386f198c6ce4e', '2d494003478e8f2a85588d03', 'e336fc7c0c5247dc1e3fcbb4', '0ccd3a98171bc9a4ec54d363'],
    ['c7872b52f18acaa46c3d2d78', '10396804688d85357163d43f', 'c954dcce871d46e445151ad2', '3e8a4d54c98db34546b26427'],
]

for m,certs in [(3,sp6),(4,sp8),(4,o3)]:
    n=2**(2*m)
    order=2**(m*m)*prod(4**i-1 for i in range(1,m+1))
    orth=certs is o3
    if orth:
        order=174182400
    u=P(n-1)
    for k,words in enumerate(certs):
        u=u*rotate(k)
        assert u.order()==3
        check(('O8' if orth else 'Sp'+str(2*m))+' planes '+str(k+1),u,words,order,orth)

n=256
types=set()
for u,words in zip([trans(1)*trans(4),trans(1)*trans(4)*trans(16)*trans(64),
                    alt(5,80),alt(5,80)*alt(10,160)],o2):
    assert u.order()==2
    R={x^u(x) for x in range(n)}
    types.add((len(R),not any(map(q,R))))
    check('O8 rank '+str(len(R).bit_length()-1)+' singular '+str(not any(map(q,R))),
          u,words,174182400,True)

assert types=={(size,flag) for size in (4,16) for flag in (True,False)}
root=Path('evidence/hcg/nonsplit8')
data=json.loads((root/'deliver8/all_candidate_character_data.json').read_text())
for name,rows,bound in [('3.O7(3)',{59,60},225), ('3.G2(3)',{24,25,26,27},9)]:
    t=next(t for t in data['tables'] if t['name']==name)
    assert t["dimension"]==27 and t["center"]==[0,1,2]
    if name=='3.O7(3)':
        assert t["outer_index"]==2
    assert {c['row_id'] for c in t['characters']}==rows
    for c in t['characters']:
        assert len(c['values'])==len(t['orders'])
        squares=[int(a)**2-int(a)*int(b)+int(b)**2 for i,(a,b) in enumerate(c['values'])
                 if i not in t['center']]
        assert max(squares)==bound < (27-2*5)**2
        print(t['name'],c['row_id'],'maximum noncentral squared trace',max(squares))


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n,top),0,-1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


remaining=[]
for n in range(12,16):
    for p in partitions(n,n):
        dual=tuple(sum(x>j for x in p) for j in range(p[0]))
        if p<dual or p[0]>=n-1:
            continue
        hooks=prod(row-j+dual[j]-i-1 for i,row in enumerate(p) for j in range(row))
        s=factorial(n)//hooks//(2 if p==dual else 1)
        if s<=5*n:
            remaining.append((p,s))
            vals=[]
            for j in range(1,n//3+1):
                f=n-3*j
                vals.append(f*(f-3)//2 if p[1]==2 else (f-1)*(f-2)//2)
            print(p,s,'max abs trace',max(map(abs,vals)))
            assert max(map(abs,vals))<s-20
assert remaining==[((10,2),54),((10,1,1),55),((11,2),65)]
for a,lo,hi in [(10,53,72),(5,27,36)]:
    for s in range(lo,hi+1):
        assert s>5*a
        for p in range(2,s+1):
            if any(s==p**i for i in range(1,8)):
                assert p*(s-2*(a-1))**2>s*s
print('prime-power bounds passed')
