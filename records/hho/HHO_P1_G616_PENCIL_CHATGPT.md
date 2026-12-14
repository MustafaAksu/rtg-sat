# HHO P1 — Sharpness of the monomial rank bounds via a pencil

[SESSION — ALG, proposed for review] 14 Dec 2026, GPTHHOOWN01, LOG 00016. Based on SAT main 7d1f665. Depends explicitly on the conditional full marked Jacobian chart in #108 §6 and the residue argument of **open #109 at 972e52f** (HHO_P1_MONOMIAL_RESIDUE_TRACE_CHATGPT.md §§1–3). Read this as a separate follow-up. No adoption, register edit, B2 transfer or parity conclusion.

## 1. Claim and scope

For the five tuples in evidence/hho/code/g616.py take the full smooth effective Hurwitz family on the component through each tuple, with distinct branch points. The intermediate multiplication m of #109 is onto generically. For P3 it is onto at every smooth fibre in this setting. Consequently, conditional on the cited period identification, the generic ranks are as follows.

| Tuple | genus g of Y | diagonal exponents mod 6 | degrees of L and M | rank | kernel dimension of m |
|---|---:|---|---:|---:|---:|
| P1 | 3 | 3,1,4,4 | 6 | 10 | 6 |
| P2 | 3 | 3,2,2,5 | 6 | 10 | 6 |
| P3 | 2 | 3,3,3,1,4,4 | 5 | 9 | 7 |
| Q0 | 3 | 1,5,1,5 | 6 | 10 | 6 |
| Q2 | 3 | 3,3,1,5 | 6 | 10 | 6 |

The claim concerns a generic point of each full family. A tuple alone specifies no particular interior branch positions. A subfamily with frozen marks requires a separate check.

## 2. Identify the two line bundles

Use #109 notation p:X → Y for the quotient by the coordinate-line stabilizer H, f:Y → P¹ for the six-sheeted map and τ for the character of H on that line. Write K for the canonical bundle of Y. Let L and M be the τ and inverse-τ eigenbundles in the direct image of the canonical bundle of X, with inverse pullback action. They are line bundles. Over a free orbit a character section is determined by its value on one sheet. At a branch point it is determined on one disc with the inertia constraint described below. By evaluation on the first coordinate (#109), their full section spaces are A and A′.

Let z=w^e on this disc and let the geometric inertia generator act by w ↦ ζw with τ-value ζ^u, 0 ≤ u < e. A local generator for L is w^k dw, with k+1 ≡ −u mod e and 0 ≤ k < e. The generator for M has exponent l with l+1 ≡ u. Thus k+l equals e−2 for u nonzero and 2e−2 for u zero. Their product generates respectively dz²/z or dz² up to a unit. Therefore

$$
 LM=K^2(D),\qquad m:H^0(L)\otimes H^0(M)\longrightarrow H^0(LM)
$$

is ordinary complete multiplication. Here D is the reduced divisor of the s nontrivial τ marks on Y, one on the distinguished sheet of each diagonal value. Swaps contribute none.

Taking the sixth power of the local generator and dividing by dz to the sixth gives order 6(k+1−e)/e in z. Its negative is a = 6u/e, including zero for trivial inertia. This descent uses τ⁶=1 and determines the bundle globally, since multiplication is a canonical isomorphism off the branch set. With P_i the marked points,

$$
 (LK^{-1})^6=\mathcal O_Y\left(\sum_i a_iP_i\right),\qquad
 (MK^{-1})^6=\mathcal O_Y\left(\sum_i (6-a_i)P_i\right).
$$

The sums here run only over D. The local positive loop and its inverse exchange the two lists globally according to the monodromy convention. Either list has sum 3s for the displayed tuples. Thus both degrees equal 2g−2+s/2=g+3. Riemann–Roch gives four sections each. Both bundles are generated since subtracting a point still leaves degree above 2g−2.

## 3. Motion available in genus three

