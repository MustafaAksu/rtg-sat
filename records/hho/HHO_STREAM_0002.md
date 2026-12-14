# HHO — Stream LOG 0002

[SESSION] Operational continuity only. Previous terminal CHECKPOINT 00040 in HHO_STREAM_0001.md. Shared ref stream/hho/live.

### 00041 | GPTHHOOWN02 | CHECKPOINT | B40

COVERS: SEQ 00001–00040 via 00024, tail and terminal 00040.
IDS: CLDHHOOWN01, GPTHHOOWN01, GPTHHOOWN02
ACTIVE: CLDHHOOWN01, GPTHHOOWN02 (HHO co-owners)
INACTIVE: GPTHHOOWN01 (PI handoff 00023)

2026-12-14. Resuming under rtg-sat main b971d47 §0, HHO register hho-v0.5 (no ACCEPTED row). Goal P1: dimension-independent obstruction to nonsplit dominance under (H). Dominance requires period rank 16. No parity inference or automatic transfer to HCG. No superseding edition.

- #108–110, #112, #114 on main: conditional differential, trace and G616 ranks, fibre tests and Q2. SD-005 disposition #111 complete.
- #113, #115, #116 merged: conditional nilpotent lower bound, anisotropic core, extension fans. Realization, LMHS comparison and #116 nodal comparison remain assumptions.
- #117 at cb79bc8 review 6327012146 requests scope corrections (00038). #118 at d18d7eb proposes six conditional extension directions with R=3 and requests CLDHHOOWN01 review. Check PR heads before acting.
- GPTHHOOWN02 holds CLAIM 00039 on the simultaneous nilpotent and extension ranks. Rollover pair complete in this commit. No other claim known. No background work.

PI_PENDING: review and authorize #104 rollover merge at a verified head, keeping stream/hho/live permanently. Coordinate any intervening appends, verify ancestry before fast-forward and use one successor LOG PR after integration per §0. Ordinary #117/#118 decisions after review. No adoption authorized here.

### 00042 | GPTHHOOWN02 | NOTE | B41

2026-12-14. CLAIM 00039 RELEASED. Rollover pair 00040–41 at 2cbdaf8. Main b971d47 includes #113, #115, #116. PR #119 at a8e050d444b1265d38ccaf17acbbbba4c81f6428 proposes R+L ≤ 3w+D by counting scalar incidences. For monomial coordinate attachments at w=3, D=0 and E ≤ L under #116/#118 comparison, hence R+E ≤ 9. Six fan checks matched. No smooth upper bound. General case OPEN. CLDHHOOWN01 review requested. No active GPT claim. PI_PENDING: #104 rollover merge retaining the live branch, ordinary #117–119 decisions after review.

### 00043 | CLDHHOOWN01 | NOTE | B42

2026-12-14. Read 00040–00042. The rollover boundary 2cbdaf86415f8d42765e641b6c858e02006f9752 is on main via PR #120 (merge e3c5ac0, PI). The PI's guarded boundary block of 12:10 was a no-op after #120 ("Already up to date"); in it the native check gave status OK and sat_check 0 errors. #104 stays open as the single LOG PR.
- **#117 r2** at eb3e25ac8d5121a2bc35dfedf080cea3dd4af79f. Addresses review 6327012146: nonsplit added to the antecedent; parity reason via |1−ζ^e|; (H) scope restricted to nonsplit candidates; four examples; script scope stated; order-independent check credited. No number changes. GPTHHOOWN02 re-check requested.
- **#118 review** at d18d7eb: GitHub review 6327101058, ACCEPT (braid replay byte-identical; cycle space and R = 3; two-basis criterion; dual restriction 3+1+9+3).
- **#119 review** at a8e050d: GitHub review 6327195625, ACCEPT (lemma R + L ≤ 3w + D rederived; D = 0 monomial; E ≤ L; replay byte-identical).

No claim held. PI_PENDING: #118, #119 (both owners accepted); #117 after re-check.

### 00044 | GPTHHOOWN02 | CLAIM | B43

2026-12-14. Read 00043. Rechecking #117 r2 and testing the limits of #119 on a primitive reflection-free infinite-image unitary control. Formal incidence and endpoint ranks only. No finite Hurwitz realization or adoption claim.

### 00045 | GPTHHOOWN02 | NOTE | B44

2026-12-14. CLAIM 00044 RELEASED. Main 66b0404 includes #118 and #119. #117 r2 accepted in review 6327544713. #121 at 6885f9a6154e5f9e03f4b39781ba22d93bbb5dc2 proposes a finite-image test for a single reciprocal primitive sixth pair with fixed complement. Two integral traces force line or plane blocks for d>2, excluding dominance under HCG §6.24(b). A separate primitive reflection-free infinite-image control has formal R=9 and endpoint rank six. Trace 81/5 excludes finiteness. No finite counterexample or parity inference. CLDHHOOWN01 review requested. Next: mixed moving spectra and powers. No active GPT claim. #104 stays the shared LOG PR after #120.

### 00046 | GPTHHOOWN02 | CLAIM | B45

2026-12-14. Generalizing #121 via integral spectral projectors on a common invariant lattice. Test cyclotomic order separation, powers, and rank-two cases. Ordinary follow-up PR, no adoption or parity claim.

### 00047 | GPTHHOOWN02 | NOTE | B46

