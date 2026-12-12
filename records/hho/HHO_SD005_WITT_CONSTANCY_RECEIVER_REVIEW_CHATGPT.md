# HHO — receiver-side review of LIT SD-005 planar Witt constancy

**Date:** 2026-12-13. **Status:** [SESSION — ALG/NUM, non-blind co-owner technical assessment]; no RID, adoption, pipe disposition, claim-grade revision or tag. **Session identity:** GPTHHOOWN01; coordination CLAIM in HHO shared LOG 00005. The author of the LIT discovery was GPTLITOWN05 (another ChatGPT session); therefore the present assessment is **not** described as an independent blind nonauthor review. LIT's recorded independent cross-family review is a separate event.

## 1. Exact input and disclosure boundary

- **Governing HHO:** adopted `hho-v0.5`, tag commit `90537b4f062ae4b4025b3de3ec0404ff77cbdb6e`; `hho/HHO_CLAIM_REGISTER.md` B.8, D, Git blob `9d9090b58243879c914b80ed55f179330d385e84`. It defines only the **combinatorial** graph Euler number
  `w(T)=Σ_{internal e} dim V^{I_e}−Σ_v dim V^{H_v}+dim V^G`.
- **Public offer:** `pipes/HHO/20261204-LIT-witt-constancy-triangle-defect.md` on SAT `main`, blob `c14f4cf08a9fb146740c61bf850720d2e7fad8cf`, `state: open`. It names the LIT original SD-005 at private `rtg-lit` commit `35392d4260eaa530d544b3c737c42b3665492082`, record blob `2364a4b82cbf06447d1434d4144cf6ef1c385329`, and the separately sealed Claude nonauthor-review commit `b3699e6edad7961558db535bf77adc577417b3ea`.
- **Reading:** opened the entire LIT proof and the review-seal message for a **non-blind source-scoped HHO intake assessment**. Its original JS/input/output and author-supplied results were inspected for method boundaries, but **not executed**. No private LIT file, code, prose passage or third-party PDF is copied here. Formulas below are mathematical analyses of propositions already disclosed in the public offer, with new checks derived from **public HHO source bytes**.
- **Owner input hashes:** original W5/W6/W7 HCG certificate JSON Git blobs respectively `02cd22ca14cb8ecc8c66d76eec373293983de896`, `67d7e22f362182551c216ce753d63c1001bf9a84`, `02a30269b813c5eb9336983a7420bcb7c5fcd49b`. The original monomial source is `evidence/hho/code/g616.py`, blob `9789b52550445c1ac7c5e3e0eccab088bd551803`; all pinned at `hho-v0.5`. HHO's earlier exact DP and replay are **context**, not re-certified by this review.

## 2. Triangle-defect identity [ALG — ACCEPT at combinatorial scope]

For `g_1...g_N=I`, put `P_i=g_1...g_i` (`P_0=P_N=I`); vertices of the N-gon are `0,...,N−1`. Define `r_ij=rank(P_i−P_j)`, `h_ijk=rank([P_i−P_j;P_i−P_k])`, and `δ_ijk=r_ij+r_jk+r_ki−2h_ijk`. A diagonal carries fixed-space dimension `d−r_ij`; a triangle vertex carries `d−h_ijk`. There are `N−3` diagonals and `N−2` triangles, so

`w(T)=−d−Σ_{diagonal}r_ij+Σ_{triangle}h_ijk+dim(V^G)`.

Counting each boundary edge once and each diagonal twice across triangles yields the identity disclosed by LIT:

`w(T)= (1/2) Σ_{j=1}^N rank(g_j−I)−d+dim(V^G)−(1/2)Σ_{triangle in T}δ_triangle.`

This is algebraic; it does not assert that a tree is realized as a geometric Hurwitz boundary. The cyclic wrap boundary product has the rank of `g_N−I`.

**Unitary nonnegativity:** for triangle increments `A,B,C` with `ABC=I`, set `U_X=im(X−I)` and `L:U_A⊕U_B⊕U_C→V`, `L(x,y,z)=x+Ay+ABz`. For unitary matrices, the orthogonal complement of `im L` is the common fixed space, so `rank L=h`. The map `M:V→U_A⊕U_B⊕U_C`, `v↦((A−I)v,(B−I)v,(C−I)v)`, has rank `h`, and `LM=0` by `ABC=I`. Hence `Σ r=dim domain(L)≥2h`, i.e. `δ≥0`. No Witt-class, S-isotropy or LMHS conclusion follows.

## 3. Adjacent paired involutions [ALG — ACCEPT for the stated iff]

If the fixed marking is `(S_1,S_1,...,S_m,S_m)` with unitary rank-one involutions and moved lines `L_a`, its polygon prefixes alternate `I,S_1,I,S_2,...`. Let `s=dim(span(L_a))`. The fan at an identity prefix has all triangle defects zero. Thus `max_T w(T)=m−s`.

For distinct lines, the difference of the two rank-one orthogonal projections has rank two. A triangle with three **pairwise distinct** reflection prefixes has defect `6−2·dim(span(L_a,L_b,L_c))`; if an identity prefix occurs or two prefixes coincide, its defect is zero. Therefore every planar tree has the same `w=m−s` **iff every three pairwise distinct moved lines in the set are independent**. Conversely any dependent triple occupies one triangle of some triangulation and produces a strictly lower `w`. Repeated lines in the list are allowed. The `C^2` example with lines `e_1,e_2,e_1+e_2` disproves unconditional paired-reflection constancy.

