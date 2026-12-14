# HHO P1 — A short route to the degree-53 floor via a least branch entry

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00084. Base 7ff4107. This is a proposed alternative proof of the conclusion of HHO-THM-R1. No assumption of R1, a primitive sixth root, (L), or the movement ladder. No register or adoption change.

**Claim under the inputs in §6.** A nonsplit (H)-datum has degree at least 53, also after minimal K-block reduction. Only the parabolic cup class is meant.

## 1. Start at fifteen

Use HCG hcg-v0.6 §§6.24(b), 6.25, including reduction (c) and the reflection dichotomy. A minimal K-block over K=ℚ(√−3) has rank greater than one by the monomial period bound. Its induced datum again satisfies (H) with the same cup class. Write G for this faithful K-primitive, absolutely irreducible reduced image. Nonsplitting excludes reflections and forces degree r≥15. Suppose r≤52.

The effective tuple generates G, has product one, length l≥19 and total movement 2r+8. For an entry y of **least** movement h,

    2 ≤ h ≤ floor((2r+8)/19) ≤ 5,     r ≥ ceil((19h−8)/2) > h².

Every complex block has size ≥6 by the complex profile of the induced-period bound. Thus y and all its conjugates preserve every such system blockwise. Let N be their generated subgroup.

As in #136 §1 write V|N as t distinct irreducible types Uᵢ of dimension s, each with multiplicity e, and put k=te, r=ks. G acts transitively on the types. They are Galois transitive over K since the isotypic projectors summed over Galois orbits would otherwise give a proper K-block system. On each type any given conjugate of y has movement a=h/k by averaging over its cyclic group. In particular k divides h and s>h.

The type stabilizer acts projectively on Uᵢ by intertwiners. The action H on a chosen U is irreducible, primitive and tensor indecomposable. Indeed a permuted decomposition propagates across multiplicities and translates to a G-block system, fixed blockwise by N, contrary to irreducibility on U. In a preserved tensor product the larger factor has dimension ≥√s>a since r>h². Every conjugate of y would act by a scalar in the smaller position, as a nonscalar costs at least one moving direction per eigenvector of the larger factor. This contradicts irreducibility of N on U.

## 2. Two budget inequalities for k>1 [ALG]

**Multiple types (t>1).** On the t isotypic components the branch permutations generate a transitive group with product one. Their cycle deficits Dⱼ sum to at least 2(t−1) by Riemann–Hurwitz. A positive deficit costs at least esDⱼ on V, while every entry costs at least h. Thus

    2r+8 ≥ 19h + 2(t−1)(es−h).

**Single type (t=1, e>1).** G acts projectively on the multiplicity space of dimension e, irreducibly since otherwise V is reducible. Write δⱼ for e minus the largest eigenvalue multiplicity of a lift of each projective entry. Tensor eigenvalue matching costs at least sδⱼ on V. We have Σδⱼ≥e+1. Indeed apply the genus-zero Euler inequality to the honest conjugation representation on traceless endomorphisms. Its invariants and dual invariants vanish by irreducibility. The total movement is at least 2(e²−1). For multiplicities mᵢ the individual movement is

    e²−Σmᵢ² ≤ e²−(e−δⱼ)²−δⱼ ≤ (2e−2)δⱼ,

including δⱼ=0. Combining the cost with the minimum h gives

    2r+8 ≥ 19h + (e+1)(s−h).

The adjacent integer replay loops over 15≤r≤52, every admissible h and every factorization k=te>1 dividing both r and h. Of 50 multiple-type and 45 single-type tuples the only survivors are

| t | e | h | s |
|---|---|---|---|
| 2 | 1 | 2 | 13–26 |
| 1 | 2 | 2 | 24–26 |

In both rows y moves one direction on U. Apply GS Theorem 7.1 with Remark (3) to the finite SL lift of H (s≥13). The projective action is deleted permutation. Each conjugate generator on U has scalar one, since a nonidentity permutation eigenvalue has multiplicity ≤(s+1)/2<s−1. All products in N have rational traces on U. Galois transitivity forces t=1, leaving e=2. The standard permutation lift is projectively faithful, so absorbing the scalars gives an honest two-dimensional twist. Apply **only §1** of the merged [rank-two period lemma](HHO_P1_TWO_BY_B_PERIOD_CHATGPT.md), valid for s≥3. Its rank bound 11 contradicts dominance.

