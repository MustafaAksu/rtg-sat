# HHO P1 — Excluding reduced degrees 53 through 89

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00086. Base b124df3. Companion to [#139 at b6222e6](https://github.com/MustafaAksu/rtg-sat/pull/139). No adoption or register edit.

**Claim under the assumptions and arguments of #139.** A nonsplit (H)-datum has degree ≥90 even after minimal K-block reduction. Only the parabolic cup class is meant. The interval proof below does not require the earlier movement ladder or a sixth eigenvalue. The conclusion below 53 uses #139.

## 1. Why a least entry preserves complex blocks

On the reduced datum of dimension 53≤r≤89 take a least-movement effective branch entry y. As in #139, 2≤h=rank(I−y)≤floor((2r+8)/19)≤9 and h²<r. Let N be its normal closure. Each complex block system has block size b≥6 by HCG hcg-v0.6 §6.24(b).

Suppose y permutes blocks. It induces exactly one swap since h<2b. Put l=r/b. Then b≤h and l>h. The square lies in the block kernel and moves at most h dimensions. Every nonidentity kernel element acts nontrivially on **every** block: its normal closure preserves all blocks individually and the Galois argument of #136 §1 gives the same positive moving fraction on each. Thus y²=1.

The swap costs b on the two exchanged blocks, since its return is the identity. Its action on the other blocks need not be trivial. A conjugate with the same induced swap has identity action except on its pair and at most h−b further blocks. The product of two such conjugates belongs to the block kernel and fixes at least one block pointwise since l>2+2(h−b) (l>h and h<2b−1). Hence those two conjugates coincide. Here the block kernel is normal, so the same uniqueness holds for each edge in the conjugacy class.

For disjoint swaps, conjugation preserves the induced swap, so uniqueness implies that the lifts commute. For two swaps sharing a letter, conjugating one by the other gives the unique lift in the class of the third swap. In particular the braid relations hold.

The graph of the swaps has complete connected components by conjugation. The induced action of N is the product of the symmetric groups of these components. Taking adjacent swaps in each component, the involution, braid and commuting relations give a section by the Coxeter presentation. It contains every conjugate by uniqueness of the lifts. Thus N itself is this product.

By K-primitivity the distinct irreducible N-types are Galois transitive over K (#136 §1). Since N is a product of symmetric groups, all its irreducible characters are rational. Hence the restriction to N is isotypic.

Choose a connected component containing an edge, of size j≥2. The sum of its blocks is an N-submodule induced from one block for the stabilizer S_{j−1} × P in S_j × P, where P is the product of the other factors. Every irreducible constituent on that block is a tensor product. Inducing it keeps the P-factor and gives at least two distinct irreducibles on S_j by the ordinary branching rule: add a box to the first row or create a last row. This contradicts isotypy. No triviality of the residual action was assumed.

## 2. Type budgets

Use #139 §§1–2. The t distinct N-types have multiplicity e, degree s and k=te divides both h and r. The movement on a type is a=h/k. The type stabilizer acts projectively irreducibly, primitively and tensor indecomposably because N fixes the blocks individually and h²<r. For k>1 the necessary bounds are

    2r+8 ≥ 19h + 2(t−1)(es−h)    if t>1,
    2r+8 ≥ 19h + (e+1)(s−h)      if t=1.

Of 278 tuples, 96 survive. All have s≥11 and a≤2. GS Theorem 7.1 with Remark (3) therefore gives the deleted permutation action projectively. The scalar is trivial for every conjugate of y on the type since s−a>(s+1)/2. As in #139, rational traces on N force t=1. In every surviving single-type case h=k. Thus we have an honest representation A of dimension k twisted by the deleted permutation module W of dimension s. The remaining pairs are

| k | s |
|---|---|
| 2 | 27–44 |
| 3 | 19–29 |
| 4 | 16–22 |
| 5 | 15–17 |
| 6 | 13–14 |
| 7 | 12 |
| 8 | 11 |

Rank two fails [#132 §1](HHO_P1_TWO_BY_B_PERIOD_CHATGPT.md). The next argument handles all other rows.

## 3. A higher-rank period and cost test

Write uⱼ=rank(I−Aⱼ) and δⱼ=k minus its largest eigenvalue multiplicity. Put U=Σuⱼ and D=Σδⱼ. Irreducibility of A and the two Euler inequalities on A and its traceless endomorphisms give U≥2k and D≥k+1 as in #139.

For a letter stabilizer J, the sum A⊕(A⊗W) is induced from A restricted to J. There are no J-invariants by reciprocity. Its total multiplicity dimension is 8+U−2k. On the intermediate curve of genus γ with v nontrivial local monodromies for this restriction, Euler gives

    8+U−2k ≥ 2k(γ−1)+v.

Stability follows since the multiplicity dimension is positive and each local movement ≤k. Apply the flat direct-summand factorization of #132 §1, which uses finite monodromy and works in any rank. The period rank is at most 3γ−3+v≤5+U+(3−2k)γ≤5+U. Thus dominance requires U≥11.

Each entry costs at least k. For u>0 the excess above k is at least

    C(u,δ) = max(sδ, su if 2u≤k else ceil(k(s−1)/2)) − k.

Indeed each W-eigenvector costs at least δ. If 2u≤k then 1 is a largest eigenvalue of A and δ=u. Otherwise each nonidentity eigenvalue of W has multiplicity ≤(s+1)/2. If the identity multiplicity f in W is larger than this bound, the fixed dimension is at most (k−u)f+u(s−f)≤ks/2. If f is smaller or equal, the fixed dimension is at most k(s+1)/2. In all cases 0≤δ≤min(u,k−1), and δ<u implies k−δ≤u.

The total excess is at most B=2ks+8−19k. For every listed s and each admissible pair the script verifies 2C≥αu+βδ with the following nonnegative coefficients. It also checks α max(11,2k)+β(k+1)>2B. This rules out every row.

| k | α | β |
|---|---:|---:|
| 3 | s−5 | 0 |
| 4 | s−4 | 4 |
| 5 | 7 | 2s−18 |
| 6 | 8 | 2s−20 |
| 7 | 9 | 0 |
| 8 | 6 | 0 |

## 4. Single constituent

For k=1 the scalar deleted argument of #139 §3 works unchanged. For the other cases use #139 §4. Here r>8h, 2(r−2h)²>r² and r>h². Hence the projective image is almost simple and the prime-order witness requires α≥9. The same nonalternating floors exceed 89 (the odd symplectic rank-five minimum is 121). The five-commuting Sp₈(2) certificate of #139 would require r≤9h−4, impossible.

For alternating groups n≥10 the double-transposition construction of #139 §5 costs at most 2h, excluding spin since 2h<r/2. For ordinary nonstandard degrees n≥15 the minimum is at least 90 by GT Lemma 3.2(i) and the two-box degrees. For n=10–14 the hook replay leaves eight rows. In addition to the subset differences of #139, use the coefficient of Tʲ in (1+T)^(n−3)(1−T)² on the jth exterior power of the standard module. Every scalar double-transposition movement exceeds 2 floor((2r+8)/19).

## 5. Checks and scope

Run `python3 -I evidence/hho/p1/degree_ninety.py`. The output gives the complete surviving intervals before the type-rationality test, cost gaps and eight ordinary rows. Two dynamic programs cross-check the affine inequalities by minimizing cost and maximizing U at bounded cost, using the same relaxed local options. These checks do not certify the classification inputs. External inputs as in #139, plus the ordinary branching rule in §1. Review requested especially on the swap argument and the higher-rank period test. No exclusion at degree 90 is asserted.