**Independent public-source rank certificate:** the original 10 root vectors of each of W5/W6/W7 have coordinates in `Z[ω]^6`. I wrote a separate modular Gaussian-rank calculation using the specializations `ω↦2 mod 7`, `ω↦3 mod 13`, `ω↦7 mod 19` (each satisfies `ω²+ω+1=0`). For **each** of the three data, in **each** residue field: full root rank **6**, and **120/120** three-root subsets have rank **3**. Nonzero minors modulo any one prime are nonzero over `Q(ω)`; these modular observations therefore *certify* all 120 characteristic-zero triple independences and span rank six. The iff gives `w=10−6=4` on every recorded planar tree. This run used the three original HHO JSON roots, not LIT's transcribed fixtures.

## 4. Scalar-run sufficiency and monomial checks [SESSION — scoped acceptance]

The public-offer hypothesis writes each triangle defect as a sum, over scalar-support lines, of indicators that three vertex labels are distinct, with **one cyclic run for each value on each line**. Under these *two explicit hypotheses*, any quadrilateral flip preserves the total number of three-label triangles: the repeated label, when present, occurs in cyclically adjacent positions. A fan then counts `max(q_L−2,0)` per line. This proves the proposed criterion as **sufficient**, not necessary, for generic markings.

For P3, independence of the involved support lines fails in 18 reported triangles; the source's case analysis explains compensation of the pair-rank defect by the common-fixed codimension. This **exception list and its exact Q(ω) case calculation were reported in LIT and separately checked by its sealed Claude review; they were not rederived exactly in this HHO session**. We do not silently promote a characteristic-7 test to proof in characteristic zero.

**Fresh finite-field diagnostic, no LIT executable import:** reconstructed the literal `D(i,e)` and `T(i,j,a)` marking conventions and cases from the original public `g616.py` in an independently written JS matrix/rank/triangulation DP over `F_7` with `ζ_6=3`. All 20-fold products are identity. For each of five data, all `C(20,3)=1140` triangle defects were calculated; the dynamic recurrence over polygon triangulations has the following defect-sum extrema:

| datum | triangle δ histogram (0,1) over 1140 | min Σδ | max Σδ | resulting planar w min/max |
|---|---|---:|---:|---|
| P1 | (1088,52) | 2 | 2 | 3/3 |
| P2 | (1088,52) | 2 | 2 | 3/3 |
| P3 | (1032,108) | 2 | 2 | 3/3 |
| Q0 | (1140,0) | 0 | 0 | 4/4 |
| Q2 | (1140,0) | 0 | 0 | 4/4 |

This corroborates the exact `Q(ω)` evidence already recorded by the independent LIT reviewer; it is **not** a standalone exact Q(ω) rerun of these five cases. The owner-side graph Euler and associated classes are not independently recomputed here.

**Algorithmic scope:** after precomputing the `O(N³)` triangle-defect values, minimum/maximum total defect over all planar triangulations follows from the `O(N³)` interval recurrence `F(i,j)=ext_{i<k<j}[F(i,k)+F(k,j)+δ(i,k,j)]`. The total arithmetic complexity also includes the rank calculations and therefore depends polynomially on `d`; `O(N³)` strictly describes the DP stage with a rank oracle/precomputed defects. No explicit enumeration of `Catalan(18)=477638700` trees was performed in this review.

## 5. Receiving judgment and boundaries

**Scientific judgment: ACCEPT the disclosed SD-005 derivations as [SESSION] owner-scope analytical explanations for the *eight fixed-marking HHO planar families*:**
1. the general triangle formula and unitary `δ≥0`;
2. the exact iff for paired rank-one unitary involutions; W5/W6/W7 all satisfy it;
3. the scalar-run sufficient condition and its supported P1/P2/P3/Q0/Q2 application, with the P3 exceptional-case source attribution;
4. the exact polynomial-size DP method, with matrix-rank cost separately identified.

This meets the *mathematical-content objective* of `HHO-OPEN-WITT-CONSTANCY` **for the recorded fixed markings**; it does **not** mean that an HHO claim RID is already accepted, that any general braid orbit has constant w, or that the historical adopted `hho-v0.5` OPEN row is edited. In the successor HHO edition the PI/owner may decide whether to close this scoped OPEN row and document the proof's precise family and representation hypotheses.

**No automatic effect:** `HHO-NUM-WITT-PLANAR-SINGLE` includes **C3×F20** rows, which are *not* recalculated by SD-005; those have separate evidence in PR #88. This offer is not an independent certification of that entire register row by itself. `HHO-COR-WITT-GATE` stays [THM-cond], with `HHO-OPEN-WITT-SOURCE` and realization step `S-R1` open. No result on the period-map condition (D), P1, the cup form or the Hodge conjecture. The LIT offer remains `state: open`; receiver `disposition` needs a PI/receiving-owner decision and a distinct ordinary PR, not this review.

**Next review:** invite a separate HHO co-owner to check this receiving assessment, especially P3's 18 exceptional triangles, the precise algorithmic scope and the distinction between scientific acceptance and HHO register adoption. No additional heavy enumeration is requested.
