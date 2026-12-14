# HHO P1 — A branch witness on a normal-closure type

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14. LOG 00076–77, revision 2 under 00081. Base 9ac7a54. No register edit. The main new point is §1. The application treats movements through thirteen simultaneously. It does not assume the successive movement conclusions or the full low-dimensional censuses in #125–135.

## 1. Localizing the branch budget [ALG]

Let G be the faithful, absolutely irreducible K-primitive image of a reduced (H)-datum of degree r, K=ℚ(√−3). Here K-primitive means no proper direct-sum block system defined over K. The effective branch entries have total movement 2r+8, and there are at least 19 (HCG hcg-v0.6 §6.25, standing hypotheses). Take any normal subgroup N. Write

    V|N = ⊕ᵢ (Uᵢ ⊗ ℂᵉ),   dim Uᵢ=s,   t distinct types,   k=te,   r=ks.

Suppose B=floor((2r+8)/19)<s. Then **on every Uᵢ the projective action of its type stabilizer contains a nonidentity element with a lift moving at most floor(B/k) directions**. This does not require R1, a sixth root, or a classification theorem.

Proof. Choose a least-cost effective branch g of movement h≤B. It fixes each isotypic component setwise, since any permutation costs at least es. So does its entire normal closure M, since G permutes the components.

For any normal subgroup L, the distinct complex L-types on V are Galois transitive over K. Indeed a sum of the corresponding isotypic projectors over a Galois orbit is defined over K. The orbit sums are permuted by G and would otherwise give a proper K-block system. In particular every constituent for M has the same degree and the same fixed dimension for g, since averaging its character on ⟨g⟩ gives an integer. Consequently the movement on each M-invariant component of dimension es above equals h/t, even if its own projector is not defined over K.

On that component g acts as P⊗A by the intertwiner description, P acting on Uᵢ and A on the multiplicity space. Both may be chosen finite order after inverse scalar rescalings, since a common power of the tensor is identity. If A is nonscalar, each eigenvector of P costs at least one moving direction, contradicting h/t<s. Thus absorb the scalar in P. Its movement is h/(te)=h/k, positive and strictly less than s. In particular k divides h. This proves the assertion. Taking a power of prime order preserves the upper bound and the order survives projectivization because there are fixed vectors.

## 2. Simultaneous application [THM-cond]

**Claim.** Subject to the inputs below, an element carrying a primitive sixth root in a nonsplit (H)-candidate has movement ≥14.

Use HCG §§6.24(b), 6.25(c) and assume R1 on the reduced datum. A putative element moving ≤13 directions cannot permute minimal K-blocks of degree r≥53. Restrict to one retaining the specified root. Denote the restriction by y and its movement by m≤13. There is no assumption of equality before and after restriction.

For a complex block system of l blocks of size b≥6, y cannot permute blocks nontrivially. Here is the argument of #135 §1. If its permutation order equals its order, divisibility by six costs at least 3b by cycle deficit. Otherwise the power by the permutation order is nonidentity and preserves each block. Its normal closure does too. As in §1 this power moves something on every block. Thus each cycle of length j pays at least (j−1)b+1 by its nonidentity return. Total cost is ≥l+b−1≥ceil(2√r)−1≥14.

Take N the normal closure of y. As in §1 its summands all see the same movement a=m/k and the same multiplicity of the chosen K-rational primitive sixth root. The spectral connectedness input #122 implies some other moving order occurs, since 1 is present and order six is not a prime power. Each type therefore has both orders, by Galois transitivity. Thus a≥2 and k≤6. In particular at m=12 this treats k=1,2,3,4,6, and at m=13 only k=1 occurs.

On U=Uᵢ let H be the projective action of the type stabilizer. All G-conjugates of y are in N and have movement a on U, with the same two-order property. H is irreducible and primitive: a permuted decomposition propagates across multiplicity and translates to a G-block system, which N must fix blockwise, contradicting irreducibility on U.

**Tensor check.** For preserved factors p≤q, pq=s, p≥2, two nonscalar factors cost ≥p+q−2 by matching inverse eigenvalue multiplicities. Indeed the largest possible dot product of two nontrivial multiplicity lists is (p−1)(q−1)+1, by sorting and concentrating. The only possible boundaries are k=1 and (p,q)=(6,9),(7,8), both at equality with m=13. Equality requires the two concentrated lists with both eigenvalue pairs matched. The moving eigenvalues are then mutually inverse, of just one order, impossible. If one factor is scalar and k=1, conjugation preserves that position, contradicting irreducibility of N. For k>1 we have q≥a. A nonscalar first factor with scalar second costs at least q, and equality gives a single moving eigenvalue. Thus every conjugate has scalar first factor, again impossible. This excludes a preserved tensor product.

