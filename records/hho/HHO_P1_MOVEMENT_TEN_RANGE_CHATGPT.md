# HHO P1 — Movement ten: a reduced-degree bound and residual cases

[SESSION — THM-cond, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00069. Main ceb0561. Assumes #125–131 including reduced R1, HCG hcg-v0.6 inputs and the external bounds cited below. Uses the uniform period lemma #132 at 8714f83. No register or adoption change.

**Result.** In a nonsplit (H)-candidate, if the degree r after minimal K-block reduction is at least 73, an element carrying a primitive sixth root must move at least eleven dimensions. For a putative movement-ten element the remaining cases are confined to 53 ≤ r ≤ 72. This is a restriction on the reduced degree, not the original degree. We do not claim that those remaining cases exist.

## 1. Reduction

Assume movement ten, smaller movements having been treated in #131. Since r≥53, pass to a K-block retaining the chosen root. Its restriction y still moves ten dimensions by #131. For a permuted complex block system of block size b, HCG gives b≥6 and a nontrivial permutation could only be a swap with b≤10. The return bound #129 requires r≤2b(10−b)≤48, impossible.

Use #125 and #129 on the normal closure N of y in the reduced group G. The Galois argument gives total multiplicity k dividing ten and strictly below ten by connectivity. On a type U the dimension s=r/k and movement a=10/k are respectively at least 53,27,11 and exactly 10,5,2 for k=1,2,5. The selected primitive sixth root and another moving order occur on U. There is a prime-order power of movement at most a−1 and an order-three power of movement at most a. Both retain their order projectively since there are fixed vectors.

The projective type stabilizer on U is primitive since N fixes each block individually. For tensor indecomposability, if both factors of sizes p,q are nonscalar then movement is at least p+q−2 ≥ 2√s−2 > a. For k=1, a scalar position for y persists across conjugation, contradicting irreducibility of N. For k>1 the larger factor has dimension strictly greater than a, so the smaller position is scalar for every conjugate and the same contradiction follows.

## 2. Deleted permutations, including the equality case

If the projective action is deleted permutation up to scalars, k=1 fails #126 §1 and k=5 is impossible because movement two cannot support the sixth root after the scalar is removed by fixed multiplicity. For k=2, all conjugates of y are unscaled on U. Their rational traces on products force just one N-type by Galois transitivity. The full action is then an honest rank-two twist of the deleted permutation module, excluded by #132. This is the new step even if y acts by a six-cycle on U.

This reasoning also sharpens #131 §2 for general reduced movement m when r ≥ max(53,4(m−1)²). In the second alternative there, **k=2 is impossible**: on U the fixed multiplicity s−m/2 exceeds (s+1)/2 in this range, so all conjugates have trivial scalar and the same rationality and rank-two argument applies. Thus a surviving alternative needs m≥3b≥18 from block permutation or m≥5k≥15 from k≥3. In particular movement below 15 is excluded on the reduced datum under that degree hypothesis.

## 3. Large constituent ranges

Apply GS Theorem 7.1 to the finite SL lift as in #129. This suffices for k=5, for k=2 and s≥64, and for k=1 and s≥324. Use §2 on the resulting deleted action.

Consider the two additional intervals (a,s)=(10,73–323) or (5,37–63). We use the almost-simple reduction of #127 §3. For an elementary abelian minimal projective normal subgroup the small power gives the contradiction 2(s−2(a−1))²>s² via the trace on End(U), with the projective centralizer case excluded as in #126 r2. For a product of simple factors every G-conjugate of y on U has absolute trace at least s−2a>s/2, ruling out factor permutation. Section 1 then excludes this tensor action. Hence a simple socle acts projectively irreducibly.

The conjugate-generation lower bounds for the two prime-order witnesses are ≥ceil(s/(a−1))≥9 and ≥ceil(s/a)≥8 respectively. Use #128 §4 with these bounds:

- GS Table 1 and Theorem 5.1 exclude sporadic and small exceptional groups. The larger E-type projective degree bounds in Häsä Table 10 and the separate twisted E₆(2) estimate exceed 323.
- GS §§3–4 require classical natural dimension at least nine. The dimension-eight even symplectic transvection exception is ruled out by the order-three bound ≥8 against GS Theorem 4.3. Up to s=143 the classical bounds of #128 apply. For odd symplectic rank five the degree floor 121 already requires α≥ceil(121/9)=14, above the bound ten. For s≥144, α≥16 forces natural dimension at least 15 and Häsä Tables 3–5 give degree above 323.
- For alternating degree n the order-three bound gives n≥16 and s≤an/2≤5n. The spin argument #126 gives a double-transposition lift up to scalar fixing at least s−2a>s/2 dimensions, impossible. Ordinary nonstandard degrees are at least n(n−3)/2 or n(n−1)(n−5)/12 by GT Lemma 3.2(i) and the two-box calculation. Both exceed 5n. Apply §2 to the deleted alternative.

## 4. Residual ledger and exact enumeration

| k | Unresolved s in this note | Corresponding r | Necessary minimum nonidentity power movement on U |
|---|---|---|---|
| 1 | 53–72 | 53–72 | above √s/2, at most 9 |
| 2 | 27–36 | even 54–72 | above √s/2, at most 4 |
| 5 | none | none | — |

The remaining action cannot be projectively deleted permutation. These are conservative residual intervals. No claim that every s or spectral pattern passes more detailed checks.

Run python3 -I evidence/hho/p1/movement_ten.py. Exact enumeration uses φ(n)≤20, n≤800 and #122. Among 18588 moving multisets, 13950 contain a primitive sixth root and 4398 of those disconnect. The printed D bounds k by divisibility. The power movements in the output are for the full ten-dimensional moving part, not for individual types. Arithmetic checks do not certify external imports.

Sources as in #128: [GS §§3–7](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT §3](https://ems.press/content/serial-article-files/31824), [Häsä Tables 3–5 and 10](https://arxiv.org/abs/1112.3941). Review requested on the k=2 application and the two interval cutoffs.
