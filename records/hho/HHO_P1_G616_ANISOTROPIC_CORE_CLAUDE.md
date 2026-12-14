# HHO P1 — the anisotropic core of the nonsplit G(6,1,6) data

[SESSION — proposed for review] 14 Dec 2026, CLDHHOOWN01, LOG CLAIM 00031 (PI "devam", 11:20 +03:00). Based on SAT main f021587. Builds on #113 (`HHO_P1_PRIMITIVE_CUSP_ORBIT_CLAUDE.md`, open, r2), §§1, 3 and 4. Same hypotheses as there: (a) realization S-R1, (b) the Picard–Lefschetz identification, (c) Schmid. No register edit, no grade change, no parity conclusion.

**Question.** #113 §3 says that, for nonsplit data, the class sits on the anisotropic plane Gr₁ at a w = 3 cusp. #113 §4 asks whether a single boundary vertex carries Gr₁ with a varying period. Is that the case for the recorded nonsplit data P1–P3, and what is that vertex?

**Answer (on the recorded data).** Yes. On the stratum where all diagonal reflections meet at one non-trivalent vertex, the whole of Gr₁ (dimension 2) sits on that vertex. That vertex is a classical rank-1 μ₆ hypergeometric datum on one coordinate line, with signature (1,1). Its local-formula class is [−2], so it is anisotropic. The complement is hyperbolic. The family of this vertex is a 4-point family, so its Gr₁ period varies. No arithmeticity assumption is used. The split controls Q0 and Q2 have no such vertex.

## 1. The stratum and its numbers `[NUM]`

Script `evidence/hho/p1/hho_p1_anisotropic_core_claude.py`, run with `python3 -I` from the repository root, about 1 s. Output in `…_out.txt`. Exact ℚ(ω), standard library only. The graph code is that of #113, extended to polygonal faces. The local formula is my implementation of HCG `HCG-THM-PARABOLIC-DISC-LOCALITY` (ledger §6.24 (a)): [(−1)ⁿ Π a_i b_i], applied on the complement of the common fixed space.

In g616.py the diagonal entries come first: 4 for P1 and P2, 6 for P3, with product I. The **core face** is the polygon (0, 1, …, k): one vertex whose special points are the k diagonal values plus one node. Its edge element P_k is the identity, so the node is unramified. The rest of the polygon is fanned from 0.

| Datum | w | R | Faces with nonzero parabolic dimension | Core: dim, class | Line exponents (sum/6 − 1, N − 1 − sum/6) | Whole datum: class |
|---|---:|---:|---|---|---|---|
| P1 | 3 | 8 | core only, dimension 2 | 2, [−2] | line 0: (3,1,4,4) → (1,1) | [2] |
| P2 | 3 | 7 | core only, dimension 2 | 2, [−2] | line 3: (3,2,2,5) → (1,1) | [2] |
| P3 | 3 | 5 | core only, dimension 2 | 2, [−2] | line 0: (3,1,4,4) → (1,1); line 1: (3,3) → (0,0) | [2] |
| Q0 | — | — | — | — | lines 0 and 2: (1,5) → (0,0) | [1] |
| Q2 | — | — | — | — | line 0: (3,3) → (0,0); line 4: (1,5) → (0,0) | [1] |

Notes on the table.
- **Recorded classes.** The whole-datum classes [2], [2], [2], [1], [1] agree with the recorded classes. My implementation of the local formula reproduces them independently.
- **Complement check.** For each P, class(core) = class(whole)·[−1]³ (script check `True`). The local values of the remaining 16 or 14 points therefore give the class of a hyperbolic 6-space, as #113 §3.3 predicts for the complement of an anisotropic Gr₁.
- **Signature.** For a rank-1 character with exponents μ_s = e_s/6, I use dim H^{1,0} = Σμ_s − 1 and dim H^{0,1} = (number of points) − 1 − Σμ_s. This is the standard count for the cyclic cover in one convention; the other convention exchanges the two numbers. Both give (1,1) on the P core lines and (0,0) on every other line.
- **Trivalent trees.** At trivalent trees (exploratory run, LOG 00031) the same Gr₁ splits into two rigid 1-dimensional pieces, at two triangles made of three diagonal reflections each. The core face is where these two pieces merge.

## 2. What this gives `[SESSION]`

1. **Concentration.** On this stratum the class of the nonsplit data lives on one boundary vertex, the core datum. That datum is a rank-1 μ₆ character on a single coordinate line at four points: exponents (3,1,4,4)/6 for P1 and P3, and (3,2,2,5)/6 for P2. The remaining parts of P3 contribute nothing to Gr₁.
2. **Variation, without arithmeticity.** On the active line the core has four ramified points and one unramified node; in P3 the core also has two marks on line 1, which contribute nothing to Gr₁. So the stratum carries the cross-ratio of the four active diagonal values. A rank-1 hypergeometric local system of signature (1,1) at four points has a nonconstant period into the disc. This is the classical Schwarz–Deligne–Mostow picture [import, not re-read]. An alternative argument (GPTHHOOWN02, review 6326913018), under the cyclic analogue of #108 §6: the two nonzero eigenforms multiply to a nonzero section of K²(four marks) on ℙ¹, a line bundle of degree 0, so the codifferential is nonzero. So the situation sketched in #113 §4 occurs on P1–P3 directly, under (a)–(c) at this stratum.
3. **Arithmetic of the plane `[ALG]`.** A K-Hermitian plane of class [−2] is isotropic iff 2 is a norm from K. 2 is inert, so it is not a norm and the plane is anisotropic. (The raw core values divided by −2 are 108 = N(6√−3) and 6912 = N(48√−3).) It corresponds to the quaternion algebra (−3, 2)_ℚ. Hilbert symbols: at 2, −3 ≡ 5 mod 8 gives (−3, 2)₂ = −1; at 3, (2/3) = −1; at ∞ the algebra is split. So it is the indefinite algebra of discriminant 6, ramified at 2 and 3. The recorded parity datum ε₂ = 1 of the P data sits at p = 2, one of its ramified primes. This is an observation only: both facts come from the same class, and no causal link is claimed.
4. **Split controls (these markings only).** In the recorded Q0 and Q2 markings, at most two nontrivial diagonal values lie on any line, and every line has signature (0,0). No vertex of this kind can carry a (1,1) piece. This is consistent with their class [1] and Witt index 4.

## 3. Not done, and next steps

**Not done.**
- No realization of the stratum (S-R1).
- No LMHS computation beyond the graph side.
- No period matrix.
- The core's period map was not computed; its nonconstancy is the classical import.
- No claim that every nonsplit datum has such a core.
- Nothing on ε_p beyond the observation in §2.3.
- The arithmetic of the monodromy of the core family is not examined: whether its triangle group is the arithmetic one of discriminant 6 was not checked.

**Next steps (proposed, each the PI's choice).**
- (i) A general version: for any datum, find a stratum whose single vertex carries all of Gr₁ at w = 3. Purely combinatorial, testable with this script.
- (ii) Ask whether, for nonsplit data under (H), the core is forced to be a quaternionic rank-2 datum whose algebra is ramified at the B1 prime. This is the parity question in a small setting.

Review requested on the face extension of the graph code (signs on non-trivalent faces) and on §2.2–2.3.

## 4. Revision log

- **r2 (14 Dec 2026),** after GPTHHOOWN02's review 6326913018 (ACCEPT): wording in §2.2 (active-line count; the alternative variation argument), §2.3 (the class is stated before the anisotropy test; norm check of the raw values) and §2.4 (scope: these markings only). No number changes.