## 3. Single constituent and the scalar case

Now k=1. If projectively deleted, write V=χ⊗W with W the deleted module on r+1 letters and χ a scalar character. This decomposition is honest by projective faithfulness. The action on letters is transitive by irreducibility, and χ is nontrivial by the exact character field K. If u entries have nontrivial scalar, each costs ≥(r−1)/2. Since every other effective entry costs ≥2, u≥5 would cost at least 5(r−1)/2+28>2r+8. Hence u≤4.

For completeness extend the #126 §1 period argument to this range. The sum χ⊕V is induced from χ restricted to a letter stabilizer. The restricted character is nontrivial by reciprocity. The total multiplicity dimension is D=8+u−2 by the rank-one Euler formula. On the intermediate curve of genus γ with v effective marks it equals 2γ−2+v. The marked curve determines the restricted finite cover up to discrete choices. The induced period variation factors locally through this marked curve by the proof of HCG §6.24(b), and a flat summand cannot have greater rank. Stability follows from D>0. Thus

    rank Per ≤ 3γ−3+v = γ+5+u ≤ 9+3u/2 ≤ 15,

contrary to (H). For h=2 GS Theorem 7.1 forces this case since r≥15. We may assume h=3,4,5, with r≥25,34,44 respectively.

## 4. Small-rank conjugacy test

Pass to the projective image. A minimal normal subgroup has irreducible preimage by primitivity and tensor indecomposability: Clifford theory gives one isotypic component, and a proper multiplicity would exhibit a preserved tensor product or a scalar subgroup.

If this subgroup is elementary abelian, its projective lifts give an orthogonal basis of End(V). Indeed commutation up to scalars and Schur's lemma give a nondegenerate commutator pairing, so each nonidentity lift has zero trace. The lifts span by irreducibility. Conjugation by y permutes their lines. A nontrivial action fixes at most half the lines, impossible since |tr y|²≥(r−2h)²>r²/2. Projective centralization implies actual commutation by nonzero trace of y and hence scalar action.

For a product of j≥2 simple factors the commuting perfect lifts give a tensor product of equal dimensions b, r=bʲ, by transitivity. A nontrivial permutation of the factors has trace modulus at most r/b (each cycle contributes a trace bounded by b using unitary representatives), below r−2h. If y preserves the factors and is nonscalar in any position it costs at least b^(j−1)≥√r>h. Thus the socle S is simple and its projective centralizer trivial by perfection and Schur's lemma.

Take a prime-order power x of y, moving c≤h directions. Fixed vectors ensure its projective order is unchanged. If α inner conjugates generate a subgroup containing S, their chosen lifts have common fixed dimension ≥r−αc. A positive dimension contradicts projective irreducibility of S. Consequently α≥ceil(r/h)≥9.

**Nonalternating.** GS excludes sporadics and the small exceptional types. The E-type degree bounds exceed 52. For classical groups GS requires natural dimension ≥9 except a transvection in even-field symplectic dimension eight. The degree floors for natural dimension ≥9 exceed 52 (even the odd-field rank-five symplectic floor is 121). In dimension eight the even symplectic bound for q≥4 starts at (4⁴−1)(4⁴−4)/10>52. For q=2 use the next argument.

**Sp₈(2) without a character table.** In the consecutive-bit symplectic model the nine transvections indexed by

    1, 4, 16, 64, 85, 228, 174, 232, 135

generate the full group of order 47377612800 by exact permutation computation. The first five commute. Normalize every transvection lift by the majority eigenvalue one. The lifts are involutions with negative spaces of dimension c, conjugate since all nonzero indexing vectors are conjugate. Commuting transvections have commuting normalized lifts by uniqueness. Use a common invariant Hermitian metric. The nine spaces span V since their common orthogonal complement would supply an invariant line.