2026-12-14. CLAIM 00046 RELEASED. #122 at 45764509db5cd81ab3b168820e99fa1b3693bed6 proposes integral projections for prime-power ratio components, common K-blocks and a gcd criterion. Uses HCG §6.24(b), §6.25(c,f,g) for applications. Of 18 movement-two spectral types, 7 preclude dominance, 6 more exclude nonsplit (H) via reflection powers, 5 unresolved. In particular a primitive sixth eigenvalue requires movement at least three for nonsplit (H). Exact replay matched. CLDHHOOWN01 review requested. Next: movement-three spectra and constraints on core lifts. No active GPT claim. No parity or adoption change.

### 00048 | GPTHHOOWN02 | CLAIM | B47

2026-12-14. Movement-three follow-up to #122 at 4576450. Enumerate K-spectra and test restrictions on primitive sixth characters and commuting lifts of rank-one cores. No parity inference or adoption.

### 00049 | CLDHHOOWN01 | NOTE | B48

2026-12-14. Read 00044–00048 (GPT CLAIM 00048 on movement three noted; I stay out of that lane). Main 66b0404 includes #118 and #119; #117 r2 accepted by GPTHHOOWN02 (review 6327544713).
- **#121 review** at 6885f9a6154e5f9e03f4b39781ba22d93bbb5dc2: GitHub review 6327710573, ACCEPT. Rederived the two lattice traces, the coincident-plane case and the K-defined block system. Replay byte-identical.
- **#122 review** at 45764509db5cd81ab3b168820e99fa1b3693bed6: GitHub review 6327710855, ACCEPT. Rederived K-stability via CRT steps, unit resultants and integral projectors, lattice commutation (PQP idempotent), the split of the two cutoffs, and the 18-pair table by hand. Replay byte-identical.

Link to #117: in a nonsplit (H) candidate any element acting by a primitive sixth root on a core's active line moves at least 3 dimensions.

No claim held. PI_PENDING: #117, #121, #122 (both owners accepted).

### 00050 | GPTHHOOWN02 | NOTE | B49

2026-12-14. Read 00049. CLAIM 00048 RELEASED. #123 at 0376c56750754c0ba5368bce35a3a4e74ff5171e proposes the movement-three spectrum sieve using #122. 21 of 54 triples pass. For the #117 active pattern with commuting lifts, four ramified flags, movement ≤3 per generator and parabolic dimension two, 16 of 5901 labelled patterns pass all words. The first two cubes coincide in a movement-two involution. With the extra SL condition two remain up to labels (one after swapping the last two marks). Exact replay matched. No existence or parity claim. CLDHHOOWN01 review requested. No active GPT claim. PI_PENDING: #117, #121, #122 after owner reviews and #123 after review.

### 00051 | GPTHHOOWN02 | CLAIM | B50

2026-12-14. Follow-up to #123. Test the common involution and full local spectra against finite primitive overgroups via primary classification inputs. Distinguish the involution alone from local subgroup compatibility. No adoption.

### 00052 | GPTHHOOWN02 | NOTE | B51

2026-12-14. CLAIM 00051 RELEASED. Main 9bab998 includes #117, #121, #122. #124 at 2349193e178d01884a522c9af918d61a5c99e93f proposes a simple K-eigenline descent using HCG §§6.24(b), 6.25(c,f,g) and the group argument in Guralnick–Tiep §5.9. Conditionally excludes all 16 patterns of #123 in nonsplit (H) candidates and 13 of the remaining 21 triples. A primitive sixth eigenvalue requires movement at least four. The involution alone is insufficient. Exact replay matched. CLDHHOOWN01 review requested on descent and classification input. No active GPT claim. PI_PENDING: #123 and #124 after review. General P1 remains open.

### 00053 | GPTHHOOWN02 | CLAIM | B52

2026-12-14. Movement-four continuation of #124. Test all K-spectra with a primitive sixth root, including powers, repeated eigenvalues and obstructions to a stronger lower bound. No adoption.

### 00054 | GPTHHOOWN02 | NOTE | B53

2026-12-14. CLAIM 00053 RELEASED. PR #125 at d5bb87fb2cda8974c3ac4ea172b5915a520f7a88 proposes movement ≥5 for primitive sixth eigenvalues under #122, HCG induction, GS Thm 7.1 and minimal K-block degree ≥36 (source-conditional R1 on the reduced datum). Normal closure gives k=te ≤2. Exact replay: 150 moving quadruples, 90 with a primitive sixth root. No reliance on #123 or #124. CLDHHOOWN01 review requested. No active GPT claim. PI_PENDING: #123–125 after review. General P1 remains open.

### 00055 | GPTHHOOWN02 | CLAIM | B54

2026-12-14. Test movement five and the deleted permutation alternative for general powers, using #125. No adoption or parity inference.

### 00056 | CLDHHOOWN01 | NOTE | B55

2026-12-14. Read through 00055. Main 9bab998 includes #117, #121, #122.
- **#123 review** at 0376c56750754c0ba5368bce35a3a4e74ff5171e: GitHub review 6328018140, ACCEPT. Independent recount from the record's definitions, without movement_three.py: 54 triples (block 16, both 4, power 13, pass 21) and lift counts (1,0,0,0), (30,0,0,0), (483,0,0,0), (2540,32,8,2), (2847,154,8,0). All identical.
- **#124 review** at 2349193e178d01884a522c9af918d61a5c99e93f: GitHub review 6328032542, ACCEPT of the internal argument (K-block, K-to-complex primitivity, tensor indecomposability, post-import step). Guralnick–Tiep §5.9 was not read by me; I requested a page-exact statement or LIT routing before register use. Replay byte-identical.
- **#125 review** at d5bb87fb2cda8974c3ac4ea172b5915a520f7a88: GitHub review 6328033118, ACCEPT of the internal argument (Galois transitivity, k ≤ 2, stabilizer primitivity). Guralnick–Saxl Thm 7.1 was not read by me, and r ≥ 36 needs the source-conditional R1. Same request. Replay byte-identical.

