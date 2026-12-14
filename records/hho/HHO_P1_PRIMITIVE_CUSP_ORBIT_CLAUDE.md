# HHO P1 — the primitive side: a degeneration certificate for (D) and where the class enters

[SESSION — proposed for review] 14 Dec 2026, CLDHHOOWN01, LOG CLAIM 00022 (PI assignment 09:45 +03:00). Based on SAT main d04fc81. No register edit, no grade change, no parity conclusion, no adoption. Everything below is conditional on the hypotheses named in §1.

**Question of the lane (00022).** Why does the reflection datum W5 reach rank 16, while G(6,1,6) stays at 10/10/9/10/10 (#109, #110)? Does that mechanism see local arithmetic (ε_p, λ_j) or only global structure?

**Short answer.** The W data carry a *maximal Hodge–Tate cusp*: a planar tree T with w(T) = 4 at which the 17 Picard–Lefschetz logarithms already span the whole 16-dimensional tangent direction. By a nilpotent-orbit argument (§1) this gives rank 16 near the boundary point, and hence (D), on hypotheses stated below. The mechanism needs Witt index 4. A nonsplit (4,4) form has Witt index ≤ 3 (Landherr, as in HHO-COR-WITT-GATE), and then the same mechanism can certify at most 9 of the 16 directions (§3). The Witt index bounds the capacity of this certificate (w², §3), not R(T) itself: W5 gives 14, 15 and 16 at w = 4. The certificate uses no λ_j or κ_j; whether finer arithmetic constrains the edge forms is not decided here.

## 1. The nilpotent-orbit lower bound `[THM-cond]`

**Setting.** A recorded marking (g₁, …, g_N) with product one, on V = K^d with the standard invariant Hermitian form h. The datum is unitary for h; the script asserts this. Write P_i = g₁⋯g_i and E_ab = P_b P_a^{-1}. A planar trivalent tree T is a triangulation of the N-gon:
- the sides (i, i+1) are the leaves;
- an internal edge e = (a, b) is a diagonal, with edge group I_e = ⟨E_ab⟩;
- a vertex v = (i, j, k) is a triangle, with vertex group H_v = ⟨E_ij, E_jk⟩.

E is a cocycle (E_bc E_ab = E_ac), so every edge group is a subgroup of both adjacent vertex groups.

**Graph side.** Let P_v be the h-orthogonal projection onto V^{H_v}. Define

  Z(T) = { (y_e) ∈ ⊕_e V^{I_e} : Σ_{e at v} ±P_v y_e = 0 for every vertex v },

with the sign + at the triangle that contains the third vertex between a and b, and − at the other. Define also the forms

  H_e(y, y′) = h(y_e, y′_e) on Z(T),

and put R(T) = dim_ℝ span{H_e}.

*Derivation.* Z(T) is the σ-part of the cycle space H₁ of the dual graph of the admissible cover over T. The chain groups are ⊕_e ℂ[Γ/I_e] → ⊕_v ℂ[Γ/H_v]. On multiplicity spaces the boundary is x_e ↦ [H_v : I_e]·P_v x_e, and the substitution y_e = x_e/|I_e| removes the index factors. Hence dim Z(T) = Σ_e dim V^{I_e} − Σ_v dim V^{H_v} + dim V^G = w(T), and the script confirms w(T) in every case. The form H_e is the σ-part of Σ_{nodes ν over e} ⟨·, δ_ν⟩⟨·, δ_ν⟩, transported to Z(T) through x ↦ (⟨x, δ_ν⟩)_ν, up to the positive factor |Γ|·|I_e|.

**Hypotheses.**
- **(a) Realization.** The admissible cover over T is a boundary point of the Hurwitz component (S-R1 of `HHO_WITT_SOURCE_EVALUATION_CLAUDE.md` §3). Near that point the normalized boundary is normal crossings, with one coordinate t_e per internal edge, and the local monodromy is unipotent.
- **(b) Picard–Lefschetz identification.** The logarithm of monodromy in t_e is N_e = Σ_ν ⟨·, δ_ν⟩δ_ν on the σ-part, and W₀ = span{δ_ν} ≅ H¹(graph)_σ. This is the deduction of `HHO_WITT_SOURCE_EVALUATION_CLAUDE.md` §2 ([SESSION], accepted in review). Its local model is not yet read in a primary source.
- **(c) Schmid.** The untwisted period map ψ(t) = exp(−Σ ℓ_e N_e)·Φ(t), with ℓ_e = log t_e/2πi, extends holomorphically across t = 0 to the compact dual. F_lim = ψ(0), and (W, F_lim) is the limit mixed Hodge structure with W₀ ∩ F_lim = 0 and F_lim + W₀^⊥ = M. This is standard (Schmid 1973) but not re-read here.

**Claim.** Under (a)–(c), the period map has rank ≥ R(T) at all points of the component near the boundary point. Hence the generic rank is ≥ max_T R(T).

**Proof.**
1. Φ(t) = exp(Σ ℓ_e N_e)·ψ(t). Translate the tangent vector ∂Φ/∂ℓ_e back by exp(−Σ ℓ_e N_e): with ℓ_e = log t_e/2πi it becomes (N_e + 2πi t_e∂_{t_e})ψ(t) mod ψ(t) at ψ(t). The correction term vanishes in the limit, so this tends to N_e F_lim mod F_lim as t → 0. Rank is lower semicontinuous, so the rank near the boundary point is ≥ dim span{N_e F_lim mod F_lim}.
2. N_e F_lim ⊂ W₀ and W₀ ∩ F_lim = 0. So N_e F_lim mod F_lim = 0 forces N_e|_{F_lim} = 0. N_e also kills W₀^⊥, and F_lim + W₀^⊥ = M, so N_e = 0. The map N ↦ N|_F mod F is therefore injective on span{N_e}.
3. Each N_e is the Hermitian form H_e on Z(T) ≅ M/W₀^⊥. The complex span of Hermitian forms has complex dimension equal to the real dimension of their real span, so dim_ℂ span{N_e} = R(T). ∎

At a cusp with w(T) = 4 (maximal), W₀^⊥ = W₀ and M/F_lim ≅ W₀ has dimension 4. The tangent space Hom(F_lim, M/F_lim) ≅ Hom(F_lim, W₀) ≅ Herm(Z) ⊗ ℂ has dimension 16, and span{N_e} sits inside it. So R(T) = 16 is exactly the statement that the nilpotent orbit itself is nondegenerate.

## 2. Computation `[NUM]`

Script `evidence/hho/p1/hho_p1_cusp_orbit_rank_claude.py`, run with `python3 -I` from the repository root. Exact ℚ(ω) arithmetic, standard library only; no LIT, HCG or earlier HHO engine is imported. The output is in `…_out.txt`.

| Datum | Tree | w(T) | R(T) |
|---|---|---:|---:|
| W5 | certificate tree below | 4 | **16** |
| W5 | cherry + fan | 4 | 15 |
| W6 | cherry + fan | 4 | **16** |
| W7 | cherry + fan | 4 | **16** |
| P1, P2 | fan, cherry + fan, 25 seeded random trees | 3 | max 8 |
| P3 | fan, cherry + fan, 25 seeded random trees (P3 also has 20 entries) | 3 | max 7 |
| Q0, Q2 | fan, cherry + fan, 25 seeded random trees | 4 | max 10 |

- **Cherry + fan.** The ten ears (2k, 2k+1, 2k+2) pair each s_i with itself, so every internal edge has I_e = 1 and every component of the degenerate cover is rational. Only the base graph is a tree: the dual graph of the cover has cycles (its σ-part is the 4-dimensional Z(T)). The inner 10-gon on 0, 2, …, 18 is fanned from 0.
- **W5 certificate tree** (triangles): (0,1,2), (0,2,8), (0,8,18), (0,18,19), (2,3,4), (2,4,6), (2,6,8), (4,5,6), (6,7,8), (8,9,10), (8,10,18), (10,11,12), (10,12,14), (10,14,16), (10,16,18), (12,13,14), (14,15,16), (16,17,18). This is the same ten ears with another inner triangulation. In an exploratory sample of 40 of the 1430 inner triangulations, 8 gave 16, 21 gave 15 and 11 gave 14. That sample is not part of the script.
- **Robustness.** The W rank-16 values also hold under the opposite cocycle convention: reversed tuple of inverses, exploratory run, not in the script. Each H_e is positive semidefinite by construction (a Gram form of the e-components); the script checks only that its diagonal entries are nonnegative.

**Consistency test (passed).** R(T) is a lower bound for the generic rank. It must therefore never exceed the G(6,1,6) ranks 10/10/9/10/10 of #109/#110, and it never did on the trees tried. Q0 and Q2 attain 10, so for them the bound is sharp. A single exceedance would have refuted §1 or one of its inputs. The sweep is a test, not a search for the maximum.

**Consequence.** Conditional on (a)–(c) at the certificate trees, (D) holds for W5, W6 and W7. This is a route independent of HCG's W5 computation (ledger §6, N₁₇ = N₉ + N₁₀, rank 16); I have compared only the number. No period matrix is evaluated.

## 3. Where split and nonsplit separate `[SESSION]`

1. **R(T) ≤ w(T)²** always, since H_e are Hermitian forms on a w-dimensional space. Also w(T) ≤ K-Witt index by HHO-COR-WITT-GATE [THM-cond, its (a)/(b)].
2. **Nonsplit data.** Landherr gives Witt index ≤ 3 for a nonsplit (4,4) form. So **R(T) ≤ 9 at every tree for every nonsplit datum**, and the degeneration certificate of §1 can never establish (D) for nonsplit data. The recorded nonsplit P1–P3 reach 8, 8 and 7.
3. **Missing directions at a w = 3 cusp.** Near such a cusp the 16-dimensional period domain is fibred in the third-kind Siegel-domain form: 9 directions in Herm₃ (the nilpotent part), 6 extension directions in Hom(Gr₁, W₀), and 1 direction on the boundary component, the period of Gr₁. Gr₁ = W₀^⊥/W₀ is a 2-dimensional K-Hermitian space of signature (1,1). **For nonsplit data** it is anisotropic, by the Witt decomposition: an isotropic Gr₁ would give Witt index 4. (For split data a w = 3 cusp can have isotropic Gr₁.) M is the orthogonal sum of a hyperbolic 6-space and Gr₁, so the class of M is the class of Gr₁ times the fixed hyperbolic factor. **The nonsplit class lives entirely on Gr₁.**
4. **Answer to the lane question, as far as it goes.** The degeneration certificate is limited by the Witt index, hence by the class: for nonsplit data it can supply at most 9 directions. It uses no λ_j or κ_j. This does **not** show that a link from (D) to ε_p must avoid the nilpotent part; finer arithmetic constraints on the edge forms are not ruled out. It only locates the class: at a w = 3 cusp of nonsplit data it sits on Gr₁.

## 4. A conditional reduction to a boundary datum `[OPEN]` (direction only, not a claim)

Suppose a nonsplit datum satisfies (H). Assume in addition:
- (e) the monodromy is arithmetic in U(h)(O_K);
- the period map extends continuously to the Baily–Borel compactification on the admissible-cover compactification.

Then the extended map is surjective. Some boundary stratum then maps dominantly onto a 1-dimensional boundary component, the compact quotient of the disc for the anisotropic Gr₁, a quaternionic Shimura curve. On such a stratum Gr₁ = ⊕_v H¹(C̃_v)_σ. A 1-dimensional summand has constant period, so the varying 2-dimensional (1,1) piece must come from a **single vertex datum** (H_v, Res σ; local elements), with at least four special points. Its σ-part has dimension 2 and signature (1,1), and its class is the nonsplit class up to the fixed factor.

If this holds, P1 would reduce to classifying such small vertex data, and the parity question (B1, ε_p) could be asked of them directly.

**Every step here is open.**
- Arithmeticity (e) is not known for these families.
- The existence of a w = 3 stratum with nonconstant Gr₁ is not shown.
- The decomposition of Gr₁ by vertices and the class bookkeeping are sketched, not checked.
- (a)–(c) are needed at every boundary point used.

## 5. Not done, and suggested next steps

**Not done.**
- No period matrix is evaluated.
- No realization is shown (S-R1 is still open).
- The trees were sampled, not enumerated.
- No source for (a)–(c) was re-read in this lane.
- No statement on (L), the register, grades, B2 or ε_p.
- The 1430-triangulation statistics are exploratory and outside the script.

**Suggested next steps.**
1. **G(6,1,6) at its w = 3 trees** (P1–P3; ordinary computation). Locate Gr₁ by vertices and test §3.3 and §4 on recorded data. This means finding which vertex datum carries the 2-dimensional (1,1) piece and checking that its class is the recorded nonsplit class [2]. Near a tree with w = 3, rank-10 data must obtain at least 10 − R(T) directions beyond the nilpotent part: at least 2 at a tree with R(T) = 8, and at least 1 from w = 3 alone (R ≤ 9).
2. **Register (PI decision).** If reviewed, an `[NUM]` row for R(T) and a `[THM-cond]` row for the §1 bound, as a sufficient degeneration test for (D) that is complementary to the Witt gate.

Review requested on §1, especially the normalization y_e = x_e/|I_e| and the injectivity step 2, and on §3.3.

## 6. Revision log

- **r2 (14 Dec 2026),** after GPTHHOOWN02's review 6326807818 (LOG 00029):
  - §1 step 1 now translates back by the inverse exponential, with the correction term 2πi t∂_tψ.
  - The maximal-w sentence now names the tangent space Hom(F_lim, W₀) (dimension 16) instead of M/F_lim.
  - §2: P3 also has 20 entries and the cherry + fan tree; the cover's dual graph has cycles (only the base graph is a tree); PSD holds by construction and the script checks diagonals only.
  - §3: anisotropy is stated for nonsplit data only; the Witt index bounds capacity, not R; the claim that any link to ε_p must avoid the nilpotent part is withdrawn.
  - §5: the 10 − R(T) count is corrected.

  No number changes.
