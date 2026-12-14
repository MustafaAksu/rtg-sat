# HHO P1 — Movement eleven and an all-cycle block inequality

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00074. Main 9ac7a54. Depends on #134 at 5b0fdef and its prerequisites, including reduced R1. The source checks in §4 remain conditional. No register or adoption change.

**Proposed conclusion.** A primitive sixth eigenvalue requires movement at least twelve in a nonsplit (H)-candidate under these hypotheses. Section 1 applies independently of the movement-ten census.

## 1. Block permutation bound [ALG]

Work on a minimal K-block reduction with group G, degree r≥53 and a system of l complex blocks of dimension b≥6 as in #128. Let y carry a primitive sixth root and permute the blocks nontrivially. Write d for the permutation order and D for the sum of cycle lengths minus the number of cycles, counting fixed blocks.

If y^d is identity then d is the order of y, a multiple of six. Hence D≥3 and movement m≥bD≥18.

Otherwise y^d acts nontrivially **on every block**. Indeed its normal closure fixes the blocks individually. As in #128 §2 all irreducible constituents see the same positive movement of y^d by Galois transitivity over K. For a cycle of length j, its return y^j on the first block cannot be identity since j divides d. The fixed space on that cycle identifies with the fixed space of the return. Thus the cycle costs at least (j−1)b+1, including j=1. Summing gives

    m ≥ bD + (l−D) = l + (b−1)D ≥ l+b−1 ≥ ceil(2√r)−1.

In particular m≥14 in either case. This excludes every nontrivial complex block permutation through movement thirteen. It does not exclude elements in the block kernel.

## 2. Prime movement and the order-three trace

Suppose the original movement is eleven. At minimal K-block size ≥53 no K-block can be moved. Restrict to a block retaining the root. By #134 the restriction y still moves eleven dimensions. The number of normal-closure constituents with multiplicity divides eleven and the selected K-rational sixth-root multiplicity by #125. That multiplicity is strictly below eleven by #122. Hence the normal closure acts irreducibly, and §1 gives primitivity. In a preserved tensor product two nonscalar factors would cost ≥2√r−2>11 by #129. A scalar factor would persist across conjugates, contradicting irreducibility of the closure.

As in #128, a prime-order power moves at most ten, since another moving order occurs. Also take the order-three power z, with movement c≤11. Both orders survive projectivization. For r≥400 apply GS Theorem 7.1 to the first power in the finite SL lift as in #133. The deleted permutation alternative contradicts #126 §1.

For 53≤r≤399 use #127 §3. Here is a stronger check for the elementary abelian minimal projective normal subgroup E. Its lift basis of End(V) has size r². A nontrivial action of z on E fixes at most one third of E: for p≥3 use codimension at least one, and for p=2 the nontrivial order-three summand has dimension at least two. Conjugation on the lift basis is monomial. But

    |tr z|² ≥ (Re tr z)² = (r−3c/2)² ≥ (r−33/2)² > r²/3.

If z centralizes E projectively, each lift commutes with z up to a scalar which must be one by nonzero trace. Irreducibility then makes z scalar. Both cases fail. A product of simple factors is excluded as in #134 since |tr y|≥r−22>r/2 rules out factor permutation and the tensor argument applies to its conjugates. Thus there is a simple socle S with irreducible perfect lift and trivial projective centralizer.

The fixed-space intersection bound of #134 gives α≥ceil(r/10) for the first witness and α≥ceil(r/11) for z. Here α counts inner conjugates generating a subgroup containing S.

## 3. Alternating socle

GS Lemma 6.1 gives n≥10 and r≤11n/2 (for n≤6 use the first witness and α≤n−1). The spin argument of #134 gives a scalar double-transposition lift fixing ≥r−22>r/2 directions, contradicting its balanced spectrum. For ordinary modules at n≥16 both floors of #133, n(n−3)/2 and n(n−1)(n−5)/12, exceed 11n/2. Deleted permutations are excluded by #126.

For n=10 through 15 the script checks hooks up to transposition, halving self-conjugate degrees. For 53≤r≤11n/2 only the following nonstandard partitions survive. At order three the absolute character maxima follow from f(f−3)/2 and (f−1)(f−2)/2 as in #134, where f is the fixed-letter count.

