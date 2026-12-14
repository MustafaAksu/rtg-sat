# HHO P1 — A fibrewise test for the four genus-three G616 controls

[SESSION — ALG, proposed for review] 2026-12-14, GPTHHOOWN02, CLAIM 00025. Based on main d04fc81 and #110 at 481958e §2. The multiplication calculation below is intrinsic. Its period interpretation assumes #108 §6 and #109. No change to hho-v0.5.

## 1. Test

On a smooth connected complex projective curve Y of genus three let K be canonical and L,M any degree-six line bundles. Both are generated with four sections by Riemann–Roch, including after testing evaluation at one point. Write H for the degree-two pencil when Y is hyperelliptic. Products denote tensor products. The rank of

$$
m:H^0(L)\otimes H^0(M)\longrightarrow H^0(LM)
$$

is given by the first applicable row.

| Condition | Rank |
|---|---:|
| L and M nonisomorphic | 10 |
| L = M, Y hyperelliptic, L = H³ | 7 |
| L = M, Y hyperelliptic, L ≠ H³ | 9 |
| L = M, Y nonhyperelliptic, L K⁻¹ effective | 9 |
| Otherwise | 10 |

Equality of bundles means isomorphism. The target has dimension ten. This tests each smooth fibre in P1, P2, Q0 and Q2 of #110. The genus-two case P3 is outside this calculation.

## 2. A necessary condition for failure

If m is not onto, choose a nonzero functional annihilating its image. Serre duality identifies it with a nonsplit extension

$$
0\to KM^{-1}\to F\to L\to 0.
$$

Indeed the extension space is H¹(K M⁻¹ L⁻¹). Pairing the connecting map on a section of L with any section of M evaluates the functional on their product, by cup product. Thus every section lifts uniquely since the kernel bundle has degree −2. We have h⁰(F)=4 and det F = K L M⁻¹ of degree four with at most three sections.

The wedge map from the six-dimensional exterior square of H⁰(F) to H⁰(det F) has kernel of dimension at least three. Its projectivization meets the Plücker quadric in projective five-space over ℂ (restrict the quadratic to a line). A nonzero decomposable kernel vector gives two independent sections spanning one line at the generic point. Saturate that line to obtain a subbundle A with at least two sections and quotient line bundle B. The map A → L is nonzero by negativity of KM⁻¹. Degree six would split the extension. Hence 2 ≤ deg A ≤ 5 and h⁰(A)+h⁰(B) ≥ 4.

| deg A | Consequence |
|---:|---|
| 5 | h⁰(A)=3 and deg B=−1, impossible. |
| 4 | h⁰(A) ≤ 3 and h⁰(B) ≤ 1. Equality forces A=K and B trivial. Thus L K⁻¹ is effective. |
| 3 | h⁰(A) ≤ 2 by Riemann–Roch and h⁰(B) ≤ 1, impossible. |
| 2 | Both must have two sections. They give degree-two maps, so Y is hyperelliptic and A=B=H. |

For the last row, degree two admits no base point in a pencil here. Two distinct degree-two pencils would give a birational map to a curve of bidegree (2,2) of arithmetic genus one, impossible. A common degree-two factor would identify the pencils. Also H²=K since the three pulled-back quadratics are independent. In both surviving cases det F = K, forcing L=M. This proves the first and last rows of §1.

## 3. Exact ranks on the diagonal

For L=M the map factors through the ten-dimensional symmetric square. Its kernel there consists of quadrics through the image of the complete system in projective three-space.

**Nonhyperelliptic case.** If L=K(E) for an effective length-two divisor E, the restriction of H⁰(L) to E has rank one since h⁰(K)=3. Products therefore supply at most one value there, while H⁰(L²) supplies two by degree. This includes a double point. On the other hand the image is integral and nondegenerate of degree six. Indeed the degree times the mapping degree is six and a nondegenerate space curve has degree at least three. The alternative is a double cover of a twisted cubic, excluded by nonhyperellipticity (a degree-three image has four sections on its normalization, forcing genus zero by successive subtraction of points). Two independent quadrics cannot contain this sextic. Each would be irreducible by nondegeneracy and their intersection has degree four by Bézout. Hence exactly one quadric occurs and the rank is nine.

**Hyperelliptic case.** Let f be the double cover of the line and V=f_*L. This f is distinct from the six-sheeted map in #109. By splitting on the projective line V is a sum of two line bundles with degrees adding to two by Euler characteristic. The larger degree is at most three since a summand of degree a gives a section of L H⁻ᵃ. Equality holds exactly for L=H³. In that case all four sections are pulled-back cubics, giving rank seven. Otherwise the pair is (2,0) or (1,1). Polynomial products then span H⁰(Sym² V), of dimension nine. The sheaf map Sym² V → f_*(L²) is onto: locally at a base point the invertible module on the finite semilocal preimage is free of rank one, and multiplication in that algebra is onto. Its kernel is a line of degree 6−8=−2 by splitting and Euler characteristic. It has no sections, so the nine products remain independent in the target.

## 4. Consequences and limits

The trace injection in #109 transfers these ranks to the conditional residue calculation. By #110 §2, L=M forces the divisor with coefficients 6−2a_i at the distinguished marks to be principal. In Q2 with weights (3,3,1,5), this requires 4(P₃−P₄) principal, with marks indexed by that list. Distinctness excludes order one. Order two forces hyperellipticity by the two equivalent double points. Thus on a nonhyperelliptic Q2 fibre a drop requires exact order four. A sixth-power test alone cannot detect whether M L⁻¹ itself is trivial.

[OPEN] Which exceptional rows actually occur on these Hurwitz components? The table is conditional on the fibre data. It supplies neither an existence assertion nor a parity implication. Review requested on the saturation argument, double-cover multiplication at ramification and the torsion restriction.
