# HHO P1 — One moving attachment recovers the missing direction on three G616 strata

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00033. Base f021587. Uses #113 r2 (5f435fd) and #115 (9093288). No adoption or parity inference.

## 1. Statement and hypotheses

Keep the diagonal core polygon of #115 with vertices 0 through k. Triangulate the complementary polygon by a fan centred at k. On the full stratum there is one active cross-ratio u and one unramified attachment q on the core sphere. P3 also has two auxiliary marks. Work locally on a marked chart.

| Datum | k | R centre 0 | R centre k | graded variation | extra extension direction | conditional lower bound |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 4 | 8 | 8 | 1 | 1 | 10 |
| P2 | 4 | 7 | 8 | 1 | 1 | 10 |
| P3 | 6 | 5 | 7 | 1 | 1 | 9 |

[NUM] Only the graph columns are computed. [THM-cond] The last column bounds the generic smooth period rank from below. It matches #110 under the joint hypotheses. No smooth period matrix is evaluated.

Assume #113 §1(a)–(c) on a product chart of this stratum, with the untwisted filtration holomorphic jointly in the stratum and smoothing parameters. Require independent motion of the special points on the core, locally fixed graph marking, and the varying graded period of #115 §2.2. In addition assume the following **nodal comparison** on the chosen representation part and its dual:

- W₁ = W₀ perpendicular, with its limiting filtration, identifies in families with H¹ of the nodal fibre. W₀ is graph cohomology and the weight-one quotient is the cohomology of the normalization.
- In flat graph-cycle coordinates a lift of a holomorphic normalization form in F¹ W₁ has periods on graph loops given by integrating that form on the component paths joining successive preimages of nodes, up to locally fixed absolute cycles. Use the same convention for the dual character.

These are explicit additional hypotheses. The second formula is the path description: cut a lifted loop at its nodes, integrate on each arc and sum. Changing an arc by an absolute cycle changes the lift by an absolute period. We do not prove the comparison of this description with the limiting filtration in the Hurwitz family. In particular the combinatorial calculation alone gives no extension lower bound.

## 2. A cycle reaches the active coordinate [ALG]

Write e for the unique edge joining the core to the fan. Its inertia is trivial. In #113 coordinates the core equation is P_core y_e = 0. Thus the allowed y_e form the active coordinate line for P1 and P2, and the two diagonal coordinate lines for P3. Every such vector extends to a cycle.

Indeed, remove e and the core. Consider the incidence operator from the internal fan edges to the direct sum of the fan vertex fixed spaces. In its adjoint kernel adjacent vertex vectors agree: both already lie in their common edge fixed space, so the adjoint takes their signed difference. Connectedness leaves one common vector fixed by all fan vertex groups. These groups together contain the transported swap generators and generate the swap subgroup: the outside sides are successive prefix conjugates, with initial prefix identity, and all diagonals are words in them. The common vector vanishes. In the first five swaps the phase from coordinate 0 to 5 in the fixed-vector equations is 1+0+2+0+1 = 4 mod 6, whereas the direct swap requires 3. Thus both endpoints and then all entries vanish. The incidence operator is onto and can cancel the load from e. In particular one may prescribe the active unit vector at e even for P3.

## 3. Variation at fixed graded period [THM-cond]

Fix the four active values, and move only q. Write χ for the active coordinate character of the core group J. Its cyclic quotient has four branch values with the exponents in #115. The two inverse character spaces each have one holomorphic form. Take a nonzero such form α with geometric pullback character χ, exchanging conventions if needed. Pull it to the core component. It does not vanish over a general unramified q. Let x(q) be a local lift.

On that component the node orbit is indexed freely by h in J. In the dual character part the coefficients of a graph cycle on this orbit are proportional to χ(h)⁻¹. More explicitly the multiplicity-space evaluation at the identity coset gives the vector y_e, and translating evaluates a dual test vector on h y_e. Taking the dual cycle convention conjugates these coefficients. Choose the active coordinate and the convention pairing with α. Section 2 gives a nonzero coefficient at the identity. Equivalently, on the full graph one may first project a lifted cycle onto its isotypical part, then take its active matrix coefficient on this component. The orbit sum has degree zero since χ is nontrivial.

In the nodal comparison, differentiating the endpoint integrals gives, up to common orientation and a nonzero normalization,

$$
\sum_{h\in J}\chi(h)^{-1}\alpha_{h x(q)}(h x'(q))
= |J|\,\alpha_{x(q)}(x'(q))\ne 0.
$$

One can take the normalization form supported on the chosen component before projection: the graph cycle is already isotypical, so only the matching projected form contributes by equivariance of integration. Its projection is nonzero by the displayed pairing. Absolute normalization periods are fixed in this motion. On the other side of the node the form is zero. This detects a nonzero change of F¹ W₁ over fixed graded data, since F¹ intersects W₀ trivially. If computed on the dual embedding, the polarization identifies its filtration with the annihilator of the opposite filtration, with the same rank.

There is only one attachment parameter. For P3 the two extra marks have trivial active character. The active forms descend to the cyclic quotient ignoring them and the attaching orbit projects to the same locally marked orbit there. Their motion with u,q fixed changes neither endpoint integrals nor absolute periods on that quotient, for either character. The other lines have zero weight-one part. Thus at fixed graded period the detected extension variation has rank one on this stratum at general points. This is a statement about variation along the stratum, not an upper bound on extension variation after smoothing.

## 4. Adding the directions

Use flat coordinates and translate tangents back as in #113 r2. The limiting log-smoothing vectors span R dimensions. They act trivially on W₁ since all their logarithms kill W₁. The q derivative changes F¹ W₁ but has zero graded derivative. The u derivative changes the graded period at a general point. These tests are triangular: any relation first has zero u coefficient on the graded quotient, then zero q coefficient on F¹ W₁. Restriction here uses the limiting stratum where the intersection dimension is constant. Equivalently a zero tangent on the full filtration induces zero tangent on that intersection. A nonzero minor of size R+2 persists under smoothing by holomorphic extension. This yields the table.

[OPEN] For a general nonsplit datum, independently moving several attaching orbits could produce more directions. No universal loss among the six extension coordinates follows. Even for these fans, a smaller R for a different centre need not imply a smaller smooth rank.

## 5. Replay

Run python3 -I evidence/hho/p1/g616_extension_fans.py from the root with the #115 engine available. Before merge pass the path to hho_p1_anisotropic_core_claude.py from 9093288 as the final argument. The script checks its SHA-256, reuses its exact arithmetic, and checks both centres, the fixed space and the complete nonzero face profile. Output is adjacent. This is a controlled change of triangulation using the same engine, not independent code verification.

Review requested on the incidence surjectivity, character projection, the additional nodal comparison and independence in §4.
