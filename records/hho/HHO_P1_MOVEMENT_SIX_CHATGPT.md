# HHO P1 — Excluding movement six for a primitive sixth eigenvalue

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00058. Base 9bab998. Depends on #125 at d5bb87f and #126 r2 at ed62fb5, including their external hypotheses. No change of grade or adoption.

## 1. Statement

For a nonsplit (H)-candidate, assume the reduced R1 bound r ≥ 53, HCG hcg-v0.6 §§6.24(b), 6.25(c), #122, #125–126 and the classification inputs below. If x has a primitive sixth root as an eigenvalue, then rank(I−x) ≥ 7. The result uses R1 on the reduced datum. This is a restriction on such elements only.

Suppose movement is six, as #126 treats smaller values. In a minimal K-block reduction, x fixes each block since their dimension r is at least 53. Choose a block retaining the eigenvalue. Its restriction y moves exactly six dimensions by #126 applied there. Write G for the reduced image, V for that block and N for the normal closure of y.

## 2. Block and tensor cases

**Block permutation at equality.** The complex block size for G is at least six by the induced-period bound. If y permutes blocks, a cycle of length l on blocks of size b costs at least (l−1)b, leaving just one swap of two six-spaces. Equality forces the return map to be identity (the cycle fixed dimension is the fixed dimension of the return map). On these two blocks y is conjugate to a plain swap. All other blocks are fixed pointwise. This gives no primitive sixth root. Thus N preserves every block of any complex block system.

**Constituents.** As in #125 §2, the N-types are transitive under Galois over K and have equal multiplicity. Their total number counting multiplicity k divides six and the multiplicity of the selected sixth root. Connectedness from #122 requires another moving order since the fixed eigenvalue is present. Thus k is 1, 2 or 3. On a type U of degree s=r/k, y has movement 6/k and retains the sixth root. The same movement holds for every G-conjugate, by the same divisibility and equality of fixed multiplicities. There is also a moving eigenvalue of different order on U: otherwise the Galois conjugate types would have only order six away from 1. Killing one of the distinct orders while retaining another gives nonidentity power movement at most 6/k−1.

**Primitive action.** The component stabilizer induces a finite projective action on U. Use its finite SL lift as in #125 §3. It is primitive: a permuted decomposition on U would extend across multiplicities and translates to a G-block system, preserved blockwise by N, contradicting irreducibility on U. It is tensor indecomposable since (6/k)² < s. In a preserved two-factor product the larger factor has dimension greater than 6/k, so every conjugate acts by a scalar on the smaller factor by the product eigenvalue array. They generate N.

For k=2,3 we have s≥18 and a nonscalar power moving at most two directions. Guralnick–Saxl (GS) Theorem 7.1 therefore gives deleted permutations up to scalars on U. The scalar for y must be one since the fixed dimension s−6/k exceeds floor((s+1)/2). Movement at most three cannot support a six-cycle or any longer cycle. This excludes both values. No period argument on a constituent is needed.

## 3. The irreducible normal closure

Now k=1 and G itself is complex primitive and tensor indecomposable. There is a nonidentity power of movement at most five. If r≥100, or if the least movement is ≤√r/2, GS Theorem 7.1 gives deleted permutations up to scalars. The scalar period argument #126 §1 excludes this on the reduced datum, even though a permutation may now contain a six-cycle.

It suffices to treat 53 ≤ r ≤ 99. The following argument includes the perfect powers 64 and 81. Use any minimal nontrivial normal subgroup S of the projective image. Its full inverse image acts irreducibly by primitivity and tensor indecomposability, as in #126 §4. In detail the isotypic decomposition has a single component, and multiplicity above one would give an invariant projective tensor factorization with both factors nontrivial.

**An elementary abelian S is impossible.** The lift commutator pairing is nondegenerate by Schur's lemma. Each nonscalar lift has trace zero by conjugation by another lift giving a nontrivial scalar factor. Character orthogonality gives |S|=r². One lift per projective element therefore forms an orthogonal basis of End(V) for the trace inner product. Conjugation by y permutes the basis lines. If it acts nontrivially on S, at most half the lines are fixed. Hence

