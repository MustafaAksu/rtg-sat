# HHO P1 — Joint Euler and permutation bounds in degrees 90–109

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00088. Base b124df3. Depends on [#139 at b6222e6](https://github.com/MustafaAksu/rtg-sat/pull/139) and [#140 at 90c6aa9](https://github.com/MustafaAksu/rtg-sat/pull/140), including their external hypotheses. No register or adoption change.

**Conditional conclusion.** A nonsplit (H)-datum has degree at least 110 also after minimal K-block reduction. This refers to the parabolic cup class only. Degrees below 90 use the two preceding proposals. The new interval does not assume a sixth-root witness.

## 1. Block and tensor boundaries

Take reduced degree 90≤r≤109, a least effective branch y, movement 2≤h≤floor((2r+8)/19)≤11 and normal closure N. Here r>9h but h²<r need not hold.

Any nontrivial permutation of complex blocks of size b≥6 would be a single swap, since h<2b. The number l=r/b satisfies l>2+2(h−b) for every possible b≤h dividing r. The kernel lemma of #140 §1 applies. In detail, y² belongs to the block kernel and acts identically on at least l−2−(h−b)>0 blocks, so y²=1. Two lifts of the same swap in the conjugacy class agree by applying the same kernel test to their product. As in #140, uniqueness gives the Coxeter relations and N is a product of symmetric groups. Rationality then forces isotypy, contradicted by branching from a point stabilizer. This uses the support test in place of l>h.

Use t types, multiplicity e, k=te dividing h and r, degree s=r/k and movement a=h/k as in #139. Primitivity of the projective type action follows from blockwise preservation. For k>1 we have s>a², hence tensor indecomposability as before. For k=1 a preserved tensor product of dimensions p,q≥2 has p+q−2>h, so two nonscalar factors are impossible by the eigenvalue matching argument of #136 §2. A scalar position persists under conjugation and contradicts irreducibility of N.

## 2. Reduction of the multiple-constituent cases

For k>1 we have s≥h, allowing equality. Apply #139 §2 including the traceless endomorphism bound. Of 227 tuples the two budget inequalities retain 91. For s≥11 every survivor meets a≤max(2,√s/2), so GS Theorem 7.1 with Remark (3) gives projectively deleted permutation. The only smaller degree is **s=10, a=1**. Section 4 handles this separately without applying that theorem below its threshold.

Once the type action is projectively deleted, s−a>(s+1)/2 eliminates the scalar on each conjugate of y. Rationality on all products forces t=1 as in #139. The remaining representation is A⊗W with A honest of rank k, W deleted on s+1 letters and h=k. For k=2 apply #132 §1. For k≥3 the ranges are in §3.

## 3. A joint test for higher-rank twists [ALG plus the period bound]

For each effective entry write u for movement on A, m₁≥m₂≥… for multiplicities of its distinct nonidentity eigenvalues, and E=k²−(k−u)²−Σmᵢ² for movement on the traceless endomorphisms. Let p be the cycle deficit on the letters. The following four lower bounds hold simultaneously:

    number of entries ≥19,   Σu≥max(11,2k),   ΣE≥2(k²−1),   Σp≥2s.

The second uses the rank-k direct-sum period factorization in #140 §3 and Euler on A. The third is Euler on the invariant-free conjugation action on traceless endomorphisms. The last follows from Riemann–Hurwitz since W is irreducible, so the permutation action is transitive.

On W the identity has multiplicity f=s−p. Each nonidentity eigenvalue occurs at most f+1 times, the number of cycles. To maximize matches with the list m, distribute the p available slots in decreasing weight order, at most f+1 per weight. This relaxes the actual permutation constraints. Thus branch cost c satisfies

    c ≥ max(k, ks − (k−u)f − Σᵢ mᵢ min(f+1, max(0,p−(i−1)(f+1)))).

The first term uses h=k. The following integer certificates give 100c≥A₀+B₀u+C₀E+D₀p in every local case. Coefficients were selected by linear optimization, then rounded down and checked in integers. The last column is the minimum, over the indicated s, of

    19A₀ + max(11,2k)B₀ + 2(k²−1)C₀ + 2sD₀ − 100(2ks+8).

| k | s | A₀ | B₀ | C₀ | D₀ | minimum gap |
|---|---|---:|---:|---:|---:|---:|
| 3 | 30–36 | 290 | 1350 | 340 | 10 | 4120 |
| 4 | 23–27 | 288 | 428 | 264 | 112 | 1748 |
| 5 | 18–21 | 350 | 416 | 129 | 150 | 1918 |
| 6 | 15–18 | 355 | 107 | 103 | 244 | 1623 |
| 7 | 13–15 | 411 | 147 | 61 | 288 | 2563 |
| 8 | 12–13 | 433 | 160 | 43 | 366 | 4121 |
| 9 | 10–12 | 452 | 115 | 26 | 447 | 3146 |
| 10 | 10 | 550 | 96 | 19 | 450 | 4332 |

The verification loops through u=0,…,k, all partitions of u and p=0,…,s, excluding only u=p=0 since the entry is effective. All 15,710 checks pass. Positivity contradicts total branch cost 2ks+8. No numerical optimizer is needed for verification.

## 4. Single constituent and the exceptional type of degree ten

Work on a type of dimension s with (s,a)=(r,h) for k=1 or (10,1) from §2. A scalar deleted action is excluded by #139 §3 for k=1. In degree ten we only need to force the deleted alternative.

As in #139 §4, 2(s−2a)²>s² rules out an elementary abelian minimal projective normal subgroup. For multiple simple factors, a nontrivial factor permutation by any conjugate of y has absolute trace at most s/2, below s−2a. For j equal factors of dimension b, a nonscalar position then costs ≥b^(j−1). This exceeds a except possibly j=2, b=10, r=100, h=10. There the full image must permute the factors by minimal normality. At least two branch entries interchange them by the product-one relation. Each has absolute trace ≤10 by the tensor swap formula, hence movement ≥45. This would cost at least 90+17·10>208. Thus the projective image has a simple socle acting irreducibly.

The prime-order power test gives α≥ceil(s/a)≥10. Apply the GS and Häsä bounds in #139 §4. For nonalternating groups the natural dimension-eight transvection exception has α≤9. All remaining admissible degree floors exceed 109, including the odd symplectic minimum 121.

In the alternating case n≥11. The double-transposition argument of #139 §5 gives movement ≤2a up to scalar, excluding spin. Ordinary nonstandard degrees at n≥17 exceed 109 by GT Lemma 3.2(i) and the two-box calculation. The hook replay conservatively includes n=10. It finds no degree ten outside trivial and deleted modules, and yields the following for the large interval.

| Partition | Degree | Minimum scalar-adjusted double-transposition movement | Cap |
|---|---:|---:|---:|
| (6,4) | 90 | 38 | 18 |
| (13,2) | 90 | 22 | 18 |
| (13,1,1) | 91 | 24 | 20 |
| (14,2) | 104 | 24 | 22 |
| (14,1,1) | 105 | 26 | 22 |

All fail, using the subset differences and exterior square traces of #139. This proves the required reduction for both cases.

## 5. Replay and limits

Run `python3 -I evidence/hho/p1/joint_budget.py` from root. Adjacent output checks the interval arithmetic, local certificates and ordinary rows. As in #139 and #140 the external group bounds and period hypotheses remain conditional. Review requested on §1 support, §3 matching, §4 small type and tensor swap. At 110 the budget permits h=12, so two units of permutation deficit on six-dimensional blocks become affordable when the degree is divisible by six. No result for the next interval is claimed.