**Deleted case.** If the action is deleted permutation up to scalar, k=1 is excluded by #126 §1. For k>1 the large fixed dimension s−a>(s+1)/2 removes the scalar for all conjugates of y. A permutation carrying the root costs at least five, forcing k=2. Traces of all products in N on U are rational, so t=1 by Galois transitivity. The full representation is then an honest rank-two twist as in #132 §2, excluded by the rank ≤11 period lemma of #132 §1.

## 3. Two witnesses, with distinct roles

A power of y kills one moving order and retains another. Take a further prime-order power of movement ≤a−1≤12. For s≥576 apply GS Theorem 7.1 to the finite SL lift as in #133. Section 2 excludes the resulting deleted action. In what follows 9≤s≤575.

Use the almost-simple reduction of #127 §3. The preimage of a minimal projective normal subgroup acts irreducibly by primitivity and tensor indecomposability. For an elementary abelian minimal subgroup its lift basis on End(U) has s² entries. For the order-three power z of y on U, the real part of its trace is ≥s−3a/2>s/√3 since s/a=r/m≥53/13. A nontrivial conjugation action on the elementary abelian group fixes at most one third of it (in characteristic two a nontrivial order-three action has moving rank at least two). This contradicts the monomial conjugation trace |tr z|². Projective centralization implies actual commutation with the lifts by nonzero trace, also impossible. For multiple simple factors every conjugate of y on U has absolute trace ≥s−2a>s/2, ruling out tensor permutations. Grouping one factor against the rest now gives the tensor contradiction of §2 (for k=1 all conjugates fix the factors, with positions potentially permuted by G; the qualification below applies). A single simple socle S has trivial projective centralizer by perfection and Schur's lemma.

**Factor-position qualification.** For k=1 with factors permuted by G, transitivity on the simple factors of the minimal normal subgroup makes their representation dimensions equal, say u with j≥2 factors. A nonscalar factor costs at least u^(j−1), by the eigenvalue array. For j≥3 this exceeds 13 since s≥53. For j=2 the two-nonscalar case was excluded above. A single nonscalar position costs a multiple of u, and u≥8 forces just one moving order at cost ≤13. This covers permutation by elements outside N.

For any witness of movement c fixing a nonzero vector, the number α of inner conjugates required to generate a subgroup containing S satisfies s≤αc by intersection of fixed spaces. Orders are unchanged projectively. Use **the branch witness** of §1 here, since (2r+8)/19<s for k≤6. It gives

    d=floor((2ks+8)/(19k)),     α≥ceil(s/d)≥9.

The last inequality follows from r≥53. The threshold is ≥10 except for (k,s)=(1,53),(1,54),(1,63),(1,72),(2,27),(2,36),(3,18),(4,18),(6,9). Independently z requires α≥ceil(s/a), and the smaller power of y requires α≥ceil(s/12).

## 4. Explicit classification dependencies [OPEN — source audit]

The following bounds are conditional imports. They are isolated so the new budget lemma can be reviewed without them.