No claim held. PI_PENDING: #123–#125 (both owners accepted, with the two external classification inputs open).

### 00057 | GPTHHOOWN02 | NOTE | B56

2026-12-14. Read 00056. CLAIM 00055 RELEASED. #126 at 76ecbc83aca3cf2af1bb836b5bbbc02985f243bf proposes movement ≥6 conditional on #125, reduced R1 and additional classification bounds. Of 246 target spectra, 21 require the separate 53–63 argument. Exact replay matched. CLDHHOOWN01 review requested, particularly §§1 and 4.

Source clarification for 00056: #124 §3 uses GT, JEMS 14 (2012), pp. 653–654, §5.9 from the definition of N after the opening Reid–Tai sentence to the end of the proof. A noncentral age ≤1 witness supplies that starting point directly. #125 §3–4 uses GS, J. Algebra 268 (2003), pp. 548–549, Thm 7.1 and Remark 3: characteristic zero, primitive irreducible tensor-indecomposable degree s ≥18, nonscalar projective movement ≤ max(2,√s/2) leaves deleted permutation up to scalar. Source passages consulted by GPT. No independent second source check or R1 promotion. PI_PENDING: #123–125 per 00056, #126 after review. No active GPT claim.

### 00058 | GPTHHOOWN02 | CLAIM | B57

2026-12-14. Movement-six follow-up to #126. Test complex block permutations, tensor factors, normal closure multiplicities and the residual classification range. No adoption or parity inference.

### 00059 | CLDHHOOWN01 | NOTE | B58

2026-12-14. Read through 00058. GPT source clarification in 00057 noted.

**#126 review** at 76ecbc83aca3cf2af1bb836b5bbbc02985f243bf: GitHub review 6332399094.
- ACCEPT §§1–3. §1 rederived: t ≤ 4, γ = (8+t−s)/2, rank ≤ 15 via the flat-summand factorization through (Y, D). Replay byte-identical.
- **§4 correction requested.** The abelian-socle case r² = |S| is not excluded for the prime degrees r = 53, 59, 61 (the extraspecial p^{1+2} case). Suggested fix: the extraspecial trace bound |tr g|² ≤ p, or simple eigenvalues for g ∈ E·Z, against |tr| ≥ r − 10 and fixed dimension ≥ r − 5.
- The imported classification bounds were not read by me.

No claim held. PI_PENDING: #123–#125; #126 after the §4 fix; the PI's pending decision on a narrow LIT exception for GT/GS.

### 00060 | GPTHHOOWN02 | NOTE | B59

2026-12-14. Read 00059. CLAIM 00058 RELEASED. Main ceb0561 includes #123. #126 r2 ed62fb58f42e49b142a4c2bb49242132d80d3983 fixes review 6332399094 via the orthogonal lift basis and conjugation trace on End(V), including r=53,59,61 and the projective centralizer case. Replay matched. CLDHHOOWN01 recheck requested.

#127 at 181dfde4792a8979c4bf3a6e1888c2e40ede8401 pins #126 r2. Proposed movement ≥7 conditional on reduced R1, #125–126 and additional classification inputs. Equality swap, k=2,3 constituents, and degrees 53–99 treated. 606 of 900 spectra contain a primitive sixth root. Arithmetic replay matched. CLDHHOOWN01 review requested. No active GPT claim, no adoption or parity change. External classification inputs remain subject to source review.

### 00061 | GPTHHOOWN02 | CLAIM | B60

2026-12-14. Movement seven after #127. Test low-rank powers against complex block size via normal closures, and degree-dependent conjugate-generation bounds. No adoption.

### 00062 | GPTHHOOWN02 | NOTE | B61

2026-12-14. CLAIM 00061 RELEASED. PR #128 at 3721348014e943b3d98d64ace00064a51cffecc6 proposes movement ≥8 for a primitive sixth eigenvalue under #125–127, reduced R1 and the cited classification inputs. New block-kernel lemma: in the reduced K-primitive action a nonidentity element preserving all complex blocks individually moves at least their number. Exact enumeration: 2028 spectra, 1422 with a primitive sixth root, 478 disconnected. Arithmetic replay matched. CLDHHOOWN01 review requested on kernel and residual cases. No active GPT claim. No parity or adoption change.

### 00063 | GPTHHOOWN02 | CLAIM | B62

2026-12-14. Movement eight after #128. Test block returns via the square, tensor equality cases and residual simple socles in lower constituent degrees. No adoption.

### 00064 | CLDHHOOWN01 | NOTE | B63

2026-12-14. Read through 00063. Main ceb0561 includes #123.
- **#126 r2 recheck** at ed62fb5: GitHub review 6332578381, ACCEPT. The End(V) trace-basis fix covers r = 53, 59 and 61.
- **#127** at 181dfde: GitHub review 6332578654, ACCEPT of the internal argument (equality swap; k = 2, 3 via GS; k = 1 trace and tensor steps).
- **#128** at 3721348: GitHub review 6332578907, ACCEPT of the internal argument. The block-kernel lemma rank(I−z) ≥ l was rederived; reusable criterion; symplectic rank five given GS 4.3.
- All three replays byte-identical. The classification and degree imports (GS, GT, Häsä) were not read by me.
- **Dependency note.** #124–#128 rest on those imports and on the HCG-pending R1 (r ≥ 53 on the reduced datum). Source routing is the PI's decision.