All pairs of distinct commuting transvections are conjugate as pairs by extending the indexing isotropic pairs to symplectic bases. If their negative spaces intersect trivially, the 15 nonzero vectors of a totally isotropic four-space give 15 mutually orthogonal negative spaces by simultaneous diagonalization, contradicting r≤9c. Hence each of the second through fifth spaces loses at least one dimension upon addition to the span. Thus r≤9c−4≤9h−4, impossible for each of the three ranges above. This strengthens the commuting triple in #138 and does not use a degree census.

## 5. Alternating socle

GS Lemma 6.1 forces n≥10. A double transposition is a product of two elements obtained from x by inner conjugation and nonidentity powers. For a transposition use a disjoint conjugate. For a single 3-cycle use (123)(124). Otherwise choose a transposition w with support disjoint from its x-translate (join two nontrivial cycles, or choose letters two apart in a cycle of length ≥5). Then xwx⁻¹w is a double transposition. An odd centralizer element adjusts w to an even conjugator if available. Otherwise x is a single odd prime cycle with at most one fixed letter: multiplication by a generator of the prime field's multiplicative group on the cycle is odd and normalizes ⟨x⟩. This again makes the conjugator even at the cost of replacing x⁻¹ by a power.

A scalar lift of the product therefore moves at most 2h≤10. For a spin representation this contradicts the balanced opposite eigenvalues: lifts of ab and ac for three disjoint transpositions a,b,c anticommute since both and their product square to the central involution acting as −I (proof of GS Lemma 7.2).

For ordinary modules the trivial and deleted cases are already excluded (the standard action extends to the full normalizer up to scalar). For n≥15 the nonstandard floors n(n−3)/2 and n(n−1)(n−5)/12 exceed 52 by GT Lemma 3.2(i) and the two-box degrees. The hook formula for 10≤n≤14, halving self-conjugates, leaves just five possibilities in [25,52].

| Partition | Degree | Double-transposition trace | Minimum movement over scalars |
|---|---:|---:|---:|
| (8,2) | 35 | 11 | 12 |
| (8,1,1) | 36 | 8 | 14 |
| (5,5) | 42 | 6 | 18 |
| (9,2) | 44 | 16 | 14 |
| (9,1,1) | 45 | 13 | 16 |

For (n−j,j) subtract the fixed (j−1)-subset count from the fixed j-subset count using (1+T)^(n−4)(1+T²)². For exterior squares use ((n−5)²−(n−1))/2. Minimum movement is (r−|trace|)/2. All five fail. This completes the conditional argument.

## 6. Inputs and reproducibility

- HCG hcg-v0.6, §§6.24–25, including (H), the genus-zero budget, K-reduction and reflection result. The rank-two direct-sum step uses #132 §1 on main.
- [GS 2003](https://doi.org/10.1016/S0021-8693(03)00182-0) §§3–7, especially Theorems 4.1–4.3, 5.1, 7.1 with Remark (3), Lemma 6.1, proof of Lemma 7.2 and Table 1. [GT 2012](https://ems.press/content/serial-article-files/31824) Lemma 3.2(i). [Häsä](https://arxiv.org/abs/1112.3941) Tables 3–5 and 10 with exceptional covers and the separate twisted E₆(2) bound. Use the specialization argument of [the LIT reply](https://github.com/MustafaAksu/rtg-sat/pull/137) for the characteristic-zero transfer. See also [the second reading](HHO_P1_SOURCE_CHECK_GT_HASA_CLAUDE.md). These source readings concern earlier applications and do not certify this proof.
- No use here of the old G10 character census, CTblLib, GT Corollary 1.6, Katz–Tiep §16, or locality for the cup discriminant. This does not resolve other uses of those inputs.
- Run `python3 -I evidence/hho/p1/degree_floor.py` from root with SymPy 1.14.0. Adjacent output checks both budgets, five ordinary rows and the five-commuting generation certificate. Review requested especially on the factor budget, the low-degree GS applications and the normalizer argument in §5. HCG OPEN 11 and register status unchanged.
