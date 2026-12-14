# HHO P1 — A coarsening budget and the 16 by 16 tensor boundary

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00102. Base e97e124. Companion to [#146 at 75e076b](https://github.com/MustafaAksu/rtg-sat/pull/146) and its prerequisites (#139–142, #144–145), with the same external assumptions. No adoption or register change.

**Conditional result.** A nonsplit (H)-datum needs degree ≥270 after minimal K-block reduction, hence also before reduction. The class here is the parabolic cup class. Use the preceding proposals below 200. Neither a sixth eigenvalue nor any lifting to a polarization discriminant is assumed.

## 1. A budget on orbit components [ALG]

Work on the reduced degree 200≤r≤269. Choose a least-cost effective entry y, with movement h, and let N be its normal closure. Then 2≤h≤floor((2r+8)/19)≤28 and r>9h. Consider a complex block system moved by y, with l letters of size b≥6. If any exists, choose one with the fewest letters among moved systems. Write D for the cycle deficit of y, so 1≤D≤4. Its support, counting internal action, has size ≤2D+h−bD.

If the letter action is imprimitive, every proper grouping is fixed blockwise by y by minimality, hence also by N. Let q≥2 be the number of N-orbits on letters. These components are permuted transitively by G. They see the same movement h/q by the Galois argument of #136 §1. In particular q divides l,h and qb≤h since at least one component contains a moved pair.

Apply the permutation budget of #139 §2 to **these q orbit components**. Each positive deficit d costs at least d·r/q, and all entries cost at least h. Riemann–Hurwitz gives total deficit at least 2(q−1). Thus

    2r+8 ≥ 19h+2(q−1)(r/q−h).

If r/q<h the displayed inequality already follows from the baseline. At r=200, h=20, b=10 the only disconnected possibility q=2 would require 408≥540. No unused letter in the opposite component is needed.

Over the entire interval only 14 quadruples (r,h,b,q) survive this necessary test. All satisfy

    q=2,   l>h,   h/2<2b,   m=l/2≥max(5,2M),   M=2+h/2−b.

Thus there is at most one swap on each component. Both projections are full symmetric groups since the components are N-orbits and the generators project to transpositions or identity. If D=1 the other component has a nonempty proper internal support (h/2<m). Conjugate by a product of lifts of swaps on that component, replacing one such letter with an unused one while preserving the first permutation. These lifts exist because each generator moves letters on just one side. The conjugates coincide by the kernel test since l>3+h−b leaves a common unused letter. This contradicts the support change.

For D=2 every generator swaps a pair on each side. Apply #146 §1: if the first projection has nontrivial kernel in the two-coordinate letter image, it contains 1 × A_m. One can then conjugate so the first supports are disjoint (m≥2M), but the second swaps meet in one letter, contradicting equal commutator movement on the two components. Hence the second permutation is determined by the first. Uniqueness of the lifts follows from l>2(4+h−2b), and the symmetric-group and branching contradiction of #146 applies.

For a primitive letter action a single swap is excluded by the connected case of #146 since l>3+h−b. For D≥2 the integer replay gives

    l>(D+1)²,   l>2(2D+h−bD),   l>2(4D−1).

The Liebeck–Saxl input of #146 thus forces A_l. The same support argument there works also for D=4: lifts over the same permutation agree, complementary action vanishes, and conjugating to intersect in one moved letter gives a 3-cycle commutator of support ≤4D−1. Apply #142 §1. This eliminates every moved block system.

## 2. Multiple constituents

With t distinct N-types of multiplicity e put k=te, s=r/k, a=h/k. For k>1 apply the two budgets of #139 before any tensor test. There are 2330 tuples and 1075 survivors, all with s>a² and s≥10. The same type argument as #146 applies. Use GS Theorem 7.1 at s≥11 with a≤max(2,√s/2), and #141 §4 at s=10,a=1. In the other cases s>16a, s≤134, so the prime-power conjugate threshold is ≥17. The nonalternating exclusions of #146 apply. Alternating degree n≥18 forces ordinary nonstandard degree ≥135, with spin excluded as before. Thus every type action is projectively deleted. Rationality on N forces t=1 since s−a>(s+1)/2.

Use #132 §1 for rank two. At ranks 3–26 the replay tests all distinct surviving (k,s), using c≥k even when h>k. As in #141 §3 the supplied nonnegative integer weights verify

    10000c ≥ A+Bu+CE+Dp,
    19A+max(11,2k)B+2(k²−1)C+2sD > 10000(2ks+8).

Here c is movement on the tensor, u on its rank-k twist, E on traceless endomorphisms and p the letter deficit. The 1,576,263 local cases give minimum scaled gap 44000. The optimizer was used only to find the weights. Replay uses integer arithmetic.

## 3. The square tensor boundary

For k=1, N is irreducible, so G is primitive. In a preserved two-factor tensor product p+q−2>h for pq=r, p,q≥2, making two nonscalar positions impossible. A persistent scalar position contradicts irreducibility of N. The minimal normal subgroup argument of #139 applies, with 2(r−2h)²>r². For j≥3 equal factors of size b the single-position cost b^(j−1) exceeds h. For two factors of size b=√r a factor interchange has trace modulus ≤b and costs ≥(r−b)/2. At least two branch entries must interchange factors by transitivity on the simple factors and product one. The least entry cannot interchange them and must have h≥b. The only case with r−b+17h≤2r+8 is (r,b,h)=(256,16,16).

**Claim at equality of the least cost and the factor size.** The tuple has exactly two interchanges and 17 other entries. Indeed four interchanges cost too much and 20 entries with two interchanges already cost ≥528>520. Each interchange costs ≤128, each ordinary entry ≤24.

Write an interchange as (A⊗B)F, where F is the flip. By independent basis changes it is equivalent to (C⊗I)F with C conjugate to AB. The square is C⊗C in these coordinates, so C has finite order. With m eigenvalues equal to one counted with multiplicity, the fixed dimension is at most

    m + 120 − m(16−m).

The diagonal tensors contribute m and each unordered off-diagonal pair contributes at most one, with mixed pairs contributing zero. This is below 128 unless m=16. Consequently both interchanges are conjugate to pure flips. Fix bases making the first one F.

Let G₀ be the subgroup preserving factor positions. Its two projective images coincide in these bases by F-conjugation. Call the common image H. It is irreducible because N⊂G₀ is irreducible on the tensor. A permuted decomposition on one factor would give a permuted grid for G, so H is primitive. The least entry acts projectively in one factor only, with scalar-adjusted movement one there, by p+q−2=30>16. The normal closure of this projective element in H acts irreducibly: the projection of N onto the active factor is exactly that closure, since conjugation outside G₀ takes the active position to the other factor. A proper tensor splitting preserved factorwise by H would force this rank-one witness to be scalar in at least one position by the eigenvalue array, contradicting that irreducibility. Hence GS Theorem 7.1 on the finite SL lift gives a projectively deleted action of degree 16.

Choose the same deleted-module basis on both factors, retaining F. Every ordinary entry has at most one nonscalar position since its cost is ≤24<30. Its cost is a positive multiple of 16, hence 16. It therefore acts as an actual deleted permutation on one factor: the fixed multiplicity 15 there rules out a nonidentity scalar by the permutation multiplicity bound. These entries and F are rational. The second interchange is their word by the product-one relation. Thus all character values are rational, contradicting exact field K. This disposes of the square case without a census of tensor subgroups.

## 4. Simple socle

As in #145–146 the prime-order conjugate threshold is ≥10. For clarity, the nonalternating bounds in this larger interval use the following details.

- Use GS §§3–5, Table 1 and Häsä Tables 3–5 and 10 with the same cover exceptions. Linear and unitary natural dimension ≥10 have floors above 269 (unitary already ≥341). Higher orthogonal and symplectic ranks remain above 269, including odd-field symplectic rank six at 364. For symplectic rank five use #144 §1 and GS Theorem 4.3.
- For orthogonal dimension ten use GS Theorem 4.4 and #145 §1 in the binary case. For q≥4 the split D₄ restriction of #145 suffices. At q=3 its floor 260 alone would not suffice. Use the actual D₅(3) floor (3⁵−1)(3⁴−1)/8=2420 or the twisted floor 2376 in Häsä Table 5, with no exceptional cover at either group. Odd orthogonal characteristic-two types use the symplectic identification.

For alternating groups n≥11 use the scalar deleted and balanced spin exclusions of #139. At n≥25 the nonstandard floors start at 275. Hook enumeration with transposition of partitions and self-conjugate halving leaves ten ordinary cases for n=11–24. For n<20 the prime witness has to be a transposition by GS Lemma 6.1. Recursive branching down to S₂ gives scalar-adjusted minima 63,84,44,55 respectively for (8,2,1), (7,1,1,1,1), (10,3), (10,1,1,1). These exceed their caps 24,22,22,23.

Only the two ordinary two-box modules at n=22,23,24 remain. For each effective branch of permutation deficit p the cost satisfies

    2c ≥ n+9+(n−15)p.

For identity permutation a nontrivial scalar costs r. A swap costs at least n−3. For m≥3 moved letters put f=n−m and let j count swaps among the cycles. At either trace f(f−3)/2+j or (f−1)(f−2)/2−j the replay checks r−|trace|≥2(n−3)+(n−15)(m−2). Use p≤m−1. Summing by transitivity, Riemann–Hurwitz and at least 19 effective entries gives the following contradictions.

| n | Degrees | Twice required minimum | Twice available |
|---|---|---:|---:|
| 22 | 209, 210 | 883 | 852, 856 |
| 23 | 230, 231 | 960 | 936, 940 |
| 24 | 252, 253 | 1041 | 1024, 1028 |

## 5. Replay and limits

Run `python3 -I evidence/hho/p1/coarse_budget.py` at root. Adjacent output lists survivors and exact gaps. The replay checks finite arithmetic, not the imported classification or period arguments. Review requested on the coarsest moved system, §3 factor action and the enhanced two-box bound. At r=270 the simple threshold s>16a used in §2 fails for k=9,h=27,s=30. No existence at 270 is asserted.