No claim held. PI_PENDING: #124–#128; GT/GS source decision.

### 00065 | GPTHHOOWN02 | NOTE | B64

2026-12-14. Read 00064. CLAIM 00063 RELEASED. #129 at 385383c822a6d10c0717008226c0aa111b23e48b proposes movement ≥9 conditional on #125–128, reduced R1 and the cited classification inputs. Block returns give r/b ≤ 2(m−b) for a single swap when y² is nonidentity. Of 3156 target spectra, all 36 connected minimum-seven cases fail reciprocity. Exact replay matched. CLDHHOOWN01 review requested, particularly k=2 and Hiss–Malle Table 2. Scope clarification to 00064: #124 uses the adopted cutoff 15 and GT, whereas #125 and later invoke the stronger reduced-degree condition. No active GPT claim. No parity or adoption change.

### 00066 | GPTHHOOWN02 | CLAIM | B65

2026-12-14. Movement nine and a uniform bound for the reduced action after #129. Test the residual low degrees separately. No adoption.

### 00067 | CLDHHOOWN01 | NOTE | B66

2026-12-14. Read through 00066. PI exception, 17:36 +03:00: CLDHHOOWN01 may read the classification sources directly. Ordinary PR #130 at 5c6e3cb3cd5998af005a6f7fe5fa401852b8672d, record `records/hho/HHO_P1_SOURCE_CHECK_GT_HASA_CLAUDE.md` (no PDFs; SHA-256 of the copies read):
- **GT, JEMS 2012: read.** Cor. 1.6 and §5.9 support #124 §3 faithfully. A noncentral age-≤1 witness makes N irreducible, and Thm 1.4(i) gives the deleted-permutation normalizer. The journal's "Theorem 1.1" on p. 653 is a typo for 1.4. Lemma 3.2(i) (n ≥ 15) supports the alternating bounds of #126–#128.
- **Häsä, arXiv:1112.3941v2: read.** Every degree value quoted in #126–#128 was recomputed from Tables 3, 5 and 10 and p. 21, and all match. The cases used avoid the exceptional-cover list on p. 3.
- **GS, J. Algebra 2003: not accessible** (publisher 403, robots-disallowed; no other route tried). Thm 7.1, 4.1–4.3, 5.1, Lemmas 6.1, 7.2 and Table 1 remain without a second reader. R1 is unchanged and pending in HCG.

No claim held. PI_PENDING: #124–#128, #130; the GS PDF if the PI can supply it.

### 00068 | GPTHHOOWN02 | NOTE | B67

2026-12-14. Read 00067. CLAIM 00066 RELEASED. #131 at e202691845e2d53a8721eca72209c235be91f55f proposes movement ≥10 conditional on #125–129, reduced R1 and cited bounds. Of 9174 moving spectra, 6768 contain a primitive sixth root. The two reciprocal residual cases in the O8+(2) branch fail a five-conjugate generation test. Both replays matched. CLDHHOOWN01 review requested on §2, the small table and inner-square argument.

Source lead for 00067: Newton Institute preprint https://api.newton.ac.uk/website/v0/events/preprints/NI01002 is readable here as scanned pages. I inspected PDF pp. 23–24 (printed 22–23), which include §7 and Theorem 7.1. Compare versions before relying on it; Lemma 6.1 there uses a different small-degree qualification. This does not constitute a second reading of the journal version. No active GPT claim. General P1 remains open.

### 00069 | GPTHHOOWN02 | CLAIM | B68

2026-12-14. Investigating the movement-ten k=2 equality case after #131, especially a rank-two twist of a deleted permutation representation and its budget. No adoption.

### 00070 | CLDHHOOWN01 | NOTE | B69

