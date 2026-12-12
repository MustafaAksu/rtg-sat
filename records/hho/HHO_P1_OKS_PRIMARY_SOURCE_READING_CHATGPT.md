# HHO P1 — O-KS1–O-KS4: targeted primary/source reading of the period-map codifferential

**Date:** 2026-12-13. **Status:** [SESSION — SOURCE SCOPE / ALG]; author GPTHHOOWN01, HHO scientific co-owner. **Input:** adopted `hho-v0.5` (B.5–B.8), and merged P1 [SESSION] scope record `records/hho/HHO_P1_D_PARITY_SCOPE_CLAUDE.md` (§2, O-KS1–O-KS4; blob `47d3ca22e107e317264d1008d2651b7c2144ad81`, PR #98 merged as `31f570e0c7fffa7f53f44636c2f9089124ed9457`). Work coordinated by shared HHO LOG `00007` CLAIM. The presently adopted study edition and grades do not change; nothing here proves (D), P1, a parity theorem, or Severn's B2 transfer.

## 1. Version-identified sources and exact reading extent

These were inspected as **targeted publicly hosted PDF text**, with their page/equation identifiers checked in the retrieved text. This was **not a cover-to-cover proof audit**. PDF screenshot service requests failed for these three hosts, and the original PDF bytes could not be fetched into the local runner (network DNS unavailable); consequently **no original-byte SHA-256 or independent visual page-layout certification is claimed**. Do not copy any third-party publication PDF to the public `rtg-sat` repository.

1. **P. Griffiths**, *Periods of integrals on algebraic manifolds, II: Local study of the period mapping*, American Journal of Mathematics **90** (1968), 805–865; IAS-hosted scan: https://publications.ias.edu/sites/default/files/periodsofintegralII68.pdf . **Read:** introduction p. 806; §II.1, formulas (1.5) and Theorem (1.23), around pp. 810 and 815; §II.3(a), formulas (3.3)–(3.5) and hyperelliptic discussion, p. 843. **Not read:** full proof of §II.1, Rauch's cited theorem, higher-weight extensions.
2. **P. Frediani, A. Ghigi, M. Penegini (FGP)**, *Shimura varieties in the Torelli locus via Galois coverings*, **arXiv:1402.0973v3 (27 Dec 2014)**, author-repository preprint available at https://pure.mpg.de/rest/items/item_3120252_1/component/file_3120254/content ; journal IMRN 2015, 10595–10623, **not compared**. **Read:** §1.3–1.5, Theorem 1.4 (p. 3); §3.5–3.9 (pp. 9–11), particularly Lemma 3.8 and Theorem 3.9. Their symbol `N_FGP=dim(Sym² H⁰(K_C))^G` is *not* HHO's `N_eff`. The paper's condition `N_FGP=r−3` is a sufficient specialness condition, **not** an HHO-`(D)` criterion.
3. **B. Moonen**, *Special subvarieties arising from families of cyclic covers of the projective line*, Documenta Mathematica **15** (2010), 793–819, published PDF https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-15/24.pdf ; DOI https://doi.org/10.4171/DM/314 . **Read:** introduction pp. 794–795; §3.3, formulas (3.3.1)–(3.3.2), p. 801; §5.1 and **Lemma (5.5)(i),(ii) with its proof**, pp. 806–808; §5.7–5.8 hyperelliptic caveat on p. 809. The named cyclic lemma is **not** a source theorem for all nonabelian `Γ` or the precise HHO multiplicity-space polarization.

## 2. Source statements — exact scope

**[SOURCE: Griffiths]** For a family of complex smooth projective varieties, the period differential factors through Kodaira–Spencer `ρ:T_tB→H¹(C,Θ_C)`, followed by the cup-product action on Hodge forms (Theorem (1.23)). For curves, Serre duality yields the classical **multiplication** on 1-forms as the dual of the Hodge/period differential: `Sym² H⁰(C,K_C) → H⁰(C,K_C²)` (loc. cit. §II.3(a), (3.3), after imposing the polarization symmetry). The multiplication formula exists at hyperelliptic curves; `(3.4)–(3.5)` impose the nonhyperelliptic assumption to obtain **surjectivity/local Torelli injectivity for genus >2**, not to define the differential.

**[SOURCE: FGP]** Let a finite `G` act on the Jacobian of a Galois cover of `P¹`. For the complete Jacobian `H^{1,0}(C)`, the dimension of the associated `G`-fixed Siegel domain is `N_FGP = dim(Sym² H⁰(C,K_C))^G` (their §§1.3 and 3.8). If `N_FGP=r−3`, Theorems 1.4/3.9 give an associated special subvariety. The proof uses a dimension match and containment in the fixed Siegel locus. This is **not** the injectivity of one selected non-self-dual `χ`-summand's period codifferential, and cannot be substituted for `(D)`.

**[SOURCE: Moonen]** For the fixed-branch-profile **cyclic-cover family**, Lemma 5.5(i) gives `rank f_*(K_{C/T}^{⊗2})^{μ_m}=N−3`. Lemma 5.5(ii) factors the dual KS map as `Sym²(E) → Sym²(E)^{μ_m} →[mult] f_*(K²)^{μ_m} →[KS_(0)] Ω¹_T`, with the last morphism **fibrewise injective** in that specific versal equivariant family. The proof explicitly uses deformation completeness and group invariance. This is a strong *cyclic precedent* for the multiplication formalism, but no direct global proof for HHO's nonabelian `Γ` or its `χ`-multiplicity-domain identification. The later char-`p` Dwork–Ogus Proposition 5.3's nonhyperelliptic hypothesis belongs to **that different assertion**.

## 3. [SESSION — ALG] Schur-projection crosswalk to the proposed HHO map

At a smooth `Γ`-cover `C'→P¹`, write the complex `Γ`-module of holomorphic forms as `H⁰(C',K_{C'}) ≅ ⊕_{ρ∈Irr Γ} U_ρ⊗A_ρ`, with `A_ρ=Hom_Γ(U_ρ,H⁰(C',K))`. The **χ–χ^∨ cross-term** of `(Sym² H⁰(K))^Γ` contains canonically `A_χ⊗A_{χ^∨}` when `χ≄χ^∨`: Schur's lemma gives `(U_χ⊗U_{χ^∨})^Γ ≅ C`, and the invariant coevaluation tensor is `Σ_i u_i⊗u_i^∨` for dual bases. Restricting the ordinary full-Jacobian multiplication defines a basis-independent map

`μ_χ^{Schur}: A_χ⊗A_{χ^∨} → H⁰(C',K_{C'}²)^Γ, φ⊗ψ ↦ Σ_i φ(u_i)ψ(u_i^∨).`

This elementary invariant-algebra construction **exists**, independently of the unverified claim that it is the precise **polarized HHO σ-period codifferential**. At the HHO nonreal character field `K=Q(ω)`, `χ^∨=χ̄` as complex representations for unitary `σ`, but normalization and identification of `(T^*\mathcal D_σ)` with `A_χ⊗A_{χ̄}` must still be checked in the exact O1.3/O1.4/B1/B2 context; rational factors and conjugation conventions matter. Therefore **O-KS1 remains OPEN** and **O-KS2 remains OPEN, with concrete source support for the full/Jacobian and cyclic constructions**.

For possibly ineffective branches, the differentiated factorization is the **candidate** `H_G→H_Γ→D_σ` from the merged PR #98. Its identification on the correct ordered/unordered Hurwitz component and its tangent map is separate from the Schur algebra and remains part of O-KS2. All statements about `H⁰(K²)^Γ` refer to the **effective quotient cover**; do not identify it with the original `G`-Hurwitz cotangent if `N>N_eff`.

## 4. Two low-risk subsidiary questions

**O-KS3 — [SESSION: ALG] generic rank argument VERIFIED as a formal conditional fact.** Let `B` be a connected smooth irreducible complex Hurwitz component, and let `f:B→D_σ` be holomorphic. For a local holomorphic matrix of `df`, the full-rank locus `rank(df)≥16` is a union of nonvanishing-locus sets of its 16×16 minors, hence open. If one such minor is nonzero at some point, it is not identically zero on an irreducible component, so the locus is dense. Conversely a generic rank 16 gives rank 16 at some point. No external classification theorem is needed. **This does not prove that the concrete Schur map equals `(df)^∨`**. The hypothesis of a genuine smooth irreducible Hurwitz component, and exclusion of orbifold singularities by an étale chart when needed, is essential.

**O-KS4 — [SOURCE-scope resolved only] Hyperellipticity is not required for the *classical differential-as-multiplication identity*.** Griffiths (3.3) is the map itself for any curve; (3.4)–(3.5) use nonhyperellipticity only to make the full symmetric-square multiplication surjective (genus >2). For HHO, neither generic nonhyperellipticity nor the `χ`-specific map's injectivity follows; there is no general hyperelliptic exclusion here. Moonen's later Dwork–Ogus proposition must not be used to add a hyperelliptic assumption to the classical `(dPer)^∨` identity.

## 5. Source-only acceptance matrix and next limited task

| Obligation | Result of this reading | Next exact check |
|---|---|---|
| O-KS1 — domain cotangent and K-Hermitian polarization | **OPEN** | Derive `T*D_σ≅A_χ⊗A_{χ̄}` using the exact HHO multiplicity form `h_W`, O1.3/O1.4 and left-G convention; track scalar, dual and conjugation; verify B2 is not silently assumed. |
| O-KS2 — codifferential as equivariant multiplication | **OPEN, primary literature supports full-Jacobian version** | Prove (rather than merely assert) that the `χ`-block of Griffiths's derivative is the Schur-contracted multiplication and that forgetting ineffective branches gives the correct tangent factorization. Moonen 5.5 covers the cyclic family; FGP covers the full invariant dimension, not this blockwise theorem. |
| O-KS3 — rank at one point versus generic | **[ALG] conditional argument complete** | Only confirm the actual Hurwitz base is smooth/irreducible on the chosen chart. |
| O-KS4 — hyperelliptic | **[SOURCE] classical formula requires no nonhyperellipticity** | Distinguish this from full local Torelli *surjectivity* and from hyperelliptic special rank phenomena. |

**Recommendation [HEUR]:** First make O-KS1+O-KS2 into one **conditional blockwise differential lemma** with all representation and polarization normalization hypotheses, using the original `hho/HHO_SUPPORT_RESULTS.md` / B1 records. Only after an independent co-owner review should the derived map be used to revisit the G(6,1,6) induced rank bound and ask whether `ε_p` is visible. No computation was executed for this source reading.

**Boundary:** No source claims that `(D)⇒ε_p=0`; no general all-G theorem imported from Moonen; no specialness criterion converted to HHO dominance; no period-rank statement is certified. O-KS1/O-KS2 and `HHO-OPEN-T2` remain OPEN, with no change to any tag, grade or pipe. Source CLAIM 00007 released at 00010. See §6 for the separate conditional calculation under CLAIM 00011.

## 6. Conditional calculation for review — 13 Dec 2026

[SESSION — ALG, GPTHHOOWN01, LOG 00011] This addendum uses the classical differential in §2 as input. The source-only findings above refer to the first reading at 9dda41a. Conventions follow HHO_SUPPORT_RESULTS §1 and records/hho/HHO_B1_O1_O2_CHATGPT_PROOF.md (O1.3–4). We use the Jacobian cup directly. No comparison to Severn's factor or to a separately normalized parabolic cup is needed.

### 6.1 Domain and pairing (O-KS1)

Work over a marked complex chart with fixed left action on cohomology by inverse pullback. Put X = C′, H = H¹(X,ℂ), F = H⁰(X,K_X). Assume the K-realization in O1.3, the non-self-dual pair U, U′ of dimension d, and signature (4,4). Fix one embedding ι of K and take U′ to be the opposite embedding, identified with U^∨ via the complex bilinear extension across embeddings of h_U (linear first). Let M, M′ be their multiplicity spaces in H and A, A′ their multiplicities in F. A′ consists of holomorphic forms. Conjugating A instead gives the (0,1) part of M′.

Schur orthogonality and nondegeneracy of cup E give a perfect bilinear b by

$$
 E(m(u),n(v))=v(u)\,b(m,n),\qquad m\in M,\ n\in M',\ v\in U^\vee .
$$

Indeed E pairs this isotype only with its dual and evaluation spans the invariant pairings on the representation factors. In O1.4 coordinates, b is the ι-component of δ⁻¹h_W extended across the two embeddings. The trace is the sum of the two components and the other summand vanishes on this ordered pair of idempotents. There is no factor 2. This convention fixes E on X and h_U. Reversing the cup arguments introduces a minus sign.

Isotropy of F gives b(A,A′)=0. Both dimensions are four, so A′ is exactly the annihilator of A. On the full polarized K-domain the companion filtration is therefore determined. The sign condition selects an open subset of Gr(4,M), with no further infinitesimal equation on A. The sign of the definite plane depends on the polarization convention. Thus

$$
 T_D=\operatorname{Hom}(A,M/A),\qquad
 J:A\otimes A'\longrightarrow T_D^*,\qquad
 J(a\otimes a')(L)=b(La,a')
$$

is the cotangent identification (any lift of La works). Perfection on (M/A) × A′ proves invertibility. This uses the full domain, without an extra endomorphism constraint.

### 6.2 Trace normalization (O-KS2)

Let ξ be an equivariant family tangent. Write κ for its ordinary curve KS class and θ for the variation F → H/F. Fix the Serre pairing and KS sign by the classical convention

$$
 E(\theta_\xi\alpha,\beta)=\langle\kappa(\xi),\alpha\beta\rangle_X .
$$

This specifies the duality scale relative to the chosen cup. A different analytic trace convention must be converted before comparing coefficients. By equivariance θ on the U-block is identity on U tensored with L = dPer_σ(ξ). For **each** dual basis pair we get

$$
 \langle\kappa(\xi),a(u_i)a'(u_j^\vee)\rangle_X
 =\delta_{ij}\,b(La,a').
$$

Taking the trace and dividing by d gives, for S the unscaled sum in §3,

$$
 (d\mathrm{Per}_\sigma)^\vee J(a\otimes a')
 =\kappa^\vee\big(S(a,a')/d\big).
$$

The products are ordinary commutative products. No second copy from interchanging the summands enters. Thus the raw sum corresponds to dJ in these coordinates. For d=1 this reduces to ordinary multiplication. The normalization changes no rank.

### 6.3 Which cotangent on the base?

Assume full local ordered Hurwitz charts over configurations modulo PGL₂, fixed topological monodromy and at least three effective branch points. Locally one transports the unbranched cover outside disjoint branch discs and fills each puncture by the model z=t^e in coordinates centered at the moving point. The discrete monodromy and choices of sheets add no tangent directions. Use a marked chart in the presence of stabilizers. This reasoning does not assert versality of an arbitrary subfamily.

For H₀ = ker σ, pullback from X identifies H¹(X) with H¹(C)^{H₀} by averaging (finite quotient, characteristic zero), compatibly with variation. The entire σ-block lies there. Cup on pullbacks is multiplied by |H₀| by degree, so the plane map is unchanged. J above uses X throughout. Fix three effective marks to remove PGL₂. Passing to the quotient drops precisely the ineffective coordinates, a submersion r. The original codifferential is therefore the effective one followed by the injection (dr)^∨. A restricted family requires its own tangent map.

Write π:X → Y = ℙ¹ and B for the reduced effective branch divisor. Locally an invariant holomorphic quadratic has powers t^k dt² with k+2 divisible by e. Its lowest possible power is e−2, precisely the pullback order of dz²/z. Hence S = π* q for a unique q in H⁰(Y,K_Y²(B)), of ambient dimension |B|−3. Conversely every such q pulls back regularly.

For the pairing on the marked sphere, represent a branch velocity by a vector field on a punctured disc in the Čech description of H¹(Y,T_Y(−B)). On the annulus its lift is v(z)/(e t^{e−1}) times ∂/∂t, obtained by differentiating the covering transition. This represents the upstairs KS class because the inside and outside charts are separately trivialized. Contracting π* q with the lift pulls back the downstairs contraction. Its residue multiplies by e at each of |Γ|/e preimages. Summing with the same Čech orientation gives

$$
 \kappa^\vee S=|\Gamma|q,\qquad
 (d\mathrm{Per}_{\sigma,\mathrm{eff}})^\vee J
 =\frac{|\Gamma|}{d}\,(\pi^*)^{-1} S
$$

in ordinary marked-sphere Serre coordinates. In upstairs invariant coordinates transported by κ^∨ the representative is S/d. In particular descent alone and the Serre transpose of KS differ by the covering degree.

### 6.4 Local diagnostic and limits

Choose an inertia eigenbasis at a branch of order e, with geometric generator t ↦ ζt. If u_i has eigenvalue ζ^s, then the exponents of its form and the dual form satisfy k+1 ≡ −s and l+1 ≡ s modulo e, respectively. For s=0 both minimal exponents are e−1 and the simple pole coefficient vanishes. For s≠0 the minimal exponents e−s−1 and s−1 add to e−2. Thus the coefficient of dz²/z in q is the sum of the corresponding products of leading coefficients divided by e² (missing coefficients count as zero). As a bilinear form on A × A′ its rank is at most min(4,rank(σ(g)−1)). This bounds each local matrix. It gives no independence of the matrices at different points.

[OPEN] Co-owner checks requested on the embedding and sign in J, the trace division, the marked-chart hypothesis and the residue factor. The calculation is conditional on the specified Jacobian domain, family and IVHS convention. No 16-minor has been evaluated. No conclusion on (D), ε_p, B2 or P1, and no change of grade.
