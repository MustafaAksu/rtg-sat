# HHO P1 — A block-kernel bound and movement seven

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00061. Base ceb0561. Assumes the conditional results of #125, #126 r2 and #127 at 181dfde, with the classification inputs below. No register or adoption change.

## 1. Scope

For a nonsplit (H)-candidate, assume the source-conditional R1 bound r ≥ 53 after minimal K-block reduction, HCG hcg-v0.6 §§6.24(b), 6.25(c), #122 and the inputs above. An element having a primitive sixth root as an eigenvalue must then have movement at least eight. This does not assert a lower bound of eight for arbitrary branch elements.

Take a putative element of movement seven. It cannot permute blocks in the minimal K-reduction because their size is at least 53. On a block retaining the sixth root its restriction y has movement exactly seven by #127 on the reduced datum. Write G for the K-primitive image on this block of degree r. G is finite and absolutely irreducible. The period map of the reduced datum is dominant.

## 2. A general bound for the kernel of a complex block action [ALG]

Suppose G has a system of l complex blocks of dimension b, so r=lb. For every nonidentity z in the kernel of this permutation action,

$$
\operatorname{rank}(I-z)\ge l.
$$

Indeed the normal closure N of z preserves the blocks individually. As in #125 §2, the distinct complex N-types are transitive under Galois over K. Otherwise the isotypic projectors summed over each Galois orbit give a proper K-system permuted by G. The multiplicities of the types are equal by irreducibility. Every irreducible N-summand therefore sees the same positive movement of z, since the eigenvalue one is rational and z is nonidentity. There are at least l summands counting multiplicity, by decomposing each invariant block. This proves the inequality even if the complex blocks themselves have no K-descent.

Consequently, if an element has movement m with m² < r and permutes blocks nontrivially, then b ≤ m by the cost of a cycle, so l > m. Its permutation order must equal its full order: raising to permutation order lands in the kernel and cannot increase movement. If its order is divisible by six, the permutation must pay at least three units of cycle deficit (a 2-cycle and a 3-cycle, or more). Thus m ≥ 3b. In the present setting b ≥ 6 by the complex profile of the induced-period bound. For m=7 we have 49 < r and 7 < 18. Hence y fixes every block of every complex block system individually.

## 3. Primitive and tensor reductions

By #122, the graph of distinct eigenvalues of y joined by prime-power ratios is connected. As y fixes a nonzero vector, its moving eigenvalues cannot all have order six. A power can kill one moving order and retain another. Some prime-order power therefore has movement at most six.

Apply the Galois argument again to the normal closure of y. The number of irreducible summands counting multiplicity divides both seven and the multiplicity of the chosen K-rational primitive sixth root. The latter is between one and six. Hence the closure acts irreducibly. Section 2 now excludes imprimitivity. In a preserved two-factor tensor product the larger factor has dimension at least eight. In every conjugate of y the smaller factor would have to be scalar, since otherwise each column of the eigenvalue product array contributes at least one moving direction. This contradicts irreducibility of the closure.

**Reusable criterion.** The same reductions work in this reduced (H) setting for any movement m satisfying m² < r, m < 3b for every proper complex block size b, and gcd(m, multiplicity of the selected primitive sixth root) = 1. If some nonidentity power moves at most √r/2 dimensions, GS Theorem 7.1 then gives deleted permutations up to scalars, excluded by #126 §1. In particular for prime m < 18 with r ≥ 4(m−1)² and r ≥ 53 the criterion applies: connectivity supplies the strict multiplicity bound and the smaller power. This criterion applies on the reduced datum, without assuming that movement is preserved by an arbitrary induction.

## 4. Closing the remaining interval [external inputs]

For r ≥ 144 the power of movement at most six suffices in GS Theorem 7.1. For 53 ≤ r ≤ 143, use the following extension of #127 §§3–4.

