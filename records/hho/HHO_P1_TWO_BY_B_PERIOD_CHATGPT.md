# HHO P1 — Uniform period bound for a two-dimensional twist of a deleted permutation module

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00069, main ceb0561. The bound in §1 is independent of R1, #125–131 and the classification of primitive groups. Section 2 applies it to the equality case of #131 at e202691. No adoption or register edit.

## 1. Period lemma [THM-cond on the HCG cover formalism]

Use the connected finite genus-zero cover and complex Hodge multiplicity conventions of HCG hcg-v0.6 §6.24(b). Let the effective image Γ have a permutation action π on b+1 letters and an honest two-dimensional complex representation A. Write W for the deleted permutation module. Suppose

$$
\sigma=A\otimes W,\quad \dim M_\sigma=8,\quad
\sum c_j=4b+8,\quad N_{eff}\ge19,\quad b\ge3,
$$

where σ is irreducible, c_j is the movement on σ, and the sum is over effective branch entries. Then the complex period rank of this multiplicity variation is at most **11**. In particular these assumptions are incompatible with dominance of signature (4,4). We do not assume any product splitting of Γ or surjectivity of π onto a symmetric group.

**Cost.** Both factors are irreducible, so π is transitive (otherwise W has a fixed vector). Write t for the number of entries acting nontrivially on A, including nonidentity scalars. A nonscalar has two distinct eigenvalues, so each eigenvector in an eigenbasis of W gives at most one fixed dimension in the tensor product. Cost is at least b. For a scalar other than one, the matching nonidentity permutation eigenvalue has multiplicity at most (b+1)/2. Cost is at least b−1. Every other effective entry costs at least two by the tensor with the identity. Thus t≥4 would imply

$$
4b+8\ge t(b-1)+2(N_{eff}-t)\ge 4(b-1)+30=4b+26,
$$

impossible. Hence t≤3. The rank-two parabolic Euler formula on the sphere gives

$$
0\le \dim M_A = \sum_j \operatorname{rank}(I-A_j)-4 \le 2t-4\le2.
$$

There are no invariants by irreducibility. In fact t=3 since a two-point product-one image is cyclic. Only the upper bound is needed.

**Induce the direct sum.** Let H be a letter stabilizer, τ the restriction of A to H and Y=C/H of genus γ. By the tensor identity,

$$
\operatorname{Ind}_H^\Gamma\tau = A\otimes(1\oplus W)=A\oplus\sigma.
$$

There are no H-invariants in τ by reciprocity. We do not require τ to be irreducible. The full multiplicity dimension D is 8+dim M_A ≤10. Let s mark the number of points of Y with nontrivial τ-monodromy. The rank-two Euler count on Y, with both invariants and dual invariants zero, gives

$$
D=4\gamma-4+\sum_{q}\operatorname{rank}(I-\tau_q)\ge4\gamma-4+s.
$$

Here τ_q denotes a local monodromy operator. Stability holds: if γ=0 the same formula and local ranks at most two force s≥6, and if γ=1 they force s≥4.

**Factorization.** We use the argument of HCG §6.24(b), steps P4–P8, on a direct sum, not its irreducible statement as a black box. The full variation is Hom_H(τ,H¹(C)) by flat Hodge-compatible reciprocity. Taking invariants under ker τ identifies it with the corresponding multiplicity on the finite cover C/ker τ → Y. The latter is determined locally by the marked intermediate curve and discrete monodromy choices; points with identity τ-monodromy need not be marked. The two summands of the induced representation give flat projectors preserving the Hodge filtration. On a marked chart a direction fixing the full filtration to first order fixes each direct summand filtration. Thus

$$
\operatorname{rank}\mathrm{Per}_\sigma\le3\gamma-3+s\le D+1-\gamma\le11.
$$

This is a complex rank argument only. In the G9a branch where the projective large factor is standard permutation up to scalar, choose its standard linear lift along π and absorb the scalars in A. The equality σ(g)=A(g)⊗W(π(g)) with the second factor a homomorphism forces multiplicativity of A. This lemma therefore covers the stated standard branch uniformly, including the range beyond the finite 24–64 scan in HHO-NUM-2XB-SCAN. It does not cover an arbitrary tensor partner.

## 2. Why it applies to the doubled six-cycle [ALG plus §1]

In the setting of #131 §2 suppose the normal closure N of the tested element y has total multiplicity k=2, r=2b with b≥27. Write k=te for the number of complex types times their common multiplicity. Suppose the projective type-stabilizer action on one b-dimensional N-type U is deleted permutation up to scalars, and every G-conjugate of y moves five dimensions on U. In the movement-ten reduction this last fact follows from the Galois argument of #125 applied to each conjugate, since fixed multiplicity is rational.

N acts in that projective group. Each conjugate generator on U has scalar one: b−5 exceeds (b+1)/2, the maximum multiplicity of a nonidentity permutation eigenvalue. Thus the image of N on U consists of actual permutation matrices on the deleted module, with rational traces on **all products**. Since the types are Galois transitive over K, this forces t=1, e=2.

On the one isotypic component the full group G acts by a tensor product of projective operators on the type and multiplicity spaces, by the intertwiner argument of #125. Its action on the type is now the assumed projective deleted permutation action. The standard action is projectively faithful: a permutation acting by a scalar on the deleted module of b+1≥3 letters fixes all pairwise difference lines and hence all letters. We therefore have a well-defined permutation homomorphism and an honest two-dimensional factor as in §1. Apply §1 to the reduced datum of dimension 2b. This contradicts dominance even when a six-cycle fits the movement budget on U.

## 3. Limits

This eliminates the **deleted permutation alternative** in the k=2 case. It does not establish that the alternative is forced in small constituent degrees, nor exclude all movement-ten elements. Review requested on the rank-two direct sum, the use of unmarked points and the rationality argument for t=1.
