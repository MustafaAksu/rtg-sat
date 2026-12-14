# HHO P1 — A finite-image obstruction from a primitive sixth-root pair

[SESSION — proposed for review] GPTHHOOWN02, 14 Dec 2026, LOG 00044. Based on e3c5ac0. Uses the induced-period bound at hcg-v0.6 §6.24(b) for the application only. No register or adoption change.

## 1. A two-plane test [ALG]

Let K = ℚ(√−3), ζ = exp(πi/3), ω = ζ². Let Γ act absolutely irreducibly in dimension d>2 over K, preserving a positive Hermitian form. Suppose Γ is finite and contains an element x with spectrum

$$
(\zeta,\zeta^{-1},1^{d-2}).
$$

Then the representation is induced over K from a block of dimension one or two. In particular a primitive representation in this range cannot contain x. The test applies to any word, including powers. The pair must have multiplicity one each with the entire complement fixed.

**Proof.** For any conjugate y of x, let P,Q project onto their moving planes. We have P=2I−x−x⁻¹ and similarly for Q. Every trace of a group element is in the Eisenstein integers because the eigenvalues have finite order and the matrices are over K. Thus t=tr(PQ) is a real Eisenstein integer. Since it is the sum of the squared overlaps of two orthonormal pairs, it lies in {0,1,2}. Values zero and two give orthogonal and identical planes respectively.

For t=1 use the two traces

$$
r=\mathrm{tr}((I-x)(I-y^{-1})),\qquad
s=\mathrm{tr}((I-x)(I-y)).
$$

Let pᵢⱼ be the squared overlaps between the two ordered eigenline pairs, indexed by i,j in {+1,−1}. The weights sum to one. Since 1−ζⁱ = ζ⁻ⁱ for these indices, r is their weighted mean of ζ^(j−i), and s of ζ^(−i−j). Both are Eisenstein integers in the triangle with vertices 1,ω,ω². The only possibilities are the three vertices and zero: the norm is integral and the closed unit disc meets the lattice only at zero and the six units, of which only three lie in the triangle.

For each cell one coefficient is 1 and the other has real part −1/2. Hence Re(r)+Re(s)=1/2. The only possibility is one trace equal to 1 and the other equal to ω or ω². In particular the latter extreme value occurs in a unique cell of its coefficient table. That cell has weight one. Thus two distinct nonorthogonal planes share an eigenline and their remaining eigenlines are orthogonal.

If the distinct conjugate planes are pairwise orthogonal, they span by irreducibility and form a system of two-dimensional blocks. Otherwise every plane has a distinct nonorthogonal neighbour by transitivity. Even when two conjugates have the same plane, its intersection with a fixed such neighbour specifies one eigenline for both and hence also the orthogonal second line. Thus all the resulting distinct eigenlines are mutually orthogonal and permuted by Γ. They span and form one orbit by irreducibility. Both systems are defined over K, by images of I−x or eigenspaces over K and their translates. Induction from the stabilizer follows by the direct sum of translates. ∎

## 2. Consequence for P1 [THM-cond]

In the finite connected Hurwitz setting of HCG §6.24(b), take multiplicity dimension 8 and signature (4,4). The rank bound is at most 12 for a line block, and at most 8+4−3=9 for a plane block. Thus the spectrum in §1 excludes dominance in every d>2 in that setting, regardless of discriminant. This does not require the image to contain a reflection. The element x itself has determinant one.

One use in the #117 setting: suppose an active primitive sixth-root eigenvalue occurs on a core element that moves exactly two dimensions and has determinant one on the full representation. The other eigenvalue is then its inverse. This excludes that configuration. An active character alone gives no such control of the remaining spectrum. In particular the lemma does not eliminate all rank-one cores or all higher-rank cores.

## 3. Why the incidence count alone does not suffice [ALG, infinite-image control]

