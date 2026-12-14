# HHO P1 — Integral spectral projections and a movement-two sieve

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00046. SAT main 66b0404. Generalizes the sixth-pair test #121 (6885f9a) independently of its proof. HCG inputs at hcg-v0.6 only in §§4–5. No register change.

## 1. Statement [ALG]

Let Γ be a finite absolutely irreducible matrix group of degree d over K = ℚ(√−3), preserving a positive Hermitian form. For any x in Γ, take the distinct eigenvalues as vertices. Join two if the **order of their ratio** is a positive power of a prime. Weight each vertex by its multiplicity. Let m(C) be the total weight of a connected component.

For any collection of tested elements with at least one disconnected graph, Γ has a transitive system of proper K-blocks of common dimension r satisfying

$$
r\mid\gcd\{m(C):C\text{ a component of any tested element}\}.
$$

In fact the blocks can be taken from the common refinement of all translated component projections. No claim is made that r equals the gcd. In a K-primitive group every such graph is connected.

## 2. Integrality [ALG]

Each component is stable over K. Indeed, for an eigenvalue of order n use the cyclotomic field of order lcm(n,3). Automorphisms fixing K act by units congruent to 1 modulo 3. By the Chinese remainder theorem each such unit is a product of units changing just one prime-power coordinate at a time, keeping that congruence. Along the resulting path the eigenvalues stay in the spectrum and consecutive ratios have prime-power order or equal one. This proves stability even when distinct K-orbits have the same order.

Write f and g for the monic products of distinct linear factors in one component and its complement. They lie in the Eisenstein integers O_K by stability and integrality. Every cross difference of roots is a unit in the splitting field's ring of integers: up to a root of unity it is 1−u with ord(u) divisible by two distinct primes p,q. Both p and q lie in the ideal (1−u), since for a primitive pth root v obtained as a power of u, the sum of 1−v^j over j=0,…,p−1 equals p, and likewise for q. Consequently the resultant is a unit, also in O_K since its inverse is integral and belongs to K. The Sylvester matrix gives a Bézout identity af+bg=1 over O_K. Thus bg evaluated at x is the orthogonal projection onto the component, by unitary diagonalization. It preserves any Γ-stable O_K lattice.

## 3. Why different elements give common blocks [ALG]

Use the sum of the Γ-translates of O_K^d. This is a full discrete lattice: Γ is finite and a common denominator puts the sum in a scaled copy of O_K^d. All projections just constructed, including every conjugate, preserve it.

Any two such orthogonal projections P,Q commute. Indeed PQP is a positive contraction. Its powers preserve the lattice and are bounded, hence take finitely many values (test on a lattice basis). Its real eigenvalues in [0,1] must be 0 or 1. Therefore

$$
((I-P)QP)^*((I-P)QP)=PQP-(PQP)^2=0.
$$

This gives QP=PQP=PQ. The simultaneous nonzero 0/1 eigenspaces are orthogonal K-spaces permuted by Γ. Their sum is the whole space and irreducibility forces one orbit. Each original component is a sum of these spaces. A nontrivial projection makes them proper. This proves §1 and gives induction over K from a block stabilizer by taking the sum of translates.

**Powers.** Raising eigenvalues to the kth power sends each edge to an edge or a point. Every original component maps inside one new component, whose multiplicity includes every preimage with its original weight. Thus powers cannot refine the spectral partition or strengthen this gcd test for a known full spectrum. They can still produce reflections. Scalar multiplication leaves the ratio graph unchanged.

## 4. Hurwitz consequences [THM-cond]

Use the connected finite-cover and multiplicity hypotheses of HCG ledger §6.24(b) with 2n=8 and target signature (4,4). If the gcd is at most five and a graph disconnects, rank 16 is impossible. A line block gives rank ≤12. For 2≤r≤5 the bound is 5+2r≤15.

For a **nonsplit** candidate under (H), even a gcd at most fourteen is impossible in the disconnected case. Indeed r=1 fails dominance. For r≥2, §6.25(c) descends the hypotheses and cup class to dimension r over K, then §6.25(g) excludes a nonsplit datum up to 14. This uses the adopted cutoff only. In particular every component of every disconnected graph in such a candidate has weight at least 15.

## 5. All moving pairs [ALG plus the cited HCG implications]

Assume d>2 and exactly two eigenvalues counted with multiplicity differ from one. The fixed eigenvalue must be included in the graph. The pair is an unordered multiset defined over K. It consists of two nonidentity sixth roots or a quadratic K-orbit. For order n the orbit length is φ(n) if 3 does not divide n, and φ(n)/2 otherwise, by the cyclotomic degree formula for lcm(n,3). Hence the only quadratic possibilities are the order-four pair and the two order-twelve orbits. This test enumerates spectral possibilities, without asserting that all occur in admissible groups.

| Disconnected | Some power is a reflection | Number | Consequence |
|---|---|---:|---|
| yes | no | 5 | no dominance |
| yes | yes | 2 | no dominance |
| no | yes | 6 | no nonsplit candidate under (H) |
| no | no | 5 | unresolved by these tests |

Disconnection isolates at least one component of weight at most two. Reflection powers exist exactly when the two orders differ: take a power equal to one order that is not divisible by the other. The reflection implication is HCG §6.25(f), which requires (H). It does not by itself exclude split dominance. The two overlaps are the phase pairs (1/6,1/3) and (2/3,5/6) in turns.

Thus in a nonsplit candidate under (H) any movement-two element must have one of the following spectra on its moving part, with ω a primitive cube root:

$$
(-1,-1),\quad (i,-i),\quad (\omega,\omega),\quad
(\omega,\omega^2),\quad (\omega^2,\omega^2).
$$

In particular its order belongs to {2,3,4}. This gives a direct restriction on a rank-one core carrying a primitive sixth character: any group element acting there by a primitive sixth root must move at least three dimensions globally in a nonsplit (H)-candidate. Movement one is excluded by the reflection theorem. This does not imply that the core cannot occur.

## 6. Replay and limits

Run python3 -I evidence/hho/p1/spectral_components.py and compare the adjacent output. The elementary cutoff φ(n)² ≥ n/2 follows by multiplying p^(a−2)(p−1)² over prime powers exactly dividing n. Only p=2,a=1 contributes less than one. So φ(n)≤4 requires n≤32. The script checks exact rational phases, K-orbits, power coarsening and both filters. It also contrasts two full supports with the same orders but different ratio graphs.

[OPEN] No bound on all possible primitive element spectra, no classification of movement three, and no conclusion on local parity. Review requested especially on K-stability, integral commutation and the distinct hypotheses of the two cutoffs.
