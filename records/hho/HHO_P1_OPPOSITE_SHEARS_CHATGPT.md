# HHO P1 — A symplectic transvection bound and degrees 121–150

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00093. Main b124df3. Section 1 is independent of HHO and classification inputs. The interval argument assumes #139–142 and their external bounds. No adoption or register change.

## 1. Opposite shear groups [ALG]

Let a complex projective representation of PSp(2m,q) of degree r>1 be irreducible. In every scalar lift of a nonidentity symplectic transvection, movement c satisfies **8c≥r**. Here q is any prime power. Pull back along Sp → PSp. Movement is rank(I−T) for the chosen lift T.

Suppose 8c<r. Fix the nonzero transvection parameter λ, with convention Tᵥ(x)=x+λB(x,v)v for the alternating form B. All nonzero v give conjugate elements for this fixed parameter. Choose their lifts by conjugating the given lift. Normalization is unique because 1 has multiplicity r−c>r/2. Set the lift at v=0 to I.

**One Lagrangian.** For v in a fixed Lagrangian X these lifts commute. Indeed conjugating one by another preserves its projective class and majority eigenvalue. Each lift has finite order because a power is scalar with eigenvalue 1. In a common eigenbasis let F(v) be the eigenvalue on one basis vector, a function on the additive group X with F(0)=1.

For any x,a,b,d in X the alternating product of the lifts indexed by the eight vertices x+ε₁a+ε₂b+ε₃d, with exponent (−1)^(ε₁+ε₂+ε₃), is scalar. In the natural finite-field action these shears multiply by adding their off-diagonal matrices ±λvvᵀ. Every entry is quadratic in v, so its third additive difference vanishes even in characteristic two. The scalar is 1: the eight lifts have common fixed dimension ≥r−8c>0. Thus all third multiplicative differences of F are trivial.

A nonconstant function with this difference property and F(0)=1 differs from 1 on at least a quarter of X. Write ΔₐF(x)=F(x+a)/F(x). If some second difference is nontrivial, it is a constant other than 1, so the corresponding first difference is nontrivial on at least half of X (the support and one translate cover X). That support is contained in the union of the support of F≠1 and one translate. If every second difference is trivial, a nontrivial constant first difference gives at least half directly.

Double counting the nonidentity eigenvalues over X now bounds the codimension of the common fixed space by 4c(1−1/|X|). The same argument on an opposite Lagrangian Y gives a nonzero common fixed vector for both families, as their codimensions sum to less than r.

**Generation.** In the natural group the transvections with this λ and v in X generate all upper symmetric shears. Squares span the field additively: squaring is bijective in even characteristic and every element in odd characteristic is a difference of squares. Rescaling v gives arbitrary coefficients of vvᵀ. Basis vectors and their pairwise sums then span all symmetric matrices. The opposite family gives the lower shears.

Together these groups are transitive on nonzero vectors (x,y): for x≠0 a symmetric matrix can send x to any prescribed vector, by specifying the first column in a basis starting at x, with the output in the dual basis. Thus one can prescribe y, then with y nonzero prescribe x, then set y to zero. Start with an upper shear if x=0. Conjugating gives transvections in every direction and with every parameter. These generate Sp: after aligning the first basis vector e by transitivity, align its partner f′ to f by a transvection along f−f′ if B(f′,f)≠0. If the pairing is zero, use f+e as an intermediate partner. All differences are orthogonal to e. Recurse on the orthogonal complement of this pair. The common fixed vector therefore gives a projectively invariant line, a contradiction.

For (m,q,r)=(5,3,121) the bound requires c≥16. The least branch budget allows at most 13. No Weil character or cover table is required.

## 2. Conditional interval claim

