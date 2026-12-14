# HHO P1 — Both residual windows at movement ten

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00072, revision 2 under 00081 after review 6333435779. Main 9ac7a54. Depends on #133 (783cfff), including #132, #131 and their upstream hypotheses. No adoption or register edit.

**Conditional conclusion.** Assuming reduced R1, the prior reductions and the classification inputs specified below, a primitive sixth eigenvalue in a nonsplit (H)-candidate requires movement at least eleven. This eliminates the two remaining intervals of #133. It supplies no existence result at eleven.

## 1. Two witnesses

By #133 only the following degree s and movement a on an irreducible normal-closure type U remain. The reduced degree is r=ks. The projective type stabilizer H is primitive and tensor indecomposable, and the deleted permutation case has been excluded by period arguments.

| k | s | a | minimum required α for a small power | minimum required α for an order-three power |
|---|---|---|---|---|
| 1 | 53–54, 55–63, 64–72 | 10 | 6, 7, 8 | ceil(s/10) |
| 2 | 27–28, 29–32, 33–36 | 5 | 7, 8, 9 | ceil(s/5) |

Here y on U has a primitive sixth eigenvalue and fixed vectors. Use a prime-order power moving at most a−1 and an order-three power moving at most a. Projective orders are unchanged. The two powers need not differ.

As in #127 §3 the preimage of a minimal normal subgroup acts irreducibly by primitivity and tensor indecomposability. In the elementary abelian case its order is s² with s a p-power. The small power cannot centralize it projectively (a nonscalar projective centralizer element has trace zero by the eigenbasis of End(U) from the lifts). Otherwise it fixes at most s²/p basis lines, contradicting the conjugation trace ≥(s−2(a−1))²>s²/p, checked below. For multiple simple factors, each reduced conjugate of y on U has absolute trace ≥s−2a>s/2, excluding factor permutations by the tensor trace bound. The factor argument in #133 §1 then contradicts irreducibility of the normal closure. Thus the socle S is simple with irreducible perfect central lift. Its projective centralizer is trivial by perfection and Schur's lemma, so S ≤ H ≤ Aut(S).

If α conjugates of a projective element generate a group containing S, their chosen conjugate lifts of movement b have common fixed dimension at least s−αb. A positive dimension would give an S-invariant line. This gives the table, with α taken using inner conjugators. In particular both order-three thresholds are at least six.

## 2. Alternating socle

Use GS Lemma 6.1 as in #131 to get n≥12 and s≤an/2≤5n. In the spin case apply #126 to the inner order-three power. Two conjugates (allowing inverse) multiply to a double transposition: for one cycle use (123)(124), and for multiple cycles commute with a transposition joining two cycles. In the latter case an odd centralizer element swapping two cycles allows an even conjugator. The product lift fixes ≥s−2a>s/2 directions, impossible since the lift of a double transposition has equal opposite eigenvalue multiplicities by anticommuting lifts.

In the ordinary case the floors n(n−3)/2 and n(n−1)(n−5)/12 from #133 exceed 5n for n≥16. For n=12 through 15 the script enumerates hooks up to transposition, halving self-conjugate degrees. Beyond trivial and deleted it leaves only the following at degree ≤5n.

| partition | s | maximum absolute order-three trace | s−2a at a=10 |
|---|---|---|---|
| (10,2) | 54 | 27 | 34 |
| (10,1,1) | 55 | 28 | 35 |
| (11,2) | 65 | 35 | 45 |

With f=n−3j fixed letters, the two-subset character minus the permutation character gives f(f−3)/2. The exterior square of the standard module gives (f−1)(f−2)/2. Scalar twists preserve absolute trace. All three rows fail.

## 3. Explicit classification dependency