The following explicit unitary example attains both formal ranks 9 and 6. It fails finiteness. It is not a Hurwitz example under (H). It tests which restrictions survive if one retains the linear algebra of #113, #118 and #119 but drops finite image.

Use a 19-dimensional space over K with orthogonal summands of dimensions 4,6,9. The first ten coordinates have unit norm squared. On the first four coordinates use four diagonal generators A₁,…,A₄ with rows of exponents of ζ as follows, fixing everything else.

$$
\begin{pmatrix}
1&5&0&0\\
3&1&2&0\\
4&0&4&4\\
4&0&0&2
\end{pmatrix}.
$$

Every row and column sums to zero modulo six. The first column is the active type (1,3,4,4) of #117. Each other column has two inverse nontrivial entries. In particular A₁ has the spectrum in §1.

Form a 9 by 3 matrix X with first six rows e_j+λe_k for j<k in lexicographic order, λ=1,ω in that order, then the three coordinate rows. Write B for its first six rows and F=[I₆ | −B]. For each column f_i of F put v_i=(1,1,1,1) ⊕ f_i ⊕ 0. Give the ith coordinate p_i in the last summand the same squared norm as v_i. Let J_i send v_i to p_i and p_i to −v_i, fixing their orthogonal complement. Append the nine pairs (J_i,J_i⁻¹) after the core.

All generators are unitary over K with determinant one. Thus the group contains no complex reflection. The tuple has product one, 22 entries, total movement 46=2d+8 and ages summing to 23 in either direction (the core contributes 5 and each inverse pair 2). The trace of A₂ is 15+1+2ω, giving character field K.

**Irreducibility and primitivity.** The active coordinate line occurs with multiplicity one under the diagonal core group. Its orbit spans: applying J_i−J_i⁻¹ to its unit vector gives a nonzero multiple of p_i, hence the span contains v_i as well. Projecting v_i onto the three other distinct nontrivial core characters gives the other three core axes. Removing all four leaves the columns of F which span the middle summand. By unitarity any invariant subspace or its orthogonal complement must contain the active line (the corresponding rank-one character projector preserves both). Thus the action is absolutely irreducible. As 19 is prime, imprimitivity would give permuted lines. A monomial order-four operator of movement two cannot have a four-cycle, which costs at least three. Its square is therefore diagonal in that system. Yet J₁² and J₂² do not commute: their negative planes have orthogonal separate p axes and the two v lines are neither equal nor orthogonal. This excludes permuted lines.

**Failure of finiteness.** The trace of A₁J₁ is 18−1−4/5=81/5. Indeed J₁ removes the diagonal contributions on p₁ and the normalized v₁, replacing them by off-diagonal terms. This trace is not integral, so the image is infinite. All local generators nevertheless have finite order.

**Graph calculation.** Attach each pair to the core by a trivial-inertia edge. The tail equation places the edge variable in span(v_i,p_i). The core equation kills all p coefficients and requires F x=0 on the v coefficients. Thus x=Xz and w=3. Each edge form is a positive multiple of the corresponding squared row of X. The last three supply the diagonal forms and each pair 1,ω supplies the two real off-diagonal directions. Hence R=9. Active endpoint coefficients are the same nine rows up to fixed scalars, and conjugate rows on the other embedding. Rows 1,3,5 and rows 7,8,9 are disjoint bases. By the determinant calculation of #118 the formal two-block matrix has generic rank six for independent nonconstant endpoint ratios. No limiting Hodge structure or period rank for this group is asserted.

**Replay.** Run python3 -I evidence/hho/p1/sixth_pair_control.py from the root. The adjacent output checks the matrix construction, trace, kernel, edge forms and bases using the exact arithmetic of #115. The proof of §1 is independent of the code.

[OPEN] For finite primitive data avoiding this spectrum, can the other moving eigenvalues on a core element still permit simultaneous ranks 9 and 6? Review requested on the two lattice traces, coincident-plane case, and scope of the infinite control.
