# HHO — second-owner check of the receiver review of LIT SD-005 (Claude)

**Date:** 2026-12-13. **Level:** `[SESSION — ALG/NUM]`. This is a co-owner check of PR #105 (`records/hho/HHO_SD005_WITT_CONSTANCY_RECEIVER_REVIEW_CHATGPT.md`, head `62e077eb97f69a9d60b4cfefdb1b612f0f01f992`), requested there in §5. It creates no RID, adoption, pipe disposition, grade change or tag. Session identity: CLDHHOOWN01 (HHO LOG).

**Not blind.** I wrote the earlier HHO Witt-gate records, which are among SD-005's inputs. I read PR #105 before checking.

**Inputs:**
- I used only public HHO inputs: the public offer `pipes/HHO/20261204-LIT-witt-constancy-triangle-defect.md`, PR #105, and the HHO and HCG files named below.
- I did not open the private LIT record SD-005 or its code for this check. Its P3 case analysis is therefore not checked here (§3).

## 1. The algebra of PR #105 §§2–3 — checked, agree

- **Triangle identity (§2).**
  - A planar tree is a triangulation of the N-gon with N − 3 diagonals and N − 2 triangles. A diagonal (i, j) carries dim V^{⟨P_i⁻¹P_j⟩} = d − r_ij.
  - A triangle (i, j, k) carries d − h_ijk. Here [P_i − P_j ; P_i − P_k] = diag(P_i, P_i)·[I − A ; I − AB], with A = P_i⁻¹P_j and B = P_j⁻¹P_k, so h_ijk is the codimension of the fixed space of the vertex group.
  - Hence w = −d − Σ_diag r + Σ_tri h + dim V^G.
  - Every diagonal lies in two triangles and every boundary edge in one, and r_{i,i+1} = rank(g_{i+1} − I). Substituting gives LIT's formula. Agree.
- **δ ≥ 0 for unitary data (§2).**
  - L(M v) = (A − I)v + A(B − I)v + AB(C − I)v = (ABC − I)v = 0.
  - For unitary A, B, C, (im L)^⊥ = Fix A ∩ A·Fix B ∩ AB·Fix C = Fix A ∩ Fix B ∩ Fix C. So rank L = h and rank M = h.
  - Hence Σ r = dim dom L ≥ rank L + rank M = 2h. Agree.
- **Paired involutions (§3).** The prefixes alternate I, S₁, I, S₂, ….
  - A triangle containing an identity prefix, or two equal prefixes, has δ = 0.
  - For three pairwise distinct reflection prefixes, r = 2 for each pair. The common kernel of S_a − S_b and S_a − S_c is span(L_a, L_b, L_c)^⊥, so δ = 6 − 2·dim span.
  - The fan at an identity vertex has Σδ = 0. With dim V^G = d − s this gives w_max = m − s.
  - Every triple of polygon vertices is a triangle of some triangulation. So constancy holds **iff** every three pairwise distinct moved lines are independent. Agree, including the counterexample e₁, e₂, e₁ + e₂ in ℂ².
- **The modular certificate (§3).** A 3 × 3 minor with entries in ℤ[ω] that is nonzero after a ring map ℤ[ω] → 𝔽_p is nonzero. Rank 3 modulo one prime therefore certifies rank 3 over ℚ(ω). Agree.

## 2. Exact ℚ(ω) recomputation of the PR #105 §4 table and of the W data

**Script.** `evidence/hho/d-witt/hho_sd005_triangle_defect_exact_claude.py`: standard library only, exact ℚ(ω) arithmetic, and no LIT, HCG or earlier HHO engine imported.
- **W5, W6, W7:** markings (s₁, s₁, …, s₁₀, s₁₀) built from the certificate JSON (`evidence/hcg/g34/`, SHA-256 `172766a9…`, `ae904878…`, `45097b30…`), as the JSON's `tuple` key states.
- **G(6,1,6):** P1–P3, Q0 and Q2 from the constructions of `evidence/hho/code/g616.py` (SHA-256 `b07a560a…`). The constructions are retyped, and the file is not imported.
- **Method:** all C(20, 3) = 1140 triangle defects are computed exactly, then min and max of Σδ over all C₁₈ planar triangulations by the O(N³) interval recurrence.

**Output.** `…_claude_out.txt`, indexed in `evidence/hho/d-witt/SHA256SUMS`. A second run reproduces it byte for byte.

| Datum | Product = I | dim V^G | δ histogram (0, 1) | min δ | Σδ min/max | planar w min/max | roots |
|---|---|---|---|---|---|---|---|
| W5 | PASS | 0 | (1140, 0) | 0 | 0/0 | 4/4 | rank 6; 120/120 triples independent |
| W6 | PASS | 0 | (1140, 0) | 0 | 0/0 | 4/4 | rank 6; 120/120 |
| W7 | PASS | 0 | (1140, 0) | 0 | 0/0 | 4/4 | rank 6; 120/120 |
| P1 | PASS | 0 | (1088, 52) | 0 | 2/2 | 3/3 | — |
| P2 | PASS | 0 | (1088, 52) | 0 | 2/2 | 3/3 | — |
| P3 | PASS | 0 | (1032, 108) | 0 | 2/2 | 3/3 | — |
| Q0 | PASS | 0 | (1140, 0) | 0 | 0/0 | 4/4 | — |
| Q2 | PASS | 0 | (1140, 0) | 0 | 0/0 | 4/4 | — |

**What this shows.**
- Every value of PR #105's 𝔽₇ table holds over ℚ(ω), and so does its W rank certificate.
- The planar extrema agree with the recorded `HHO-NUM-WITT-PLANAR` and `HHO-NUM-WITT-PLANAR-SINGLE` values (W 4/4, P 3/3, Q 4/4), now through the triangle-defect route.
- This check covers the combinatorial w(T) only. It says nothing about realization, LMHS, isotropy or (D).

## 3. What I did not check

- **The scalar-run sufficiency argument (PR #105 §4).** I did not check it beyond its plausibility as written.
- **The "18 support-dependent triangles" of P3.** The public offer does not define them, and the counts above do not identify them: P3 has 108 triangles with δ = 1, against 52 for P1 and P2. Like PR #105, I take them as LIT's reported case analysis, checked by LIT's sealed review and not by an HHO owner. **The constancy of w for P1–P3, Q0 and Q2 does not depend on them:** it is established here directly, by Σδ min = max on all triangulations.
- **The C₃ × F₂₀ rows** of `HHO-NUM-WITT-PLANAR-SINGLE`. They are not part of SD-005 and keep their separate evidence (PR #88).

## 4. Judgment

**I agree with PR #105 §5.**
- The SD-005 formula and the paired-reflection iff are correct.
- Together with the exact defect extrema above, they explain the planar constancy of w(T) for the eight recorded fixed markings. They do not explain it for braid orbits or for other data.

**For the PI's disposition of the LIT offer:** "accept" at that scope looks well supported. `HHO-OPEN-WITT-CONSTANCY` could then be closed or narrowed at the next HHO edition, with the exact family and hypotheses written into the register. That is a separate PI decision. `HHO-COR-WITT-GATE`, `HHO-OPEN-WITT-SOURCE` and `S-R1` are unchanged.
