# HHO P1 — Primitive sixth roots require movement at least five under R1

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00053. Based on 9bab998. This argument is independent of #123 and #124. The stronger bound uses the source-conditional dimension result HHO-THM-R1, not just the adopted HCG cutoff at 14.

## 1. Statement and inputs

Let a nonsplit parabolic-cup datum satisfy (H) over K = ℚ(√−3). Assume HCG hcg-v0.6 §§6.24(b), 6.25(c), the integral projection argument in #122 and the classification input below. Suppose a minimal K-block reduction has degree r ≥ 36. This last hypothesis follows if the source-conditional R1 bound r ≥ 53 is used on the reduced datum. It would not follow from a bound on the original degree alone.

Then every group element with a primitive sixth root as an eigenvalue has movement rank(I−x) ≥ 5. This includes words representing core flags. No general exclusion of such flags follows.

**External input GS.** Guralnick and Saxl, Journal of Algebra 268 (2003), 519–571, [Theorem 7.1 and Remark 3](https://doi.org/10.1016/S0021-8693(03)00182-0), pp. 548–549. We use its characteristic-zero implication for a finite irreducible primitive tensor-indecomposable group in degree s ≥ 18. If a nonscalar element after scalar adjustment has movement at most max(2,√s/2), the action is deleted permutation up to scalars. The natural defining-characteristic case does not occur over ℂ, and the low-dimensional exceptions are outside this range. The theorem statement and exception list were consulted, not the underlying classification proofs.

## 2. Reduction and normal closure

Suppose x has the stated eigenvalue and movement at most four. Choose an imprimitivity system over K of smallest block dimension, allowing the one-block system. The block stabilizer acts absolutely irreducibly and K-primitively, since any refinement there translates to a refinement of the full system. A line block is excluded by the induced-period bound. For a proper system, HCG §6.25(c) preserves (H) and the cup class on the inducing datum. Apply the degree hypothesis **there**. A cycle of at least two blocks would cost at least r in movement, by determining a fixed vector from its first block coordinate. Thus x preserves every block. Choose one retaining the primitive sixth root.

Write G for this stabilizer image, V for the block, y for the restriction and m for its movement, 1 ≤ m ≤ 4. In the K-primitive action the prime-power ratio graph of y is connected by #122. There is a fixed eigenvalue. Consequently not all moving eigenvalues have order six: otherwise 1 would be isolated. Some moving eigenvalue has a different order. Raising to one of the two distinct orders kills at least one moving direction but leaves another moving. We obtain a nonidentity power with movement at most three.

Let N be the normal closure of y in G. Over ℂ write the N-restriction as t distinct irreducible types each with multiplicity e and degree s. G permutes the isotypic components transitively by irreducibility. The absolute Galois group over K is also transitive on the types. Indeed, the sum of the isotypic projectors over any Galois orbit is K-defined (use the usual character idempotents of N). These sums are permuted by G and more than one orbit would give a proper K-system.

Put k=te, so r=ks. The multiplicity of each K-eigenvalue of y, including 1, is divisible by k: every type contributes the same multiplicity by Galois conjugacy. Hence k divides m and also the multiplicity of the selected primitive sixth root. The latter is positive and strictly smaller than m. Therefore k is one or two. In particular s ≥ 18. This step handles repeated eigenvalues without choosing a simple eigenline.

## 3. Producing the primitive action for GS

Every complex block system of G on V has block dimension at least six by §6.24(b) applied to the reduced datum (complex profile, period rank only). Therefore y and all its conjugates preserve each such block individually. So N preserves each block.

Choose one irreducible N-type U. In its isotypic space U ⊗ ℂ^e the component stabilizer induces a finite projective action on U: its operators intertwine the N-action with a conjugate, hence factor as an intertwiner on U times an operator on the multiplicity space by Schur's lemma. Take the inverse image of this projective group in SL(U), a finite group. It acts irreducibly since the N-action up to scalars is included.

This action is primitive. Otherwise a permuted decomposition of U, tensored with the multiplicity space and translated to all t components, gives a complex block system for G. By the preceding paragraph N preserves each block, contradicting irreducibility on U.

It is tensor indecomposable as well. If it preserved a two-factor tensor decomposition of dimensions p ≤ q, both at least two, then q ≥ 5 since s ≥ 18. Each G-conjugate of y acts on U with movement at most four (it is in N, and U can be taken as an actual N-submodule). Write this action as A ⊗ B, absorbing scalars. The factors are diagonalizable because a common power of each is scalar. If A is nonscalar, in each of the q columns of the eigenvalue product array at least one entry differs from one. Thus A is scalar for every conjugate. They generate N, which would then act reducibly on U. This is impossible.

## 4. Contradiction

If k=1, s=r ≥ 36 and the nonidentity power from §2 has movement ≤3 ≤ √s/2. If k=2, y itself has movement m/2 ≤2 on U, with the selected sixth root still present. In both cases the small-movement operator is nonscalar and the scalar adjustment allowed in GS accounts for passing to the SL lift.

Thus y on U is a scalar times a deleted permutation. Its fixed space has dimension at least s−4. A nonidentity permutation eigenvalue has multiplicity at most floor((s+1)/2) in the natural permutation space, so the scalar must be one. On the deleted module a permutation of movement at most four has cycles of length at most five, since movement is the sum of cycle lengths minus one per cycle. It cannot have a primitive sixth eigenvalue. This proves §1 under its inputs.

## 5. Exact enumeration [ALG]

Run python3 -I evidence/hho/p1/movement_four.py from the root. The adjacent output is a diagnostic independent of the proof. The #122 CRT rule gives K-orbits by residues ±1 modulo 3 when 3 divides the order, and one orbit otherwise. Orbit length at most four implies φ(n) ≤ 8 and n ≤ 128. Enumerate multisets of orbits of total size four. Include the fixed eigenvalue once for connectivity. Among 150 spectral types, 90 contain a primitive sixth root.

| First classification of the 90 | Count |
|---|---:|
| Disconnected | 38 |
| Connected with a reflection power | 10 |
| Minimum nonidentity power movement 2, multiplicity gcd 1 | 22 |
| Minimum 2, gcd 2 | 4 |
| Minimum 3, gcd 1 | 16 |

The gcd is taken over movement and multiplicities of moving K-eigenvalues. It bounds k by divisibility and does not assert realization. The four doubled possibilities have phase pairs (1/6,1/2), (1/6,2/3) and their inverses, each entry repeated twice. Enumeration is not needed for the theorem.

[OPEN] Without the stronger dimension input, this proof leaves the k=1, minimum-three case below degree 36 and some smaller constituent degrees unaddressed. No assertion about movement five, arbitrary higher-rank cores, parity or adoption. Review requested especially on Galois transitivity, component stabilizer primitivity and GS applicability.