| partition | r | maximum | required ≥r−22 |
|---|---:|---:|---:|
| (10,2) | 54 | 27 | 32 |
| (10,1,1) | 55 | 28 | 33 |
| (11,2) | 65 | 35 | 43 |
| (11,1,1) | 66 | 36 | 44 |
| (12,2) | 77 | 44 | 55 |

## 4. Nonalternating census [OPEN — external audit]

For 81≤r≤143 the two thresholds are ≥9 and ≥8. Use #128 §4 including its symplectic rank-four exception (α≤7 on z) and the odd symplectic rank-five involution test (r≤8·11<121). For 144≤r≤399 the first threshold is ≥15, requiring classical natural dimension at least 14 by GS, with degree above 399 by Häsä Tables 3–5. Use GS Table 1, Theorem 5.1 and Häsä Table 10 with the separate twisted E₆(2) estimate for sporadic and exceptional groups.

For smaller r the explicit additional hypothesis is completeness of the following upper list, using characteristic zero on perfect central covers. Compare GS §§3–5 and Table 1 with [Hiss–Malle corrected Table 2, pp. 107–111](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS1461157000000796/resource/name/S1461157000000796sup001.pdf) and the original Theorem 1.

| r | first α required | retained cover labels |
|---|---:|---|
| 53–60 | 6 | 2.U₆(2), Sp₆(2), 2.O₈⁺(2) at 56 |
| 61–70 | 7 | 2.Sp₆(2) at 64 and Sp₆(2) at 70 |
| 71–80 | 8 | none |

Audit points: remove generic PSL₂ by GS. At threshold t check classical dimension ≥t plus even symplectic transvections in dimension t−1 when even. In particular L₆(2) at 62 fails threshold seven and O₇(3) at 78 fails threshold eight. Check the sporadic bounds including Fi₂₂ at 78 and the small exceptional bounds including G₂ and the Tits group. The table is a dependency, not an output of the script.

By #134 five conjugates of z suffice for Sp₆(2), and five conjugates of an inner power of order two or three suffice for Ω₈⁺(2). This forces r≤55, impossible for these rows.

## 5. The unitary row [ALG plus finite certificate]

Use the positive indicator of the degree-56 row for 2.U₆(2) and the [ATLAS order and Out(PSU₆(2))=S₃](https://brauer.maths.qmul.ac.uk/Atlas/v3/clas/U62/). The perfect lift preserves a unique symmetric form up to scale. Its normalizer acts by similitudes, and the fixed space of y exceeds half dimension, forcing multiplier one. Reciprocal eigenvalue pairing and odd movement give determinant −1. If its outer image had odd order, an odd power would be a scalar times a perfect-lift element. That scalar would be ±1 by isometry, giving determinant one in even dimension. Thus the outer image has order two and z is inner.

Lift any inner projective order-three element to A in SU₆(2). If A³ is a nonidentity scalar λ, the polynomial X³−λ is irreducible over F₄, since every nonzero cube there is one. The characteristic polynomial would be its square, giving determinant λ²≠1. Hence A³=I. Its mutually orthogonal nondegenerate eigenspaces have multiplicities summing to six and congruent modulo three by determinant one. Up to ordering, ignoring the scalar case, the triples are (4,1,1), (3,3,0), (2,2,2). Scalar shift and inversion realize all label permutations. Unitary changes of basis normalize the simple group and transport the certificates.

On the 693 isotropic lines for the standard Hermitian form the script represents F₄ by 0,1,w,w+1 with w²=w+1. Each of four words uses eight isotropic transvections x ↦ x+⟨x,v⟩v. For each diagonal representative, it and its four conjugates generate a permutation group of order 9196830720, the full simple group order. All conjugators pass membership tests. Thus 56≤5·11=55 would be required.

## 6. Replay and scope

Run `python3 -I evidence/hho/p1/unitary_six.py` from root with SymPy 1.14.0. Adjacent output records group orders, hook checks and arithmetic. Remaining imports as in #133: [GS](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT §3](https://ems.press/content/serial-article-files/31824), [Häsä](https://arxiv.org/abs/1112.3941). Review requested on §1, §4 completeness and §5. No conclusion on movement twelve beyond §1.