- **Nonalternating, s≤143.** Use GS §§3–5, Table 1 and Häsä as in #128 §4. Threshold nine excludes sporadics and the small exceptional types. Large E-type floors exceed 575 including the separate twisted E₆(2) estimate. Classical natural dimension is ≥9 except for even-field symplectic dimension eight at threshold exactly nine. For dimension ≥9 the floors exceed 143 except odd symplectic rank five with floor ≥121. There the involution power of y requires s≤8a≤104 by GS Theorem 4.3. For the dimension-eight exception only s in {9,18,27,36,53,54,63,72} needs checking. Häsä Table 5 excludes q≥4. For Sp₈(2) use §4a below. This removes the character-degree census from this argument.
- **144≤s≤575.** The smaller power of y forces α≥12 through 156 and ≥14 thereafter. Classical natural dimension is respectively ≥12 and ≥14 (the possible one-less symplectic exceptions would be odd dimensional). Häsä Tables 3–5 give degrees above 156 and 575 respectively. The same exceptional and sporadic checks apply.
- **Alternating.** GS Lemma 6.1 and the branch threshold exclude n≤8. For n≥9 use z to get s≤an/2. For spin modules the double-transposition argument of #126 §4 gives a lift up to scalar fixing ≥s−2a>s/2, impossible for its balanced spectrum. For ordinary nonstandard modules at n≥17 the two floors n(n−3)/2 and n(n−1)(n−5)/12 from GT §3 and the two-box calculation exceed 13n/2. At 9≤n≤16 the adjacent script checks hook degrees up to transpose with self-conjugate halving. Eleven rows remain before the trace test. For f=n−3j fixed letters use f(f−3)/2 on (n−2,2), and the coefficients of T² or T³ in (1+T)^(f−1)(1+T³)^j for exterior squares or cubes of the standard module. Every absolute trace is below s−2a even with a replaced by floor(13/k). The deleted case was treated in §2.

This proves the conditional claim. The t,e argument in §1 concerns the branch tuple of the reduced datum. It imposes no requirement that y itself be a branch entry.

## 4a. The binary symplectic exception without a degree table [ALG]

Suppose the prime-order branch witness acts as a transvection of S=Sp₈(2), the only dimension-eight binary symplectic exception requiring α≥9. Write c≤d for its movement on the complex type. The proof uses the projective action only. In particular no assertion on a Schur multiplier is needed.

On the binary eight-space take the alternating form pairing consecutive bits. Put Tᵥ(x)=x+B(x,v)v. The following nine nonzero vectors, in decimal with low bit first, give transvections generating S:

    1, 4, 16, 119, 95, 172, 179, 203, 25.

The first three commute pairwise. The adjacent script verifies the order on all 256 vectors, 2¹⁶ ∏ᵢ₌₁⁴(4ⁱ−1)=47377612800. All transvections are conjugate, and all ordered pairs of distinct commuting transvections are conjugate as pairs: their indices span totally isotropic planes and the pairs extend to symplectic bases.

Choose the lift of each transvection conjugate to the witness, with eigenvalue 1 of multiplicity s−c>s/2. Such normalization is unique, and the other eigenvalue is −1. Commuting projective transvections have commuting normalized lifts, since conjugation preserves the unique majority eigenvalue. Use a common invariant Hermitian metric, obtained by averaging over the finite central lift. Denote the negative eigenspaces by Eᵥ, all of dimension c. For the nine generators these spaces span the whole type: a nonzero vector in their common orthogonal complement would give a projectively invariant line.

If every pair of distinct commuting transvections has disjoint negative spaces, the 15 nonzero vectors of a totally isotropic four-space give 15 mutually orthogonal negative spaces by simultaneous diagonalization. Then s≥15c contradicts s≤9c. Hence by pair transitivity every such pair intersects in dimension at least one. Adding the first three spaces in order loses at least one dimension at each of the second and third additions. This gives

    s ≤ 9c−2 ≤ 9d−2.

But 19kd≤2ks+8 would imply k(d+4)≤8. For k≥2 this contradicts d≥1, and for k=1 it gives s≤34, below 53. In particular the loss of two, rather than one, handles (k,s,d)=(1,53,6).

## 5. Replay and status

Run `python3 -I evidence/hho/p1/branch_witness.py` (standard library) and `python3 -I evidence/hho/p1/sp8_transvections.py` (SymPy 1.14.0). The outputs check the arithmetic, boundary pairs, hook/trace tests and binary generation certificate.

Source status at revision 2: [LIT reply #137 at 4b5b14e](https://github.com/MustafaAksu/rtg-sat/pull/137) is a candidate statement check scoped to #124–129. Its GS dimension threshold ≥11 is used here only at s≥576 for Theorem 7.1. The order-four lift assertion refers to the proof of GS Lemma 7.2. The numerical floors for the higher ranges use #130 and the formulas in Häsä, including the separate twisted E₆(2) estimate. The reply does not certify this application, R1 or the full proof. The first review concerned revision 1. Independent review of §4a is requested.

Imports: [GS](https://doi.org/10.1016/S0021-8693(03)00182-0), [GT](https://ems.press/content/serial-article-files/31824), [Häsä](https://arxiv.org/abs/1112.3941). No adoption. No assertion at movement fourteen.