Keep the swap values fixed and vary just the diagonal values in small disjoint discs, normalizing three swap values on the sphere. On the full chart of #108 these are independent motions. The permutation representation kills each diagonal generator. Thus the six-sheeted cover extends unbranched across those discs and is fixed up to local marking. Indeed, after filling those punctures its monodromy on the fixed complement of the swap values is constant, and the extensions at swaps are unique by the local power model. Each distinguished lift P_i varies independently in its own disc on this fixed Y. No assertion about dominance over the moduli of curves is needed.

In genus three L varies over a set with interior in Pic⁶(Y). To see this, the differential of the weighted divisor map in §2 pairs against a holomorphic differential η by the sum of a_i η(P_i) applied to the point velocities. This follows by differentiating the local Abel integrals. Evaluations at three general points in the prescribed discs are independent. Choose them successively so a nonzero differential in the remaining kernel does not vanish at the next point, possible because its zeros are finite. All a_i are nonzero. Taking sixth powers on the Picard torus has invertible differential over ℂ, so the same full rank holds for L on the local family.

Also N = ML⁻¹ is generically nontrivial. Its sixth power has weights 6−2a_i, at least one nonzero in each case. Moving just that point changes this class by the same Abel calculation. This does not require independent generality of L and M. In particular Q2 needs no rank-three motion of N.

## 4. A pencil after subtracting two points

At a generic genus-three fibre, or any genus-two fibre here, choose a general reduced auxiliary divisor E=x+y of degree two on Y. We justify simultaneously

$$
 P=L(-E)\text{ is a generated pencil},\qquad H^1(N(E))=0 .
$$

**Pencil.** In genus two, P has degree three and exactly two sections. A base point q forces P=K(q) by Riemann–Roch applied to P(−q). This is a locus of dimension at most one in Pic³. As E varies, its class fills Pic² by Riemann–Roch, so general E avoids the exception for every L.

In genus three, a general degree-four bundle P has exactly two sections, the only special case being K. A base point q would give at least two sections of P(−q) of degree three. Riemann–Roch then gives P=K(q−r) for a point r. This closed difference locus has dimension at most two in Pic⁴ of dimension three and includes K. Fix one reduced E first. By §3 a generic L avoids this translated locus. For each such L the good E form a nonempty open subset of the irreducible symmetric square.

**Vanishing.** By Serre duality it suffices to kill all sections of KN⁻¹ by imposing x and y. In genus two this bundle has at most two sections by Riemann–Roch. In genus three it has exactly two since N is nontrivial of degree zero. Two general distinct points kill them by successive evaluation. This second open condition intersects the first on the same fibre.

**Multiplication.** Tensor the evaluation sequence of the generated pencil P by M. Its kernel is MP⁻¹=N(E) up to a constant determinant line. The vanishing gives surjectivity onto H⁰(LM(−E)) using the pencil alone. To recover the two omitted values, take a section of M nonzero at both points and multiply by sections of L. The latter evaluate onto L restricted to E because h⁰(L)−h⁰(P)=2. Together these products span H⁰(LM). This proves the claimed surjectivity. No assertion about the failure locus follows from these sufficient criteria.

## 5. Rank and checks

By #109 the trace from H⁰(K²(D)) is injective because the t simple swap ramification points outnumber the degree t−4. Under #108 the nonzero normalization leaves the rank unchanged. Hence the rank is h⁰(K²(D))=3g−3+s on the indicated locus, still strictly below 16. The generic conclusion follows from maximal minors on the full smooth component. No interior period matrix was evaluated.

Standard inputs are Riemann–Roch and Serre duality for smooth curves (Stacks Project, Algebraic Curves §53.5, https://stacks.math.columbia.edu/tag/0B5B), and the classical Abel–Jacobi description of divisor classes by integrals. The pencil argument is given directly. No attribution of the family-specific conclusion to these references.

Run python3 -I evidence/hho/p1/g616_pencil_checks.py with the frozen source on main. The adjacent output checks the five weights, complementary convention, local exponents and dimension arithmetic only. Review requested particularly on the sixth-power sign, fixed permutation cover, simultaneous pencil conditions and #109 dependency.
