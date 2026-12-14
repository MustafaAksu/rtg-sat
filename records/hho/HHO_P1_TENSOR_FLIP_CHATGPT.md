# HHO P1 — Small types, a single pure flip and reduced degrees 270–299

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00105. Base e97e124. Assumes [#147 at 9e0d902](https://github.com/MustafaAksu/rtg-sat/pull/147) and its inputs (#139–142 and #144–146). No adoption or register edit.

**Conditional conclusion.** For the parabolic cup class, a nonsplit (H)-datum has degree at least 300 even after minimal K-block reduction. Use #147 below 270. Here 270≤r≤299, y is a least effective branch entry of movement h≤floor((2r+8)/19)≤31 and N is its normal closure. We have r>9h.

## 1. Counting the common moved letters only once

In a system of l complex blocks of size b≥6, a permutation of deficit D moves at most 2D letters. Its lift of movement h has at most h−bD additional blocks of internal action. For **two conjugates over the same permutation**, the union of their supports therefore has size at most

    2D + 2(h−bD).

The moved letters coincide. Strict inequality with l implies uniqueness by the kernel test of #136 §1. This improves #147 even at r=272, b=8, h=29, D=2, where the former upper bound equals 34 and the new one is 30.

Apply the coarsest moved system proof of #147 §1 with this change. Single swaps satisfy l>3+h−b. For D≥2 the replay checks the strict support inequality, l>(D+1)² and l>2(4D−1). The same primitive minimum-degree input, uniqueness and commutator argument apply through D=5. For imprimitive actions, the orbit budget leaves 12 quadruples, all with two components, l>h, h/2<2b and l/2≥max(5,2(2+h/2−b)). Thus the projection arguments of #147 apply. When linked projections determine a permutation from one side, the full moved-letter sets coincide, so the improved uniqueness test also applies there. Consequently y fixes every block system blockwise.

## 2. Small types and the 270 boundary

Use t types of common multiplicity e and k=te dividing h and r. For k>1 set s=r/k and a=h/k. The two budgets of #139, before imposing tensor conditions, retain 590 of 1236 tuples. All have s>a², giving primitive tensor-indecomposable type action as in #147. We need the deleted permutation alternative. Use GS Theorem 7.1 with Remark (3) at s≥11 and a≤max(2,√s/2), and #141 §4 at s=10,a=1.

For the other survivors use the almost-simple test of #141 §4 on the type stabilizer. The tensor permutation test is immediate since s>a². The elementary abelian case fails since 2(s−2a)²>s² in both rows. A prime-order power gives the following bounds by intersection of fixed spaces.

| Type degree s | a | Required α | Minimum alternating n |
|---|---|---|---|
| 29–35 | 3 | ≥10 | 11 |
| 135–149 | 6–9, s>16a | ≥17 | 18 |

For the first row the nonalternating floors of #141 exceed 35 after imposing α≥10. For the second row use the stronger α≥17 as in #147. In both rows the balanced double-transposition test excludes spin. In the first row hooks at n=11–14 leave no ordinary nonstandard degree and the n≥15 floors suffice thereafter. In the second row ordinary nonstandard n≥19 starts at 152. At n=18 the only rows are (16,2) and (16,1,1). GS Lemma 6.1 requires the witness to be a transposition. The two scalar-adjusted minimum movements are 15 and 16, both above nine.

In particular r=270,k=9,h=27 has (s,a)=(30,3) and requires ten conjugates. The previous shortcut s>16a is unnecessary. The scalar-removal and rationality arguments of #147 now force t=1. Apply #132 §1 at rank two. For ranks 3–29 the script uses the same joint inequalities as #147 §2 with new integer coefficients. Across 1,838,344 local cases the minimum scaled gap is 30236 at scale 10000. This rules out every surviving twist. Optimization only selected the coefficients.

## 3. One pure flip suffices

For k=1 the factorwise tensor and trace inequalities of #147 hold throughout: p+q−2>h for pq=r with p,q≥2, and 2(r−2h)²>r². Equal-factor permutations are excluded for y by the trace bound. The only remaining multiple-simple-factor possibility is r=17²=289 with h=17 or 18 from the two-interchange budget. A nonscalar position costs a multiple of 17 if the other is scalar, while two nonscalar positions cost at least 32. Hence h=17.

Interchanges each cost at least 136 by the trace bound. There are exactly two by product one and 4·136+15·17>586. Ordinary entries each cost at most 586−2·136−16·17=42. Write an interchange in product bases as (C⊗I)F, F the flip. If m is the multiplicity of 1 on C, the fixed dimension is at most

    m + 136 − m(17−m),

by the diagonal and unordered-pair count of #147. C is diagonalizable because the square is C⊗C of finite order. For m<17 the upper bound is at most 137, hence the cost is at least 152. Since 2·152+17·17>586, at least one interchange is conjugate by a product basis change to F.

Fix bases making this one F. As in #147 §3 the index-two subgroup preserving positions has the same projective image H on both factors. It is primitive by the grid argument and the active projection of y moves one direction after scalar adjustment. Its H-normal closure acts irreducibly by projecting N, which excludes tensor decomposability. By GS Theorem 7.1 choose identical deleted-module bases, leaving F unchanged.

An ordinary entry is now λ(P⊗Q) for deleted permutations on 18 letters. Its fixed dimension is at least 247. Each of P and Q must have an eigenvalue of multiplicity at least 15, since otherwise the tensor fixed dimension is ≤14·17. Only 1 can have this multiplicity. If λ≠1 the product of these two fixed spaces alone costs at least 225, impossible. This argument allows two nonscalar positions on ordinary entries other than y. Thus every ordinary entry is rational in these bases. Product one expresses the other interchange as a word in them and F, contradicting exact character field K.

## 4. Simple socle and the two-box budget

The nonalternating bounds of #147 §4 remain sufficient through 299. In particular the unitary dimension-ten minimum is at least 341 and the odd symplectic rank-six floor is 364. The same orthogonal and symplectic exceptions use #144–145. For alternating groups n≥11 exclude spin and deleted actions as before. Ordinary nonstandard degree starts above 299 for n≥27. Hook enumeration at n=11–26 leaves seven rows. Where n<20 the prime witness must be a transposition by GS Lemma 6.1. Branching to S₂ gives minima 75,90,54,66 for (8,4), (7,5), (11,3), (11,1,1,1), above caps 29,31,29,30.

For the three remaining rows use the full tuple. For an effective entry of cost c and letter deficit p we claim

    c ≥ n−10+7p.

The identity permutation costs the full degree, and a swap costs at least n−3. Otherwise let m≥3 letters move, f=n−m and j count swaps. The ordinary trace χ is f(f−3)/2+j or (f−1)(f−2)/2−j as in #146. Independently, on the standard module W of degree n−1 each eigenvalue has multiplicity at most n−p, the number of cycles. On W⊗W a specified product eigenvalue has at most (n−1)(n−p) ordered matches. On Sym²W or the exterior square, at most n−1 diagonal matches need special treatment. Thus the multiplicity is at most (n−1)(n−p+1)/2, also on their two-box constituents. Therefore

    2c ≥ max(r−|χ|, 2r−(n−1)(n−p+1)).

The script checks the claim for every 0≤j≤floor(m/2) and ceil(m/2)≤p≤m−1. Combining 19 effective entries with total deficit ≥2(n−1) gives

| n | Degrees | Required minimum | Available |
|---|---|---|---|
| 25 | 275, 276 | 621 | 558, 560 |
| 26 | 299 | 654 | 606 |

## 5. Replay and limits

Run `python3 -I evidence/hho/p1/tensor_flip.py` from root. Adjacent output includes the exceptional types, arithmetic and certificate gaps. The computations do not verify the inherited external sources. Review requested on §2 type thresholds, §3 single-flip normalization and §4 matching. The single-swap replacement inequality l>3+h−b becomes equality at r=300,b=15,h=32. No existence claim at 300.
