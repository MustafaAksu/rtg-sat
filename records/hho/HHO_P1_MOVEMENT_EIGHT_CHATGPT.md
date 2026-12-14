# HHO P1 — Movement eight: block returns, tensor products and reciprocal spectra

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00063. Main ceb0561. Assumes #125–128 (in particular #128 at 3721348), the reduced R1 bound, #122, the same HCG hcg-v0.6 inputs and the external classification bounds below.

**Claim for review.** Under these assumptions an element carrying a primitive sixth root in a nonsplit (H)-candidate has movement at least nine. The arithmetic replay does not certify the classification steps.

## 1. The block return inequality [ALG]

Reduce as in #128 to a minimal K-block of degree r ≥ 53 retaining the sixth root. The movement there is exactly eight by #128 if it was eight originally. Denote the reduced element by y, the group by G and the normal closure of y by N.

For any complex block system of block size b, the induced bound gives b ≥ 6. More generally, suppose an element of movement m < 2b interchanges blocks. Only one transposition is possible. If the return map moves h directions, the pair costs b+h, by the dimension of its fixed space. The square costs 2h there and at most m−b−h elsewhere. When the element has a primitive sixth eigenvalue its square is nonidentity. By the kernel lemma of #128,

$$
r/b \le \operatorname{rank}(I-y^2) \le 2(m-b).
$$

For m=8 the only candidates are b=6,7,8. The right side after multiplying by b is at most 24, below 53. Hence N fixes every block individually. This replaces the earlier m² < r condition in this range.

## 2. Primitive action and tensor products

Use the Galois argument of #125 §§2–3. The total number k of irreducible N-summands with multiplicities divides eight and the selected sixth-root multiplicity. The latter is strictly below eight by #122. Hence k=1,2,4. On an irreducible N-type U of dimension s=r/k the movement is a=8/k. The selected root occurs, and so does a moving eigenvalue of different order, by connectivity and transitivity over K. Some nonidentity power therefore moves at most a−1 directions. A prime-order power with this property exists by taking a further power. The order-three power moves at most a. Each statement concerns actual operators on U before any projective normalization.

As in #125 the component stabilizer induces a finite projective action on U. Its SL lift is irreducible and primitive since any permuted decomposition propagates to a G-block system fixed individually by N. All G-conjugates of y are in N and have movement a on U.

For k=2,4 the larger factor in a tensor product has dimension greater than a. For k=1 a preserved tensor product of dimensions p ≤ q with q ≤ 8 could have sizes 7 by 8 or 8 by 8. If both factors of y are nonscalar then movement is at least p+q−2: the number of matching inverse eigenvalues with multiplicity is at most (p−1)(q−1)+1, by pairing the two sorted multiplicity lists and concentrating all but one in the largest entry on each side. Thus one factor must be scalar. In the case q>a the smaller factor is necessarily scalar by the eigenvalue-array argument. In the two exceptional sizes k=1, all G-conjugates of y have the same scalar factor position since the decomposition is preserved factorwise. Either way N would be reducible on U. This excludes tensor decomposability in the sense required by GS.

## 3. Classification ranges

Use GS Theorem 7.1 on the SL lift, adjusting the scalar back to the specified matrix on U. This gives deleted permutations up to scalar for k=4 (s≥14 and a=2), for k=2 with s≥36, and for k=1 with s≥196. For k>1 the scalar is one by the fixed multiplicity, and a≤4 cannot support a cycle of length six or more. For k=1 use the scalar period argument #126 §1 on the whole reduced datum. No period bound on an N-constituent is needed.

Remaining ranges:

| k | s | a | prime-order witness movement ≤ | order-three witness movement ≤ |
|---|---:|---:|---:|---:|
| 1 | 53–195 | 8 | 7 | 8 |
| 2 | 27–35 | 4 | 3 | 4 |

For the first witness let c be its actual movement. The projective image is almost simple by #127 §3 with two adjustments. Use the **power** in the elementary abelian case: 2(s−2c)² > s² throughout both ranges. Thus its conjugation trace on End(U) is too large for a nontrivial permutation of the lift basis. In the projective centralizer case a scalar multiple of a lift cannot have this trace and be nonscalar. For the product of simple factors use y itself: s−2a > s/2, so the factors cannot be permuted by y. For k=2 apply the same trace bound to every G-conjugate of y on U (they all act in N). Each then fixes the tensor factors. The smaller-factor argument excludes a product since the larger dimension exceeds four. For k=1 use §2 including the exceptional sizes. Thus a simple socle S acts projectively irreducibly.