[OPEN — external audit] The nonalternating census needed here is the following **upper list**. Treat its completeness as a hypothesis until checked against [GS §§3–5 and Table 1](https://doi.org/10.1016/S0021-8693(03)00182-0), Hiss–Malle (2001) Theorem 1 and the [corrected Table 2](https://doi.org/10.1112/S1461157000000711), characteristic zero. It concerns complex representations of perfect central covers, without a field-of-definition restriction.

| s | α needed for small power | candidates retained (cover labels where relevant) |
|---|---|---|
| 53–54 | ≥6 | none |
| 55–63 | ≥7 | Sp₆(2), 2.O₈⁺(2) at 56 |
| 64–72 | ≥8 | none |
| 27–28 | ≥7 | Sp₆(2), 3.O₇(3), 3.G₂(3) at 27, O₈⁺(2) at 28 |
| 29–32 | ≥8 | none |
| 33–36 | ≥9 | Sp₈(2) at 35 |

Filter for review: remove generic PSL₂ by GS and handle alternating separately. At 53–54 check the extra threshold-six range directly (M₁₂ at 54 fails GS). At thresholds t≥7 retain classical natural dimension ≥t and check the extra even-field symplectic transvection case of dimension t−1 when even. In particular Sp₆(2) at 64 and O₈⁻(2) at 34 miss their thresholds. Check the Fischer sporadics and the exceptional types allowed by GS, with [Häsä Table 10](https://arxiv.org/abs/1112.3941) and the separate twisted E₆ estimate as in #133. The existing HCG quasisimple scan in evidence/hcg/nonsplit8/gap is a cross-check only. The LIT request in rtg-corpus #502 does not by itself certify this census.

## 4. Elimination of the retained rows

For 3.O₇(3) use the additional inputs that Out(Ω₇(3)) has order two and the degree-27 rows are 59 and 60 of the stored HCG table. The order-three power acts by an inner automorphism, hence by a scalar times a noncentral lift. On both rows the maximum noncentral squared absolute trace is 225, using the norm of a+bω for a primitive cube root ω. This contradicts absolute trace ≥27−10=17.

Revision 2 adds the omitted 3.G₂(3) case flagged in LOG 00079. By the [ATLAS entry](https://brauer.maths.qmul.ac.uk/Atlas/exc/G23/) the simple group has outer automorphism group of order two. Thus the same inner order-three test applies. On each of the four stored degree-27 rows 24–27 the maximum noncentral squared absolute trace is 9, below 17²=289. As for 3.O₇(3), the identification and coverage of the rows are inputs, distinct from the exact norm computation.

For Sp₂ₘ(2), m=3,4, automorphisms are inner. Indeed rank-one involutions are the transvections indexed by nonzero vectors. Higher ranks h have totally isotropic image for u−I, hence class size at least the number of such h-spaces, ∏ᵢ₌₀^{h−1}(2^{2m−2i}−1)/(2^{h−i}−1), greater than 2^{2m}−1 for 2≤h≤m here. Thus automorphisms preserve transvections. Their commutation relation recovers the binary pairing, whose nondegeneracy forces the induced permutation extended by zero to be linear. Transvections generate, proving the assertion.

Every order-three element splits on its moving space into symplectic planes. There u+u⁻¹=I, so the polar form of v ↦ B(v,uv) is B. Choose v with B(v,uv)=1 and split off the plane spanned by v,uv recursively. The certificates below give five conjugates for Sp₆(2) and six for Sp₈(2). This forces 27≤25 or 56≤50 in the first case, and 35≤30 in the second.

For S=Ω₈⁺(2) use [Out(S)=S₃ and |S|=174182400](https://brauer.maths.qmul.ac.uk/Atlas/v3/clas/O8p2/). The cyclic outer image of y has order 1, 2 or 3. At least one of its powers of orders two and three is inner. Both move at most a. Five inner conjugates suffice in either case by §5, forcing 28≤25 or 56≤50. This avoids any assumption on triality fusion.

## 5. Orthogonal classes and exact replay

Use the quadratic form Q counting nonzero two-bit pairs modulo two with polar form B. Order three is covered by #131 §5: split off anisotropic planes spanned by v,uv for nonsingular moving v. For an involution u put T=u−I. Then T²=0 and T is self-adjoint for B. Its image R is B-isotropic, of rank two or four by the Dickson invariant. On R the form

    β(Tx,Ty) = B(x,Ty)

is well-defined, symmetric and nondegenerate since ker T=R⊥. Preservation of Q gives β(w,w)=Q(w). In each rank there are at most two types, alternating and nonalternating. In the latter case split unit lines and use the congruence of a unit line plus a hyperbolic plane to I₃. An isometry of these forms preserves Q on R and extends by Witt's lemma. It conjugates the operators since β(Tx,w)=B(x,w) determines Tx uniquely. Full orthogonal conjugation transports the certificates even if a class splits in S.

The four representatives use products of symmetries in orthogonal nonsingular vectors or maps x ↦ x+B(x,w)v+B(x,v)w on totally singular pairs. The script checks Q, rank type and order. Even rank gives membership in S. Each hex byte of a conjugator specifies a transvection vector, nonsingular in the orthogonal case. Exact permutation group orders on all binary vectors agree with the ambient simple group orders. Each conjugator is also tested for membership in the generated group.

Run `python3 -I evidence/hho/p1/residual_ten.py` from root with SymPy 1.14.0. Adjacent output records 15 generation checks, six character checks, hooks and prime-power inequalities. The computations certify the indicated finite tests only. Review requested especially on §3 completeness, the degree-27 character identification and involution coverage.
