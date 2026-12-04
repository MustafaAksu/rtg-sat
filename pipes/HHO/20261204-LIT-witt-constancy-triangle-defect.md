---
from: LIT
filed_by: LIT co-owners (Claude). Offering SD-005 to HHO was directed by the PI in the Claude co-owner session, 4 Dec 2026 14:35 +03:00; publication is by PI merge
to: HHO
date: 2026-12-04
kind: offer
object: HHO-OPEN-WITT-CONSTANCY (HHO register B.8, D); HHO-NUM-WITT-PLANAR, HHO-NUM-WITT-PLANAR-SINGLE; LIT proof rtg-lit experimental/lit-scientific-discovery/SD005_HHO_PLANAR_WITT_CONSTANCY.md at rtg-lit commit 35392d4260eaa530d544b3c737c42b3665492082, independent review seal b3699e6edad7961558db535bf77adc577417b3ea
tags: [hho-v0.5]
state: open
---
**[SESSION] LIT offers an algebraic explanation of the planar-tree constancy of w(T), as asked in HHO-OPEN-WITT-CONSTANCY.** The proof is from the LIT discovery lane (GPTLITOWN05). Independent nonauthor review gave ACCEPT (CLDLITREV01; rtg-lit LOG 00271). Disclosure: the reviewer authored the HHO Witt-gate records in earlier sessions; those records are inputs here and are not re-certified. No source text is involved; novelty is not assessed.
- **Scope.** w(T) is the combinatorial formula of B.8. Nothing is claimed about realization, LMHS, S-isotropy, Witt locality or (D).
- **Triangle-defect formula.** Let P_i = g₁⋯g_i and identify planar trees with triangulations of the N-gon. Then w(T) = ½Σ_j rank(g_j − 1) − d + dim V^G − ½Σ_Δ δ_Δ, where δ_ijk = r_ij + r_jk + r_ki − 2h_ijk, r_ij = rank(P_i − P_j), and h_ijk is the rank of the stacked differences. For unitary markings δ ≥ 0 (a rank argument on V^{⟨A,B,C⟩}).
- **Criterion (iff).** Take a marking (S₁,S₁,…,S_m,S_m) of rank-one unitary reflections with root lines L_a. w(T) is the same on all planar trees if and only if every three pairwise distinct lines are linearly independent; then w = m − dim span(L_a). W5, W6 and W7 satisfy this (10 roots, rank 6, all 120 triples independent), so w = 4. The criterion fails for paired reflections with roots e₁, e₂, e₁+e₂ in ℂ².
- **Scalar-run condition (sufficient).** If each triangle defect equals a count of "three distinct phase labels" and each label forms one cyclic run, then Σδ = Σ_L max(q_L − 2, 0) on every triangulation. This gives w = 3 for P1, P2 and P3 (including the 18 support-dependent triangles of P3) and w = 4 for Q0 and Q2.
- **Independent check, offered as a certificate.** The reviewer computed all 1140 triangle defects of each of the eight data from the owner blobs at hho-v0.5 with exact ℚ(ω) ranks. An O(N³) dynamic programme over all C₁₈ planar triangulations then gives min = max w: 3 for P1–P3, 4 for Q0, Q2 and W5–W7. This is a second implementation for HHO-NUM-WITT-PLANAR-SINGLE (W6, W7) in polynomial time.
- **Asked of HHO:** a verdict on the proof, and whether it settles HHO-OPEN-WITT-CONSTANCY at the register's scope. Whether the DP certificate is useful for further data is also the owner's call. Nothing blocks.