$$
(r-12)^2 \le |\mathrm{tr}(y)|^2
= \mathrm{tr}(\mathrm{Ad}(y)|_{\mathrm{End}(V)}) \le r^2/2,
$$

impossible for r≥53. If it acts trivially, its commutators with the lifts give a character of S. By the perfect pairing this is implemented by a lift from S. Thus y is such a lift up to scalar, also impossible by its trace and movement.

**A product of simple factors is impossible.** Distinct factors have commuting lifts by perfectness. Irreducibility gives an outer tensor product of equal degrees b≥2 with factors permuted transitively by G. If y permutes them nontrivially, its trace has modulus at most r/b. Indeed after unitary identifications the operator is a permutation of factors times unitary local intertwiners up to a unit scalar, by Schur's lemma. Contracting indices around each cycle gives the trace of the product on that cycle, bounded by b. This contradicts r−12 > r/2. If y fixes all factors then every conjugate does. For the decomposition into one factor and the rest, the latter has dimension at least √r > 6. The former must act scalarly for each conjugate, contradicting irreducibility of N.

Thus S is nonabelian simple and the projective group embeds in Aut(S): a projective centralizer element commutes with the lifts by perfectness and is scalar.

## 4. Conjugate generation in degrees 53–99

There is a prime-order power of y moving at most five dimensions, by taking a prime-order power of a nonidentity small power. There is also an order-three power moving at most six, since the order of y is divisible by six. Both orders are retained projectively because of a fixed vector. For these two elements the conjugate generation numbers α of #126 §4 must be at least 11 and 9 respectively: the intersection of α conjugate fixed spaces would otherwise contain an S-invariant projective point.

- Sporadic S is excluded by GS Table 1. Exceptional Lie types of untwisted rank at most seven have α ≤ 10 by GS Theorem 5.1, including its F₄ exception. For E₈ use the projective degree bound of Häsä Table 10, already above 99 at q=2.
- Classical S needs natural dimension n≥11 or the even-field symplectic transvection exception n=10 by GS §§3–4. All have minimum cross-characteristic projective degree greater than 99 by Häsä Tables 3–5. In detail the linear and unitary ranks are at least ten. For symplectic groups in odd field size the rank is at least six, giving (3⁶−1)/2 or larger. In even field size the rank is at least five, giving at least (32−1)(32−2)/6=155. Odd orthogonal groups in odd characteristic have rank at least five, and the even orthogonal ranks are at least six (at rank six over the field of two elements the bounds are 651 and 649). Odd orthogonal groups in even characteristic use the symplectic case.
- For S alternating of degree n, the order-three element and GS Lemma 6.1 give n≥18. For the nontrivial Schur cover use the spin argument of #126 §4: a double transposition up to scalar is the product of two conjugates of the order-three operator or its inverse, hence fixes at least r−12 > r/2 dimensions. Its opposite eigenvalues must have equal multiplicities, a contradiction. For an ordinary representation use Guralnick–Tiep Lemma 3.2(i). Outside the first two boxes off a long row or column the degree is at least n(n−1)(n−5)/12 after allowing halving. For the two-box partitions there is **no halving** since they are not self-conjugate. Their smaller degree n(n−3)/2 is at least 135. The nontrivial remaining possibility is deleted permutation, with the full image acting by scalar permutations via Aut(A_n)=S_n and Schur's lemma. Apply #126 §1.

This proves the stated conditional exclusion. The external bounds and classification are inputs, not verified by the numerical replay.

## 5. Replay and scope

Run python3 -I evidence/hho/p1/movement_six.py from the root. The exact K-orbit arithmetic follows #122 with φ(n)≤12 and n≤288. Of 900 unordered moving spectra, 606 include a primitive sixth root. Among them 211 disconnect. The remaining 395 have minimum power movements 1,2,3,4,5 with counts 34,162,98,75,26. The printed D is the gcd of movement and moving K-eigenvalue multiplicities, so k divides D. The proof does not assume k=D. No tuple realization is claimed.

External inputs as in #125–126: [GS §§3–7](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT §3](https://ems.press/content/serial-article-files/31824), [Häsä Tables 3–5 and 10](https://arxiv.org/abs/1112.3941). Review requested on the equality swap, the trace argument at perfect powers, and the degree bounds. The general P1 question remains open.
