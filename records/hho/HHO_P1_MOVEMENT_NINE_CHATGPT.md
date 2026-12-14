# HHO P1 — Movement nine and a degree-dependent alternative

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00066. Main ceb0561. Assumes #125–129, including #129 at 385383c, their classification inputs and R1 applied to the minimal K-block reduction. No register or adoption change.

**Claim for review.** Under those inputs and §5 below a primitive sixth eigenvalue requires movement at least ten in a nonsplit (H)-candidate. The asymptotic statement in §2 is separate and has two explicit exceptions.

## 1. Reduction at nine

Write r ≥ 53 for the degree after minimal K-block reduction. An element moving nine dimensions fixes each K-block setwise. Choose a block retaining the primitive sixth root. Its restriction y has movement nine by #129. Write G for the reduced image and N for the normal closure of y.

Any nontrivial complex block permutation could only be one swap of blocks of size b between six and nine by the HCG induced-period bound and movement cost. But the return inequality of #129 would require r ≤ 2b(9−b) ≤ 36. Hence N fixes any complex block system blockwise. By #125 the number k of irreducible N-summands with multiplicity divides nine and the chosen sixth-root multiplicity. The latter is strictly below nine by #122. Thus k=1 or 3. On a type U the degree s=r/k and movement a=9/k. Another moving order occurs on U by Galois transitivity, giving a nonidentity power moving at most a−1 directions.

Use the primitive projective action of the type stabilizer on U as in #125. For k=3 the large tensor factor has dimension greater than three, so the usual eigenvalue-array argument excludes tensor decomposability. For k=1 two nonscalar factors of sizes p,q would cost at least p+q−2 ≥ 2√r−2 > 9. If one is scalar, all conjugates have the same scalar position and N is reducible. Thus the finite SL lift is tensor indecomposable.

For k=3, s≥18 and a power moves at most two. GS Theorem 7.1 gives a scalar deleted permutation, impossible by #125 §4 since a=3. For k=1 and r≥256 the same theorem applies and #126 §1 excludes scalar deleted permutations by the period bound.

## 2. A reusable alternative for arbitrary movement [ALG plus GS and HCG]

Consider movement m **on the reduced datum**, with a primitive sixth eigenvalue and r ≥ max(53,4(m−1)²). Movement one is excluded by the reflection theorem. For m≥2 one of the following must occur:

1. There is a nontrivial permutation of complex blocks of size b ≥ 6, and m ≥ 3b.
2. With no such permutation, the normal-closure multiplicity k is at least two, divides m and each moving K-eigenvalue multiplicity, and m ≥ 5k.

For (1), let l=r/b. We have b ≤ m and l>m. For an individual cycle of length j with nonidentity return, the return need not itself be in the kernel of the entire permutation action. Instead apply #128 to the power given by the full permutation order. Its movement is at most m, hence that power is identity. That order is divisible by six. A permutation whose order is divisible by six has total cycle deficit at least three, with the minimum attained by a 2-cycle and a 3-cycle. This costs at least 3b in movement. No assumption of identity return on individual cycles is needed.

For (2), put s=r/k and a=m/k. Since k is a proper divisor of m, s≥18 and s>a². The component action is primitive and tensor indecomposable by the argument of #125. Moreover s ≥ 4(a−1)². A nonidentity power with movement at most a−1 therefore forces the GS deleted-permutation case. If k=1 this contradicts #126 §1. Otherwise the scalar for y on U is one by its fixed multiplicity, and a cycle supporting a primitive sixth root costs at least five. This proves (2).

In particular for prime m below 18 the two exceptions are impossible. For general m this is a structural dichotomy and does not give a universal square-root lower bound without further input.

## 3. Residual degrees 53–255

Only k=1 remains. Use the almost-simple reduction of #127 §3. For a minimal normal elementary abelian subgroup of order a power of p in the projective image, irreducibility forces r² to be its order. Hence r is a power of p. Use a prime-order power of y moving at most eight for the conjugation trace. The inequality p(r−16)² > r² holds throughout this interval when r is a power of p (for r≥55 even p=2 works, 53 is prime and 54 is not a prime power). The projective centralizer case is excluded as in #126 r2. For a product of simple factors r−18 > r/2 excludes a nontrivial tensor permutation by y. The rest follows from §1 and irreducibility of N.

For a simple socle S we need conjugate-generation number α ≥ ceil(r/8) ≥ 7 for a minimum-movement prime-order power. For an order-three power α ≥ ceil(r/9) ≥ 6. These follow from intersecting fixed spaces of conjugates as in #126. Orders are unchanged projectively since there are fixed vectors.

**Alternating.** GS Lemma 6.1 applied to the order-three power gives n≥12 for S=A_n and r ≤ 9n/2. For a faithful spin representation the double-transposition argument of #126 gives fixed dimension at least r−18>r/2, impossible. The ordinary nontrivial nonstandard floors for n=12,13,14,15 are 54,65,77,90 by the hook formula. For n≥16 use GT Lemma 3.2(i) as in #128. The only possible equality is n=12,r=54. Here the order-three projective element is inner. On this ordinary A₁₂-module the spectrum is reciprocal for this element (the partition of degree 54 is not self-conjugate, and the representation extends to S₁₂). Its lift with at least r−9 fixed directions must have scalar one by the reciprocal multiplicities. Movement is even, hence at most eight, contradicting r ≤ 8·6. Deleted permutations are excluded by #126 §1.

