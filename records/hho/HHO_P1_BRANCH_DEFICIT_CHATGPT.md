# HHO P1 — Charging every branch for block deficit

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00107. Base e97e124. Companion to [#148 at b131109](https://github.com/MustafaAksu/rtg-sat/pull/148) and its prerequisites, including the secondary Liebeck–Saxl input of #146. No register edit or adoption.

**Conditional result.** Under those inputs a nonsplit (H)-datum needs reduced degree at least 341, for the parabolic cup class. Below 300 use #148. In this note 300≤r≤340, y is a least effective branch entry with movement h≤floor((2r+8)/19)≤36, N its normal closure. We have r>9h.

## 1. An all-entry bound [ALG assuming the kernel test]

Suppose the permutation image on l complex blocks of dimension b contains A_l. The kernel test of #136 says that an element preserving every block and fixing one pointwise is identity. Let any entry induce a nonidentity permutation of deficit d, moving m≤2d letters. If l>2(4d−1), its movement c satisfies

    c ≥ bd + l−2d−1.

In fact if c<bd+l−m−1, the residual support on the complement of the m letters omits at least two letters. If nonempty, use a 3-cycle there sending a used letter to one omitted letter while leaving a common unused letter for both supports. Explicitly, with used i and unused j,k use (i j k), so k is unused both times. Conjugating by its lift preserves the induced permutation of the entry. The quotient fixes a common unused block pointwise and hence is identity, contradicting the support change.

If residual support is empty, choose an even permutation sending the moved set to one intersecting it in exactly one letter (adjust parity on spare letters). The commutator with the resulting conjugate induces a 3-cycle, supported on at most 2m−1 blocks. Since l>2(2m−1), #142 §1 excludes it. This proves the bound, including when the return on a moved cycle is nontrivial.

For a tuple of length L and budget B=2r+8, put

    F(d)=bd + (l−2d−1 if l>2(4d−1), else 0).

If L<2l−2, at least one entry has d≥2 and the sum of d−1 over those entries is at least 2l−2−L by Riemann–Hurwitz. Thus if for every 2≤d≤l−1

    (F(d)−h)(2l−2−L) > (B−Lh)(d−1),

the total excess above Lh exceeds B−Lh. This is a contradiction. No assumption about the projection of entries of deficit zero is needed.

## 2. Elimination of permuted blocks

As in #147 choose a moved system with fewest blocks, b≥6. If the letter action is primitive and y has deficit D≥2, then l>(D+1)², so the primitive minimum-degree bound forces containment of A_l. Also l>2(4D−1) and l>2D+1+h−bD. The §1 bound contradicts movement h directly. This works through D=6. For a single swap the primitive image is symmetric by the connected edge graph. The same bound excludes l>3+h−b. For the 38 remaining triples (r,h,b) the script checks the strict inequality of §1 at every length 19≤L≤floor(B/h).

Example: for (300,32,15), l=20, B=608 and L=19. All entries would have to cost 32 and some entry must have deficit at least two. But F(2)=45 and F(d)≥45 for d≥3. This avoids the failed replacement when only one block is untouched.

If the letter image is imprimitive use #147 §1. The orbit-component budget leaves 37 quadruples, all with q=2 orbits, l>h, h/2<2b and l/2>2(2+h/2−b). In the single-swap case the opposite component has an unused letter and a used one. The inequality l>h gives at least two untouched blocks globally since support is ≤2+h−b. The replacement can be made by a single permutation transposition on that component, using the product projection, leaving a common unused block. For two swaps the supports can be separated on one component and the strict last inequality supplies uniqueness over the linked permutations. The same projection and branching contradiction as #147 applies.

## 3. Normal-closure types

Use the two budgets **before** the tensor test as in #148. With t types, multiplicity e, k=te>1, s=r/k, a=h/k the replay retains 996 of 2045 tuples, all with s>a². The primitive tensor-indecomposable type action is projectively deleted by GS Theorem 7.1 with Remark (3), subject to the following separate cases.

- Degree 10 at a=1 and degrees 29–35 at a=3 use #141 and #148 respectively.
- Degrees 56,63 at a=4 have α≥14. The same almost-simple test as #148 applies, and the nonalternating bounds exceed 63. In the alternating case n≥15, the ordinary nonstandard floor is 90.
- The other exceptional rows have 83≤s≤170 and s>16a, so α≥17. As in #148 only alternating n≥18 needs further checking. Ordinary nonstandard degrees start above 170 for n≥21. At n=18–20 the witness must be a transposition by GS Lemma 6.1. The five hook rows in the replay have minimum swap movement ≥15, above a≤10.

The scalar and spin arguments are unchanged. Rationality on N forces t=1. Apply #132 §1 for k=2. For ranks 3–34 the integer coefficients in the script certify the inequalities of #147 §2 at scale 10000. There are 5,571,314 local checks and the minimum scaled gap is 33806. The search for weights used linear optimization. Verification uses integer arithmetic only.

## 4. Two active positions

For k=1 the action is primitive and N irreducible. Suppose first that the full group preserves tensor positions of dimensions q≤p. Neither position of y can be scalar since conjugation would preserve that position. The matching bound of #136 requires p+q−2≤h. The only possible (r,h) are (320,34), (323,34), (324,34), (330,35), (336,35), (340,35), (340,36). Here q≥15 and p+2q−4>h.

If either factor of y has largest eigenvalue multiplicity at most its dimension minus two, the matching bound is at least p+2q−4 in movement. Indeed the maximal number of fixed directions occurs by matching the two largest eigenvalue lists concentrated as (p−2,2) and (q−1,1), or with roles reversed. The former costs p+2q−4 and the latter 2p+q−4. Hence both projections have scalar-adjusted movement one.

Each projective factor action is primitive since any permuted decomposition propagates by tensoring with the other space. Its witness has irreducible normal closure by projection of N. As in #147 a preserved tensor decomposition of the factor would force that witness into one position, contradicting irreducibility of its closure. GS Theorem 7.1 therefore gives deleted permutation on both factors up to scalars. In these bases every tuple entry is a scalar times a real matrix. A nonreal scalar forces cost ≥r/2: the corresponding nonreal eigenvalue and its conjugate in the real matrix have equal multiplicities. But each entry costs ≤2r+8−18h<r/2 for the listed pairs. Every generator is real, contrary to exact character field K=ℚ(√−3).

## 5. Interchanged factors at 324

Now the action is tensor indecomposable in the factorwise sense. As in #147 the elementary abelian case fails the trace test. For a product of equal simple factors y cannot permute them by its trace. At least three equal factors would cost too much in even one position. For two factors, the two-interchange budget leaves r=18² and h=18,19,20. Since two nonscalar positions cost at least 34, y acts up to scalar in one position and h=18.

There are exactly two interchanges: at least two by product one and transitivity, an even number, each costing ≥153, and four cost too much. Ordinary entries cost ≤656−306−16·18=62. Each interchange costs ≤656−153−17·18=197.

In contrast to #148 we do not require either interchange to be a pure flip. Write the first as (A⊗B)F and change product bases to make it (C⊗I)F. Conjugation maps the first projection of the position stabilizer to the second by the identity identification of the coordinate spaces. The images thus coincide, and the square has coordinates (C,C), so C belongs projectively to the common image. The grid, normal-closure and rank-one arguments of #147 §3 apply: the image is primitive, tensor indecomposable and projectively deleted. Taking the same basis on both factors, every element is now a scalar times a real tensor permutation, with or without the flip.

Ordinary entries must have real scalar since 62<162. For an interchange write it as λ(P⊗Q)F, with P,Q real deleted permutations. It is similar to (T⊗I)F with T=λPQ. Suppose λ is nonreal. Its 1-eigenspace on T has dimension m≤9 by conjugate pairing on PQ. If the largest multiplicity on T is M, the number of ordered inverse matches is ≤18M. Counting diagonal and off-diagonal positions gives twice the fixed dimension of the interchange ≤18M+m. Since the fixed dimension is ≥127, M≥14. The eigenvalue of multiplicity M comes from a real eigenvalue of PQ, hence is nonreal on T. No pair within it contributes a fixed direction. The fixed dimension is at most 153+9−binom(14,2)=71, a contradiction. Again the full image is real, impossible.

## 6. Simple socle

The same prime witness requires α≥10. The nonalternating bounds of #147 remain sufficient through 340: the unitary dimension-ten floor is 341, odd symplectic rank six starts at 364, and the binary orthogonal, rank-five symplectic and D₅(3) arguments there apply unchanged. For alternating groups exclude spin and deleted modules as in #139. Ordinary nonstandard n≥28 starts at 350. For n<20 the witness must be a transposition. The remaining ordinary rows are checked by recursive branching to S₂ or by the full two-box cost inequality c≥n−10+7p of #148 §4, verified again for n=26,27.

| Partition | Degree | Obstruction |
|---|---:|---|
| (5,5,1) | 330 | minimum 126 > 35 |
| (9,2,1) | 320 | minimum 80 > 34 |
| (8,1,1,1,1) | 330 | minimum 120 > 35 |
| (24,1,1) | 300 | cost 654 > 608 |
| (25,2) | 324 | cost 687 > 656 |
| (25,1,1) | 325 | cost 687 > 658 |

## 7. Verification and status

Run `python3 -I evidence/hho/p1/branch_deficit.py` from root. The adjacent output covers the finite inequalities and hook calculations. Review requested especially on §1, §4 projections and §5 basis identification. External inputs and the previous intervals remain conditional. No conclusion at degree 341.
