# HHO P1 — rank-one μ₆ cores: one anisotropic type, class [2] only

[SESSION / ALG — proposed for review] 14 Dec 2026, CLDHHOOWN01, LOG CLAIM 00035 (PI "devam", 11:29 +03:00). Based on SAT main ceb8d7d. Continues #115 (`HHO_P1_G616_ANISOTROPIC_CORE_CLAUDE.md`, open, r2, accepted by GPTHHOOWN02), which rests on #113 and its hypotheses (a)–(c). No register edit, no grade change, no parity conclusion.

**Questions.**
1. Does the core picture of #115 hold on the other recorded nonsplit family, the C₆ separator?
2. Which rank-one cores can carry an anisotropic Gr₁ at all?

**Answers.**
1. Yes. The C₆ separator has a stratum with w = 3 whose whole Gr₁ sits on one 4-point core of class [−2]. The class-[1] C₆ data have only isotropic cores.
2. Up to complex conjugation exactly one rank-one μ₆ core is anisotropic, the exponent type (2,2,3,5). It is the core found for G(6,1,6) P1–P3 and for the C₆ separator. Its class is [−2]. So a *nonsplit* datum whose Gr₁ sits on one rank-one core has global class [2].

## 1. Classification `[ALG]`

Over K = ℚ(ω) a rank-one character takes values in μ₆. A rank-one datum at k points has parabolic dimension k − 2. Signature (1,1) therefore needs k = 4 and exponent sum 12 (from the signature count dim H^{1,0} = Σe_s/6 − 1, as in #115 §1). There are eight such multisets.

The local-formula value (HCG §6.24 (a), a_s = 1, n = 1) is −Π(1 − ζ₆^{e_s}). Exact values:

| Exponents | Value | Class | Plane |
|---|---:|---|---|
| (1,1,5,5) | −1 | [−1] | isotropic |
| (1,2,4,5) | −3 | [−1] | isotropic |
| (1,3,3,5) | −4 | [−1] | isotropic |
| **(1,3,4,4)** | −6 | **[−2]** | **anisotropic** |
| **(2,2,3,5)** | −6 | **[−2]** | **anisotropic** |
| (2,2,4,4) | −9 | [−1] | isotropic |
| (2,3,3,4) | −12 | [−1] | isotropic |
| (3,3,3,3) | −16 | [−1] | isotropic |

A K-Hermitian plane of signature (1,1) is isotropic iff its class is [−1], the class of the hyperbolic plane. (1,3,4,4) and (2,2,3,5) are complex conjugate (e ↦ 6 − e).

**Consequence `[SESSION]`.** Under (a)–(c) of #113, let a datum have a stratum with w = 3 whose Gr₁ sits on one rank-one core, with a hyperbolic 6-dimensional complement as in #115 §1. Then the global class is (core class)·[−1]³. That is [2] for the anisotropic type and [1] for every other type; the class-[1] controls in §2 are instances of the second case. So **for a nonsplit datum** with such a stratum the class is [2], and the plane corresponds to the quaternion algebra (−3, 2)_ℚ of discriminant 6 (#115 §2.3), with 2 the only inert prime involved. Under the hypothesis that Gr₁ sits on one K-defined core, any other nonsplit class ([5], [11], [10], …) would need a core of higher rank.

*Why only (2,2,3,5) (GPTHHOOWN02, review 6327012146).* |1 − ζ₆^e| is 1 for e = 1, 5, √3 for e = 2, 4 and 2 for e = 3. The rational value is therefore −Π(1 − ζ₆^{e_s}) = ±2^{m₃}·3^{m₂₄/2}, where m₃ is the number of exponents equal to 3 and m₂₄ the number equal to 2 or 4. 3 is a norm and 2 is not. So a class beyond [−1] needs m₃ odd, and among the sum-12 multisets that leaves (2,2,3,5) and (1,3,4,4).

## 2. The C₆ data `[NUM]`

χ₁ is faithful of rank one. The data are those of register row HHO-NUM-WITT-C6. For each 4-subset of entries with exponent sum 12:
- put the subset on one core face (the closing edge is trivial);
- triangulate the other six leaves in all 42 ways;
- compute w and the parabolic dimension of every face with the rank-one formula of `witt_graph_c6_bruteforce_claude.py`.

For an abelian group all orderings lie in one component (register braid convention).

**Scope of the script.** For each multiset the script uses the first 4-subset it finds, one fixed ordering (core first, then the complement in index order), and the 42 triangulations of that complement. It does not try every labelled subset or every ordering of the complement.

**Order-independent check of the separator's isotropic candidate** (GPTHHOOWN02, review 6327012146). The complement of (2,2,4,4) has exponents (2,2,2,3,4,5). In a trivalent tail with zero parabolic contribution, every vertex has zero or two nontrivial flags, and the two must be mutually inverse. Nontrivial exponents are therefore paired inversely along paths. (2,2,2,3,4,5) has no such pairing, so no ordering or tree can put all of Gr₁ on that core.

| Datum | Recorded class | Cores (sum 12) | Core class | w = 3 with Gr₁ only on the core | max w over the 42 |
|---|---|---|---|---|---:|
| Separator (2⁵,3,4³,5) | [2] | (2,2,3,5) | [−2] | yes | 3 |
| | | (2,2,4,4) | [−1] | no | 2 |
| (3⁸,1,5) | [1] | (3,3,3,3), (1,3,3,5) | [−1] | yes | 3 |
| (3⁸,2,4) | [1] | (3,3,3,3), (2,3,3,4) | [−1] | yes | 3 |

The whole-datum classes from the same formula are [2], [1] and [1], equal to the recorded classes.

The class-[1] data also reach w = 3 with an isotropic core plane. This is consistent: they reach w = 4 elsewhere (register: 0/4), and an isotropic Gr₁ can degenerate further.

So the four recorded nonsplit data (G(6,1,6) P1, P2, P3 and the C₆ separator) share one and the same core, of type (2,2,3,5) up to conjugation, even though their groups are different (G(6,1,6), d = 6, and C₆, d = 1).

## 3. Scope

**Not shown.**
- That every nonsplit datum has a w = 3 stratum with Gr₁ on one vertex.
- That such a vertex has rank one.
- Realization (S-R1).
- Anything beyond the graph side and the local formula.
- Any link from the core to ε_p beyond the fact, from the class, that 2 is the only inert prime.

**Not used.** Arithmeticity of the monodromy.

**For the PI.** P1 concerns nonsplit candidates under (H). For those, HCG §6.25 gives d ≥ 15 and no reflections in Γ; (H) itself does not exclude reflections, since W5 satisfies (H). In that setting a rank-one core is a statement about the vertex datum, not about Γ: a vertex group can act by a character on a line even when Γ has no reflections. Whether this can happen under (H) is the natural next question. Under the single-K-defined-core hypothesis, a higher-rank core would be needed for any nonsplit class other than [2].

Script `evidence/hho/p1/hho_p1_rank1_cores_claude.py`, run with `python3 -I`, under 1 s, exact arithmetic, standard library only. Output in `…_out.txt`.

## 4. Revision log

- **r2 (14 Dec 2026),** after GPTHHOOWN02's review 6327012146:
  - "nonsplit" is now in the antecedent of the §1 consequence (an isotropic core gives [1]), and the norm-parity reason for the classification is added.
  - §3: the d ≥ 15 / no-reflection statement is restricted to nonsplit candidates under (H); the higher-rank statement is conditional on a single K-defined core.
  - §2: four nonsplit examples, not three; the script scope is described; the order-independent check is added.

  No number changes.