**Other socles for r ≥ 65.** The two α thresholds are at least nine and eight respectively. For r≤143 the same classical, exceptional and sporadic degree bounds as in #128 §4 apply. In the odd-field symplectic rank-five case the involution gives r ≤ 8·9 < 121. For r≥144 the first threshold is at least 18, forcing classical natural dimension at least 17 by GS Theorem 4.2, with cross-characteristic degree above 255 by Häsä Tables 3–5. GS Table 1 and Theorem 5.1 exclude sporadic and exceptional socles there.

## 4. The small table range

For 53 ≤ r ≤ 64 the first threshold is at least seven. Use the characteristic-zero part of the corrected Hiss–Malle Table 2, pp. 107–109, on the perfect central cover of S, as in #129. Apply GS §§3–5 and Table 1 first. The generic alternating family has already been treated. The generic PSL₂ family has α below seven. In the surviving nonalternating families the rows to inspect are:

- Classical natural dimension at least seven, or even symplectic dimension six with a transvection. After imposing the degree-dependent bound r ≤ 8α, the characteristic-zero possibilities here are the degree-56 representations for Sp₆(2) and 2.O₈⁺(2). In particular the 64-dimensional cover entry for Sp₆(2) fails 64 ≤ 8·7. The L₄(2) small exception is alternating.
- The sporadic cases with α potentially at least seven are the Fischer groups. They give no rows in range. Exceptional types with α potentially at least seven give no rows either (including F₄(2), whose degree 52 is below range). Use Häsä for the large E-types.

For Sp₆(2), GS Theorem 4.3 gives α ≤ 6 on the order-three power. This contradicts 56>6·9. For the degree-56 orthogonal possibility, the indicator is positive. As in #129, y preserves the unique invariant form up to scalar, and fixes more than half the dimension so it is an isometry. Its moving spectrum is reciprocal. The minimum power movement must be at least seven by GS Theorems 4.2–4.4 (α ≤ 8 for this orthogonal socle). The exact enumeration leaves two multisets of sixth-root exponents:

- (1,1,1,1,3,5,5,5,5)
- (1,1,1,2,3,4,5,5,5)

In both cases y has order six, determinant −1 and its square has movement eight. The image of y in Out(S)=S₃ must have even order. Indeed if it had odd order, an odd power would act by an inner automorphism and thus be scalar times an element of the perfect cover. Both operators preserve the form, so the scalar is ±1, of determinant one in even dimension. This contradicts the negative determinant. Hence the square acts by an inner automorphism. The next certificate gives 56 ≤ 5·8, impossible.

## 5. Inner order-three certificate [exact finite group computation]

Use the natural eight-space over F₂ for S=Ω₈⁺(2). Take four orthogonal anisotropic planes, so Q counts nonzero two-bit pairs modulo two. For each k=1,…,4 rotate the three nonzero vectors cyclically on the first k planes, fixing the rest.

Every inner element of order three is conjugate in the full orthogonal group to one of these representatives. Its fixed and moving spaces are orthogonal nondegenerate summands by semisimplicity. On the moving space u²+u+1=0. Pick a nonsingular v there. Then v,uv span an invariant anisotropic plane since v+uv=u²v. Split it off and repeat. The fixed complement has the required dimension and Arf invariant by orthogonal additivity. A possible splitting into two S-classes does not matter because full orthogonal conjugation preserves S and transports the generation certificate.

For each representative the adjacent script supplies four words of twelve symmetries in nonsingular vectors (hex bytes). The symmetry in v is x ↦ x+B(x,v)v for the polar form B. The script constructs the permutations on 256 vectors. Each representative has odd order, hence lies in the index-two subgroup S. Its conjugates by these isometries also lie in S. Exact permutation group order is 174182400 in all four cases, the order of S. Membership tests additionally put each conjugator in the generated group. Thus five inner conjugates suffice in every case. This uses the order and outer automorphism group from the [ATLAS entry](https://brauer.maths.qmul.ac.uk/Atlas/v3/clas/O8p2/).

## 6. Replay and limits

Run python3 -I evidence/hho/p1/movement_nine.py and python3 -I evidence/hho/p1/o8_order_three.py from root (second requires SymPy, tested with 1.14.0). Outputs are adjacent. The first uses φ(n)≤18 and n≤648 for the #122 orbit rule. Of 9174 spectral types, 6768 contain a primitive sixth root and 2176 disconnect. These runs check arithmetic, permutations and generation. They do not prove the imported classification or R1.

External inputs as in #129: [GS §§3–7](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT §3](https://ems.press/content/serial-article-files/31824), [Häsä Tables 3–5 and 10](https://arxiv.org/abs/1112.3941) and [Hiss–Malle corrected Table 2](https://doi.org/10.1112/S1461157000000711). Review requested on the low-degree table, inner-square reduction and §2. No general parity conclusion.