The projective image is almost simple by the proof in #127 §3 with |tr y| ≥ r−14. In detail the preimage of a projective minimal normal subgroup acts irreducibly by primitivity and tensor indecomposability. In the elementary abelian case its orthogonal lift basis of End(V) gives |tr y|² ≤ r²/2 unless y centralizes it projectively. The latter would make y a lift times a scalar, with trace zero or scalar action. Both alternatives fail since 2(r−14)² > r². For a product of simple factors a nontrivial tensor permutation has trace modulus at most r/2. If y fixes the factors, its conjugates do also and cannot generate an irreducible action by the tensor argument above. Thus we obtain a nonabelian simple socle S with trivial projective centralizer.

For a prime-order power moving at most six, its projective conjugate-generation number α is at least nine. For an order-three power it is at least eight. Indeed r ≤ α times movement by intersecting the conjugates' fixed spaces as in #126 §4. Such powers have the same order projectively since they have fixed vectors.

- **Sporadic and exceptional.** GS Table 1 gives at most eight for sporadics. GS Theorem 5.1 gives at most eight for exceptional groups of untwisted rank at most five, including the F₄ exception. The E₆, twisted E₆, E₇ and E₈ degree bounds exceed 143 by Häsä Table 10 and the separate discussion of twisted E₆(2) on p. 21.
- **Classical.** By GS §§3–4, α ≥ 9 requires natural dimension n ≥ 9 or the even-field symplectic transvection exception n=8. That exception fails on the order-three power: GS Theorem 4.3 gives α ≤ 4+3=7 there. For n ≥ 9 the degree bounds below exceed 143 except for the rank-five case treated separately. For linear and unitary groups the natural dimension nine needs care: the unitary lower bound at q=2 is (2⁹−2)/3=170, increasing thereafter. Linear degree is at least 2⁸. For symplectic rank at least five the even-field lower bound starts at 155. In odd characteristic the rank-five q=3 bound is only 121. But GS Theorem 4.3 requires a transvection for α ≥ 9 in symplectic rank five. Over an odd field it has odd order, and here q=3. This case is dealt with separately below. For odd orthogonal groups of rank at least four over odd fields the q=3 bound starts at 780. Even orthogonal groups of rank at least five have lower bounds at least 155 for plus type and 151 for minus type. Use the symplectic identification for odd orthogonal groups in even characteristic.
- **Symplectic rank five at q=3.** A primitive sixth eigenvalue gives an involution power, of movement at most seven. For an involution GS Theorem 4.3 gives α ≤ 8 since it cannot be a transvection. Thus r ≤ 56, incompatible with 121. This argument also disposes of higher odd field sizes at rank five.
- **Alternating.** For S=A_n the order-three power gives n ≥ 16 and r ≤ 7n/2 by GS Lemma 6.1 (the small cases n ≤ 6 fail its first bound). The spin argument of #126 §4 gives a lift of a double transposition up to scalar fixing at least r−14 > r/2 directions, impossible for its balanced spectrum. In the ordinary case GT Lemma 3.2(i) gives at least n(n−1)(n−5)/12 outside the first two boxes off a long row or column, allowing halving. The two-box cases do not halve and give at least n(n−3)/2. Both bounds exceed 7n/2. The remaining nontrivial case is deleted permutation up to scalar on the full group, excluded by #126 §1.

This proves the claim under the inputs stated. The argument does not decide the movement-eight case.

## 5. Replay and references

Run python3 -I evidence/hho/p1/movement_seven.py. The phase enumeration uses the #122 CRT rule, φ(n) ≤ 14 and n ≤ 392. Of 2028 moving multisets, 1422 contain a primitive sixth root, 478 disconnect, and 944 are connected. Their minimum nonidentity power movements 1 through 6 have counts 46, 376, 219, 209, 63, 31. The script checks the spectra and arithmetic only. The proof does not depend on these counts.

Imports: [GS §§3–7](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT §3](https://ems.press/content/serial-article-files/31824), [Häsä Tables 3–5, 10](https://arxiv.org/abs/1112.3941). Review requested on the kernel lemma, the order-three argument at symplectic rank four, and the degree bounds including rank five.