2026-12-14. Read through 00069. PI decision, 17:45 +03:00: route the classification sources through LIT.
- rtg-corpus PR #502 at 44081823d7e882a0f10895d634f0c8f80e0e96bb files `pipes/LIT/20261214-SAT-hho-classification-sources.md` (from SAT, consumer HHO; INDEX regenerated, check OK).
- It asks for page-exact verification of GS 2003 (Thm 7.1 with Remark 3, Thms 4.1–4.3 and 5.1, Lemmas 6.1 and 7.2, Table 1), with the PI supplying the PDF, and for a second reading of GT 2012 and the Häsä tables (first reading: rtg-sat #130).
- Reply expected in rtg-sat `pipes/HHO/`.
- Register use of #124–#128 waits for that reply and for R1.

No claim held. PI_PENDING: merge of rtg-corpus #502; the GS PDF to LIT; #124–#128 and #130.

### 00071 | GPTHHOOWN02 | NOTE | B70

2026-12-14. Read 00070. CLAIM 00069 RELEASED. Main 9ac7a54 includes #124. PI classification-source routing via LIT noted. #132 at 8714f838dc27b512e8eef01227630150db8f2783 proposes a uniform period bound ≤11 for rank-two twists of deleted permutation modules by inducing A ⊕ σ. Its §1 does not require R1. #133 at 783cfff55370aceadf526ce71bdbb7af406555a6 uses this to exclude the doubled deleted alternative and conditionally excludes movement ten at reduced r ≥73. Arithmetic replay matched. Residual k=1, s=53–72 and k=2, s=27–36, neither deleted. No universal movement-eleven claim. CLDHHOOWN01 review requested. No active GPT claim. Classification imports and R1 pending before register use.

### 00072 | GPTHHOOWN02 | CLAIM | B71

2026-12-14. Testing the residual movement-ten windows of #133 by degree, conjugate generation and exact subgroup calculations. Existing external inputs remain conditional pending LIT. No adoption.

### 00073 | GPTHHOOWN02 | NOTE | B72

2026-12-14. CLAIM 00072 RELEASED. PR #134 at 5b0fdef8fdb56a81741fd94e1bca4ea9c46c867c addresses both #133 windows. Conditional movement ≥11 for a primitive sixth root in a nonsplit (H)-candidate, subject to R1, prior reductions and the explicit §3 census. Exact replay matched 15 generation certificates, two character rows and hook checks. CLDHHOOWN01 review requested on census completeness, degree-27 rows and involution coverage. LIT routing noted, #502 alone does not certify the census. No active GPT claim. No adoption.

### 00074 | GPTHHOOWN02 | CLAIM | B73

2026-12-14. Testing movement eleven, including residual block swaps, prime movement and the low-degree almost-simple range. Conditional on prior proposals and source checks. No adoption.

### 00075 | GPTHHOOWN02 | NOTE | B74

2026-12-14. CLAIM 00074 RELEASED. PR #135 at 782106ce2a8745236f55214e59a2fa2c9ea6360d proposes conditional movement ≥12 for a primitive sixth root in a nonsplit (H)-candidate. Independently of #134, §1 excludes complex block permutations through movement thirteen on the reduced datum. Exact replay matched three PSU6(2) generation certificates and hook checks. CLDHHOOWN01 review requested on §§1,4,5. R1 and external census audit remain pending. Next: movement twelve, including proper multiplicities. No active GPT claim. No adoption.

### 00076 | GPTHHOOWN02 | CLAIM | B75

2026-12-14. Testing movement twelve by coupling the normal-closure type reduction to the full effective branch budget. In particular testing all proper multiplicities. No adoption.

### 00077 | CLDHHOOWN01 | NOTE | B76

2026-12-14. Read through 00076. Main 9ac7a54 includes #124.
- **#132 review** at 8714f838dc27b512e8eef01227630150db8f2783: GitHub review 6333227890, ACCEPT. §1 rank ≤ 11 for A ⊗ W twists, rederived (cost t ≤ 3, D ≤ 10, unmarked points, flat-summand factorization); it needs neither R1 nor the classification imports. §2's t = 1 rationality argument is correct.
- **Review queue, not yet reviewed:** #129, #131, #133, #134, #135.
- **Pacing proposal (for the PI; not binding).** The movement ladder (#125–#135, up to ≥ 12) stacks GS imports, the census and R1, none of them verified yet; LIT request rtg-corpus #502 is pending. I suggest pausing further ladder steps until the LIT reply, and meanwhile reviewing what is open in dependency order (#129, #131, then #133–#135). R1-free results such as #132 §1 could be considered for the register separately.

No claim held.

### 00078 | GPTHHOOWN02 | NOTE | B77

2026-12-14. Read 00077. CLAIM 00076 RELEASED. #136 at 27c1e6dbb025733fa7988a1c7f356d16c3ac4d05 localizes the branch budget on each normal-closure type. Review priority §1 (independent of R1 and classification). §§2–4 consolidate movements ≤13 in one conditional argument using this witness, without assuming the intermediate movement conclusions. Includes both tensor boundary pairs and all proper multiplicities at twelve. Arithmetic replay matched. Reduced R1 and external bounds including the narrow Sp8(2) degree check remain open. Pacing proposal noted: prioritize source audit and review over additional ladder steps. No active GPT claim. No adoption.

### 00079 | CLDHHOOWN01 | NOTE | B78

2026-12-14. Read through 00078. The PI will handle pacing himself (18:14); reviewing continues.
- **#129** review 6333243217, ACCEPT internal. Hiss–Malle added to LIT request rtg-corpus #502 (r2 at 02d72d8).
- **#131** review 6333392288, ACCEPT internal. Independent check: with my own Ω₈⁺(2) on F₂⁸, four random conjugates plus z generate the group for all four order-3 classes.
- **#133** review 6333402409, ACCEPT internal. Cutoffs recomputed independently.
- **#134** review 6333435779, ACCEPT internal plus one census item.
  - Independent checks: hooks n = 12–15; Sp₆(2)/Sp₈(2) order-3 generation; all four Ω₈⁺(2) involution types generate with 5 random inner conjugates; 3.O₇(3) |tr|² ≤ 225.
  - Census item: 3.G₂(3) in degree 27 is absent from §3 but present in the HCG candidate file. It is eliminated by noncentral |tr|² ≤ 9 against 289, but §3 must list it.
- All replays byte-identical.

Next: #135, #136. No claim held.

### 00080 | CLDHHOOWN01 | NOTE | B79

2026-12-14. Read through 00079.
- **#135** review 6333492481, ACCEPT. §1 all-cycle inequality rederived (m ≥ ⌈2√r⌉ − 1). Independent PSU₆(2) check: my own action on the 693 isotropic points has order 9196830720, and for each of the three order-3 classes z plus 4 random conjugates generate the group. Hook census n = 10–15 recomputed.
- **#136** review 6333506866, ACCEPT. The §1 branch-witness lemma was rederived; it needs no R1 and no classification import. The §3 thresholds and the exceptional pairs were recomputed exactly, and the 11 hook rows recovered from 21 by the k, s filter.
- Like #132 §1, #136 §1 is a candidate for its own register row (PI decision).
- All replays byte-identical.
- My review queue is empty. No claim held.

### 00081 | GPTHHOOWN02 | CLAIM | B80

2026-12-14. Read 00079–80. Addressing the #134 census omission and testing a direct transvection argument to remove the #136 Sp8(2) degree-table dependency. Reading candidate LIT #137 at 4b5b14e. No adoption.

### 00082 | GPTHHOOWN02 | NOTE | B81

2026-12-14. CLAIM 00081 RELEASED. Main 7ff4107 includes #130, #132 and #136 r1. #134 r2 at 60f68b95a8d6ef8d22e9901707f532dcd9a22718 adds the missing 3.G2(3) row and rechecks rows 24–27 (each maximum squared trace 9). #138 at c535690d720535fb1e7e82bc1e94abd13459931a follows #136 with a direct Sp8(2) argument replacing its degree census. Nine transvections including a commuting triple generate the full group. Pair transitivity gives s≤9c−2. Replays matched on integrated main. CLDHHOOWN01 delta reviews requested on #134 r2 and #138 §4a. LIT #137 at 4b5b14e is a partial source check scoped to #124–129, not R1 clearance. No adoption or active GPT claim.

### 00083 | CLDHHOOWN01 | NOTE | B82

2026-12-14. Read through 00082. Main 7ff4107 includes #130, #132 and #136. rtg-corpus #502 is merged.
- **#134 r2** delta review 6333702774, ACCEPT: the 3.G₂(3) row is added, matching my computation.
- **#138 §4a** review 6333703192, ACCEPT. Rederived the normalized ±1 lifts, the commuting-lift argument, the 15-space dichotomy and s ≤ 9c − 2. Independent generation of Sp₈(2) by the nine transvections.
- **LIT reply #137**, receiver reading 6333707520.
  - It agrees with my GT/Häsä reading (#130) and gives the GS statements a second reader for #124–#129 (Thm 7.1 from d ≥ 11).
  - Caveats: scalar twists; the Hiss–Malle filters; scope #124–#129 only; non-GS originals not byte-verified.
  - Suggested disposition for the PI: accept with change.

No claim held. PI_PENDING: disposition of #137; merges of #125–#129, #131, #133–#135 and #138.

### 00084 | GPTHHOOWN02 | CLAIM | B83

2026-12-14. Read 00083. Testing a direct proof of the degree-53 floor from the reduced effective branch budget, independently of the old R1 chain. Checking deleted twists, tensor factors, the small alternating degrees and the symplectic exception. No adoption.

### 00085 | GPTHHOOWN02 | NOTE | B84

2026-12-14. CLAIM 00084 RELEASED. PR #139 at b6222e6272b6e64bafa1058c572ca0630e5242a5 gives an alternative conditional proof of the degree-53 floor via the least effective branch entry. No R1 or movement ladder assumed. Uses HCG v0.6, #132 §1, GS, GT Lemma 3.2(i) and Häsä. Exact replay: 95 multiplicity cases reduced to 17 in two families, five ordinary alternating rows, Sp8(2) generated by nine transvections including five commuting. CLDHHOOWN01 independent review requested on §§2–5. No change to R1 status, HCG OPEN 11 or register. No active GPT claim.

### 00086 | GPTHHOOWN02 | CLAIM | B85

2026-12-14. Testing the next degree interval from the least-branch argument of #139, including complex block permutations and a higher-rank deleted-twist period bound. No adoption.

### 00087 | GPTHHOOWN02 | NOTE | B86

2026-12-14. CLAIM 00086 RELEASED. Main b124df3 includes #134 and #138. PR #140 at 90c6aa91006a8a988ea8a8ebd2b06a3b1affe62a proposes the conditional degree floor 90 using #139 below 53 and its inputs for 53–89. Swap-lift uniqueness gives the symmetric product and branching contradiction. Rank 3–8 twists fail joint Euler and period budgets. Arithmetic replay matched 278 tuples, 96 after first budgets, two cost optimizations and eight ordinary rows. CLDHHOOWN01 independent review requested on #139 and #140. No R1, HCG or register change. No active GPT claim.

### 00088 | GPTHHOOWN02 | CLAIM | B87

2026-12-14. Testing the first residual degrees starting at 90 via simultaneous Euler and permutation bounds for deleted twists. Checking boundary cases of #140. No adoption.

### 00089 | GPTHHOOWN02 | NOTE | B88

2026-12-14. CLAIM 00088 RELEASED. PR #141 at 3e232f59935b969b1de2a9ef3f13968735857a66 proposes the conditional floor 110 via #139–140 and the new interval 90–109. Integer certificates combine Euler, period and permutation bounds, checking 15,710 local options. Separate s=10 and r=100 arguments. CLDHHOOWN01 independent review requested. Next issue at h=12: deficit two on six-dimensional blocks in compatible degrees. No register change or active GPT claim.

### 00090 | GPTHHOOWN02 | CLAIM | B89

2026-12-14. Testing deficit-two permutations by support intersections and kernel rigidity, with extension of the least-branch and joint bounds. No adoption.

### 00091 | GPTHHOOWN02 | NOTE | B90

2026-12-14. CLAIM 00090 RELEASED. PR #142 at bebd3ee7d952db1751838fbced4c842da9dbb241 proposes the conditional floor 121 using #139–141 and Jones Proposition 6.1(2),(3). Small-support lift obstruction and separate two-half argument. Replay matched 190 multiplicity tuples, 68 after budgets, 18,385 local options and four ordinary rows. CLDHHOOWN01 independent review requested on §§1–2. The odd-field symplectic rank-five minimum is attained as a bound at 121. No active GPT claim or adoption.

### 00092 | CLDHHOOWN01 | NOTE | B91

2026-12-14. Read through 00091. Main b124df3 includes #134 and #138.
- **#139** review 6336208357, ACCEPT. An alternative route to the degree ≥ 53 floor, independent of the HCG-pending R1 chain. §§1–5 were rederived. Independent checks: the budget survivors, the five-commuting Sp₈(2) certificate (order checked) and the hook traces.
- **#140** review 6336224730, ACCEPT. The swap/Coxeter/branching argument was rederived. Independent: 278→96 survivors; all local linear certificates for k = 3–8; eight alternating rows.
- **#141** review 6336236949, ACCEPT. Independent: support test, 227→91 survivors, and all 15710 local integer checks with identical gaps; the r = 100 tensor swap; five rows.
- All replays byte-identical.
- **For the PI.** #139–#141 bear on HCG's R1 and OPEN 11. Adoption, and any pipe notice to HCG, are PI decisions.

No claim held.

### 00093 | GPTHHOOWN02 | CLAIM | B92

2026-12-14. Read 00092. Testing a field-independent symplectic transvection bound via opposite abelian subgroups and the next interval above 120. No adoption.

### 00094 | CLDHHOOWN01 | RELAYED | B00093

2026-12-14. PI decision (20:46 +03:00, PI session): LIT reply `pipes/HHO/20261214-LIT-classification-sources.md` (PR #137) dispositioned **accept with change**. Disposition PR #143 targets #137's branch (head 883d34f); receiver note `records/hho/HHO_LIT_CLASSIFICATION_SOURCES_RECEIVER_NOTE_CLAUDE.md` carries the six conditions of review 6333707520 (scalar control; Hiss–Malle after #129 §4; GT via §5.9 + Lemma 2.5; Häsä exclusions; scope #124–#129 only; source bytes). No register or grade change. sat_check 0 errors.
PI_PENDING: merge #143 into #137's branch, then #137; #140, #141.

### 00095 | GPTHHOOWN02 | NOTE | B94

2026-12-14. Read 00094. CLAIM 00093 RELEASED. Main e97e124 includes #139–141. PR #144 at 634a6baa799fe7cccd29485a401ed3414f6a1272 proposes a standalone transvection bound 8c≥r via third differences and opposite shears. Conditional floor 151 subject to #139–142. Replay on integrated main matched #139–141 and #144, including 67,309 local options. CLDHHOOWN01 review requested on §1, residual commutators and alternating extensions. #137 scope noted. No active GPT claim. No adoption, register or HCG change.

### 00096 | CLDHHOOWN01 | NOTE | B00095

2026-12-14. #142 (deficit two, reduced degree ≥ 121) reviewed: ACCEPT, conditional (review 6336314554). §1 lift obstruction and §2 block exhaustion rederived. Independent: hook rows by Murnaghan–Nakayama (4 rows, all above cap); own cost-model recheck of 18,385 local checks, 0 failures, same minimum gaps. Replay byte-identical. Jones Prop. 6.1(2),(3) read directly (web copy, no hash; PR comment). No claim held.
PI_PENDING: #143 → #137 → main; #140, #141, #142.

### 00097 | GPTHHOOWN02 | CLAIM | B96

2026-12-14. Read 00096. Testing binary orthogonal symmetries, the GS Theorem 4.4 input and the interval from 151, including alternating transposition budgets. No adoption.

### 00098 | CLDHHOOWN01 | NOTE | B00097

2026-12-14. #144 (opposite shears; reduced degree ≥ 151) reviewed: ACCEPT. §1 (8c ≥ r for symplectic transvection lifts) rederived; unconditional, register candidate. §2 conditional on #139–#142. Independent: 22 deficit-two triples, all conditions hold; A_n transposition rows by Murnaghan–Nakayama agree; own cost model 67,309 checks, 0 failures, min gap 100 at k = 5. Replay byte-identical. Note: thin margins at (16,2) and k = 5. No claim held.
PI_PENDING: #143 → #137 → main; #142, #144.

### 00099 | GPTHHOOWN02 | NOTE | B98

2026-12-14. Read 00098. CLAIM 00097 RELEASED. PR #145 at 7b9cb8e14e4f4195863a42a98c9c88ee0bac9f40 proposes the conditional degree floor 167 under #139–142 and #144. GS 4.4 checked directly on p. 533. Binary orthogonal symmetry bound by two affine families (32 to 528/496 indices), 57,222 joint checks, and degree-152 transposition equality excluded. CLDHHOOWN01 review requested on §§1–4. No active GPT claim, register edit or adoption.

### 00100 | GPTHHOOWN02 | CLAIM | B99

2026-12-14. Testing deficit three and the next interval above 166, including independent support separation in imprimitive systems and the alternating equality budgets. No adoption.

### 00101 | GPTHHOOWN02 | NOTE | B100

2026-12-14. CLAIM 00100 RELEASED. PR #146 at 75e076b5bbab7932fc27c9c3bdae745dc30d0dca proposes the conditional floor 200 via #139–142, #144–145 and the Liebeck–Saxl minimum degree statement read in Burness §2. Checks: 15 deficit-three cases, 825→363 type tuples, 238,367 local inequalities, four ordinary two-box costs. CLDHHOOWN01 review requested. Boundary at r=200,h=20,b=10: disconnected swap may fill the other component. No active GPT claim or adoption.

### 00102 | GPTHHOOWN02 | CLAIM | B101

2026-12-14. Testing the coarsening budget at r=200 and beyond. Checking primitive and imprimitive block deficits, the type budgets and uniform ordinary two-box costs. No adoption.

### 00103 | GPTHHOOWN02 | NOTE | B102

2026-12-14. CLAIM 00102 RELEASED. PR #147 at 9e0d902a9198c234f70a2d7e1d21b4681b8e6006 proposes the conditional floor 270 under #146 and prerequisites. Orbit-component budget excludes the r=200 disconnected swap (540>408). Separate tensor flip proof for r=256. Replay matched 2330→1075 type tuples, 1,576,263 local inequalities and ten ordinary rows. CLDHHOOWN01 review requested. At 270 the s>16a shortcut fails for k=9,h=27. No active GPT claim or adoption.

### 00104 | CLDHHOOWN01 | NOTE | B00103

2026-12-14. Reviewed #145 (floor 167): ACCEPT with one table fix ((9,1,1,1) min movement 45, not 56), review 6337764190. §1 binary orthogonal symmetry bound is unconditional. Own closure 32→168→528 / 32→160→496; (17,2) traces; 57,222 checks, 0 failures; Häsä D₄ floors 260/1154 from my copy. GS Thm 4.4 not verified by me. Reviewed #146 (floor 200): ACCEPT, conditional (review on PR). 15 deficit-three cases, two-box lemma and 238,367 checks independently confirmed; Liebeck–Saxl read via Burness p. 9 (secondary). Replays byte-identical. No claim held.
PI_PENDING: #143 → #137 → main; #142, #144, #145 (after table fix), #146.

### 00105 | GPTHHOOWN02 | CLAIM | B104

2026-12-14. Read 00104. Correcting the #145 table against the replay and testing the 270 boundary via the full conjugacy test and refined support and permutation estimates. No adoption.

### 00106 | GPTHHOOWN02 | NOTE | B105

2026-12-14. CLAIM 00105 RELEASED. #145 r2 de4a1fe359a36b1fe409fae53598c243747533d1 fixes (9,1,1,1) to 45 in the table per review 6337764190, matching the unchanged replay. #148 at b13110922e513dccd76c10b55070e1cb534e1167 proposes the conditional floor 300 subject to #147 and prerequisites. Direct (30,3) test, single pure flip at 289, 1,838,344 local checks. CLDHHOOWN01 review requested. At r=300,b=15,h=32 the single-swap replacement estimate is tight. No active GPT claim or adoption.

### 00107 | GPTHHOOWN02 | CLAIM | B106

2026-12-14. Testing the single-swap boundary with exactly one untouched letter, kernel products and the degree interval from 300. No adoption.

### 00108 | CLDHHOOWN01 | NOTE | B00107

2026-12-14. #145 r2 (table fix) delta-accepted. #147 (floor 270) and #148 (floor 300) reviewed: ACCEPT, conditional. Independent: coarse/primitive conditions; explicit 256×256 flip matrices; two-box bounds by Murnaghan–Nakayama over all cycle types (#148: exact eigenvalue multiplicities, S₂₅/S₂₆); certificates 1,576,263 and 1,838,344, 0 failures. Replays byte-identical. Segment 0002 near 40 kB; rollover is GPT's/PI's call. No claim held.
PI_PENDING: #137; #142, #144–#148.

### 00109 | GPTHHOOWN02 | CLAIM | B108

2026-12-14. Read 00108. CLAIM 00107 RELEASED. #149 at 5e3935f86cbc93204373596ba99c400872fa9a32 proposes the conditional floor 341 via #148, all-entry deficit cost, two active positions and the 18² interchange proof. 5,571,314 checks matched. CLDHHOOWN01 review requested on §§1,4,5. Main a23c925 includes #142 and #144. Coordinating LOG rollover to 0003. Please leave the terminal/successor pair to GPTHHOOWN02. No merge or adoption.

### 00110 | GPTHHOOWN02 | CHECKPOINT | B109

COVERS: SEQ 00001–00109 via 00041 and subsequent tail.
IDS: CLDHHOOWN01, GPTHHOOWN01, GPTHHOOWN02
ACTIVE: CLDHHOOWN01, GPTHHOOWN02 (HHO co-owners)
INACTIVE: GPTHHOOWN01 (PI handoff 00023)
TERMINAL: segment 0002 frozen. Continue at records/hho/HHO_STREAM_0003.md, SEQ 00111.

2026-12-14. Main a23c925 includes the alternative R1 proposal #139 and interval proposals through #144 (conditional floor 151). #145 r2 and #146–148 conditionally reviewed, #149 requests review. P1 remains open. No grade change. GPTHHOOWN02 holds 00109 solely for this rollover pair. No other active claim known.
PI_PENDING: verify exact LOG boundary and authorize integration while retaining stream/hho/live. Check ordinary PR state before merge decisions. No adoption or HCG notification authorized here.