The minimum numbers of conjugates needed to generate a subgroup containing S are ≥ceil(s/c) and ≥ceil(s/a) respectively, by the fixed-space intersection argument of #126. These are at least 8 and 7. For k=2 the first is at least 9. For k=1 it is at least 9 unless s≤56 and the minimum nonidentity power movement is seven (choose the first witness minimizing movement).

## 4. Socle checks with the extra small range isolated

**Alternating.** The order-three witness gives n≥14 and s≤an/2≤4n by GS Lemma 6.1 for S=A_n. The #126 spin argument gives fixed dimension at least s−2a>s/2 on a lift of a double transposition up to scalar, impossible for its balanced spectrum. For ordinary representations use GT Lemma 3.2(i) as in #128 for n≥15: the two-box floor n(n−3)/2 and the higher floor n(n−1)(n−5)/12 exceed 4n. At n=14 the hook formula, halving exactly the self-conjugate partitions, gives nonstandard nontrivial minimum 77 (script). Handle deleted permutations as in §3.

**When the first bound is at least nine.** GS Table 1 excludes sporadics. GS Theorem 5.1 and Häsä Table 10 with the separate twisted E₆(2) bound exclude exceptional types as in #128 (the large E-type bounds exceed 195). For classical types GS §§3–4 require natural dimension n≥9 except for the even symplectic transvection at n=8. The transvection bound α≤9 alone requires s≤63 for k=1, or s≤27 for k=2. For k=1 the order-three bound rules it out if s≥57, and if s≤56 use the small-degree table check below for the symplectic case. For k=2 the even symplectic minimum is at least 35 by Häsä Table 5, above 27.

For n≥9 and s≤143 use the bounds in #128 §4, with one adjustment. Symplectic rank five at q=3 has degree ≥121, so α ≥ ceil(121/7)>11 already contradicts GS Theorem 4.2. For s≥144, n≥20 by α≥ceil(144/7)=21 and GS Theorem 4.2. The same degree bounds then exceed 195.

**Small table check.** The remaining interval is k=1, 53≤s≤56. Here α≥8. Outside the alternating case, GS §§3–5 and Table 1 leave only classical groups of natural dimension at least eight, exceptional types potentially including F₄, and sporadic socles with α≥8. For the last case the only Table 1 possibility is Fi₂₄′. For the degree check use the irreducible action of the perfect central cover of S (the last derived subgroup of its preimage). The preimage is scalar times that cover. By the corrected Hiss–Malle Table 2, characteristic zero, degrees 53–56, the only listed possibility in these families is 2.O₈⁺(2) in degree 56, indicator +. In particular there is no degree in range for the even symplectic rank-four exception. Here no generic alternating or PSL₂ family is being read off the finite table. The E-types are excluded by their degree bounds. For the orthogonal possibility we need the first bound below nine, so the minimum power movement must be seven.

The indicator gives an invariant nondegenerate bilinear form unique up to scalar. Normalization of the perfect cover implies y is a similitude. Its fixed space exceeds half the dimension, so the multiplier must be one: otherwise that space would be totally isotropic. Its eigenvalue multiset is therefore reciprocal. This is impossible for the 36 connected spectra of minimum seven (exact replay). Indeed for order six a reciprocal moving multiset of size eight containing primitive sixth roots and a different order contains at least two copies in total of order three or at least two of order two. A suitable power then moves at most six. The replay verifies order six in all 36 cases.

## 5. Exact replay and review limits

Run python3 -I evidence/hho/p1/movement_eight.py. The phase enumeration uses the #122 orbit rule with φ(n)≤16 and n≤512. It gives 4398 moving multisets, 3156 with a primitive sixth root and 1030 disconnected among those. The printed D bounds k by divisibility. The code checks the minimum-seven list, hook calculation and arithmetic inequalities. It does not evaluate character tables or prove the classification.

Sources: [GS §§3–7](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT §3](https://ems.press/content/serial-article-files/31824), [Häsä Tables 3–5,10](https://arxiv.org/abs/1112.3941), [Hiss–Malle corrigenda Table 2, pp. 107–108](https://doi.org/10.1112/S1461157000000711). Review requested on the block return, the k=2 constituent, the low-degree table restrictions and self-duality. General P1 remains open.