Under [#139](https://github.com/MustafaAksu/rtg-sat/pull/139), [#140](https://github.com/MustafaAksu/rtg-sat/pull/140), [#141](https://github.com/MustafaAksu/rtg-sat/pull/141) and [#142 at bebd3ee](https://github.com/MustafaAksu/rtg-sat/pull/142), a nonsplit (H)-datum needs reduced degree **at least 151**, for the parabolic cup class. Below 121 use those proposals.

For 121≤r≤150 choose a least effective branch y with movement 2≤h≤floor((2r+8)/19)≤16. Write N for its normal closure. Here r>9h. We first exclude permutation of complex blocks, retaining the kernel test of #142: every nonidentity kernel element acts nontrivially on every block, with equal movement, also in coarsenings.

### 2.1. Residual action in the deficit-two case

Let b≥6 be block size and l=r/b. The deficit is at most two since h<3b. A single swap is impossible by #141 since l>2+2(h−b) whenever b≤h divides r. At deficit two put w=h−2b. The replay checks l>2(4+w) and l>14.

For a primitive permutation image use Jones Proposition 6.1 as in #142 to obtain A_l. The conjugates of y have support ≤4+w, counting nonidentity action on setwise fixed blocks. Two over the same permutation coincide by the kernel test. Even permutations on the complement of the moved letters centralize the permutation and hence their lifts centralize y by this uniqueness. Transitivity there and one untouched block imply every complementary block is untouched. Apply #142 §1 with support bound four, valid since l>14.

In the imprimitive case y fixes any proper grouping blockwise: at most one coarse swap is affordable and was excluded above. The equal-movement argument of #142 forces two halves with a swap in each and h even. Put d=h/2−b. The replay checks 4d<2b. The graph on each half is connected as in #142: any further partition by connected components would have more than two equal-movement components, each costing ≥b.

Here the two swaps can have residual action. On the first half each conjugate operator A differs in rank by at most d from a pure swap A₀ on its pair. Indeed keep the map in one direction and take its inverse in the other, acting identically elsewhere. The rank difference is the movement of the return plus that on the fixed blocks, exactly d. For two conjugates with disjoint first-half swaps the replacements commute, so

    rank(AB−BA) ≤ 2 rank(A−A₀)+2 rank(B−B₀) ≤ 4d.

This is the first-half movement of the commutator. Its second-half movement is identical by the coarse kernel test. Thus the second-half swaps cannot meet in one letter, which would cost ≥2b.

As in #142 the image of N on the letters is subdirect on the two symmetric groups of degree l/2. If the first projection had nontrivial kernel it would contain the alternating group on the second half. Then an arbitrary second-half swap could be paired by conjugation with a fixed first-half edge, contradicting the disjoint-edge conclusion. The first projection is injective. Lifts over each first-half swap are unique in the conjugacy class by l>2(4+w). Each squares to identity by the kernel test. The Coxeter and branching contradiction of #142 now applies.

### 2.2. Multiple types

With t types, common multiplicity e, k=te>1, s=r/k and a=h/k, we have s>a². The type stabilizer and the two budgets of #139–142 give 507 tuples before and 231 after the first tests. All survivors satisfy the GS Theorem 7.1 threshold or (s,a)=(10,1), covered separately by #141 §4. As before the projectively deleted action forces t=1 by rationality on N. Apply #132 §1 at rank two.

For k=3 through 15 use the joint certificate of #141 §3. The lower bound c≥k remains valid when h=2k since c≥h. Every one of 67,309 relaxed local options satisfies 100c≥A+Bu+CE+Dp for the integer coefficients in the script. Here u is movement on the rank-k factor, E on its traceless endomorphisms, p the permutation deficit. The minimum over surviving s of

    19A + max(11,2k)B + 2(k²−1)C + 2sD − 100(2ks+8)

is positive at each k, with global minimum 100. Optimization was used to find coefficients only. Integer replay proves the inequalities.

### 2.3. Single constituent

For k=1 use #141 §4. A preserved tensor product costs at least p+q−2>h if both factors are nonscalar. In the multiple-simple-factor case the unequal-to-square perfect power here is 125=5³, with single-position cost ≥25. In the square cases 121 and 144 a single-position cost can fit only for h≥√r. Then at least two factor interchanges cost together ≥r−√r and the remaining entries cost ≥17h, exceeding 2r+8. Also 2(r−2h)²>r². Thus the same almost-simple reduction gives α≥10 on a prime-order power of movement c≤h.

For nonalternating socles the GS and Häsä bounds of #139–142 require classical natural dimension ≥10. Linear and unitary floors exceed 150. Even orthogonal rank five starts at 155 or 151, higher ranks and odd orthogonal groups in odd characteristic exceed 150. Even-field symplectic rank five starts at 155. Odd-field symplectic rank five can meet α≥10 only on a transvection by GS Theorem 4.3. Section 1 excludes this since 8c≤8h<r. Higher symplectic ranks have degree above 150. Use the exceptional-cover conventions of #130 and #137.

For alternating socles n≥11, spin is excluded by the balanced double-transposition argument of #139. The deleted case fails the scalar period test there. Ordinary nonstandard degrees for n≥19 are at least 152 by GT Lemma 3.2(i) and the two-box degrees. For 11≤n≤18 GS Lemma 6.1 forces the prime-order witness to be a transposition since a non-transposition has α≤n/2≤9. Hook enumeration leaves five rows.

| Partition | Degree on A_n | Minimum scalar-adjusted transposition movement | Cap |
|---|---:|---:|---:|
| (6,5) | 132 | 42 | 14 |
| (6,1,1,1,1,1) | 126 | no extension | 13 |
| (6,6) | 132 | 42 | 14 |
| (16,2) | 135 | 15 | 14 |
| (16,1,1) | 136 | 16 | 14 |

For the self-conjugate partition an odd permutation exchanges the inequivalent constituents. Even a projective intertwiner is impossible, since the scalar discrepancy on A_n would be a linear character of a perfect group. Otherwise use the ordinary extension up to scalar. For (n−j,j) subtract fixed subset counts of sizes j and j−1 using (1+T)^(n−2)(1+T²). Use the exterior square of the standard module on the last row.

## 3. Replay and scope

Run `python3 -I evidence/hho/p1/opposite_shears.py` from root. The output covers interval arithmetic, joint bounds and hook tests. Section 1 is a proof independent of the computation. The source checks of #130 and #137 do not certify these applications. Review requested on the normalized third differences, the residual commutator argument and the alternating extension test. No claim at degree 151.
