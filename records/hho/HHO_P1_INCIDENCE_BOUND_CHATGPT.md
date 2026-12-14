# HHO P1 — A joint bound on edge forms and moving attachments

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00039. Base b971d47. Graph conventions of #113. Period application conditional on #116 and the endpoint calculation of #118 at d18d7eb. No parity or adoption claim.

## 1. Scalar incidence lemma [ALG]

Let Z be the kernel of a finite homogeneous complex linear system. Group its variables into edges, with a positive diagonal Hermitian form on each group. Write w = dim Z and R for the real dimension of the span of the edge forms restricted to Z. Each scalar column belongs to one edge with two designated endpoints and has entries only in rows of those endpoints. An endpoint can have many rows.

Delete variables vanishing identically on Z and discard empty rows. The kernel dimension is unchanged. For each remaining column i at endpoint v let d(iv) count nonzero entries there. Define

$$
L=\#\{(i,v):d(iv)=0\},\qquad
D=\sum_{i,v}\max(0,d(iv)-1).
$$

Then

$$
\boxed{R+L\le 3w+D.}
$$

Proof. There are n live variables and no row of length one. Let b rows have length two and h have length at least three. Join variables appearing together in a length-two row. Within each of the c connected components, variables are fixed nonzero multiples of one parameter. Cycle consistency follows from liveness. Thus b ≥ n−c, and the remaining h equations give w ≥ c−h. Each diagonal edge form is a linear combination of the c squared parameter norms, hence R ≤ c. Counting nonzero entries gives

$$
2(n-c)+3(c-w)\le 2b+3h\le 2n-L+D.
$$

This proves the claim without requiring row independence. In particular linear dependence of the length-two equations creates no gap.

## 2. Application to #113 [ALG]

Choose an orthogonal basis in each edge fixed space and test the signed vertex equation against a basis of its vertex fixed space. The coefficients are inner products because the vertex space is contained in the incident edge space. This gives exactly the preceding system. The edge basis must be the same at both ends up to the prescribed transport. L and D are presentation dependent.

For a unitary monomial representation in a common orthonormal system of lines, the invariant vectors of a subgroup decompose by coordinate orbits. Each orbit gives either zero or one fixed line, since one coordinate determines all others by transport. Choose these disjoint-support bases. Each edge orbit is contained in a single vertex orbit at either end. Thus d(iv) ≤ 1 and D=0. In particular

$$
R+L\le 3w
$$

for any such monomial graph. This statement does not need nonsplitness.

## 3. What L controls [THM-cond]

Consider only the derivative from moving unramified attachment points with fixed graded normalization data as in #116 and #118. Write E for its complex rank on the two extension blocks together. Assume a single active character on a coordinate line at the core, nontrivial on the core group, with the opposite embedding treated by duality. Use the coordinate basis on each trivial-inertia edge. Each distinct moving point is one complex parameter. The nodal comparison is an additional hypothesis.

A nonzero endpoint derivative requires a live active coordinate on that edge. The active line is orthogonal to the vertex fixed space, so its column has zero entries at that endpoint. The dual coordinate is live exactly when the original is live. Different contributing attachment points use distinct column-endpoint pairs. Hence E ≤ L. More generally the same conclusion holds whenever contributing parameters can be assigned injectively to missing live incidences. This last hypothesis must be checked, for instance if a character mixes several coordinates.

For these motions, w=3 gives

$$
R+E\le 9+D.
$$

Thus R=9 and E=6 together require D ≥ 6 in **every** compatible presentation satisfying the assignment. In the monomial coordinate case R+E ≤ 9. With one varying graded line the sum of these three contributions is at most ten. No claim is made about extra directions from smoothing, varying other normalization data, or higher-order terms. These inequalities bound the indicated certificate, not the smooth differential from above.

## 4. Checks and sharpness

Run python3 -I evidence/hho/p1/g616_incidence_bound.py from the repository root. See the adjacent output. The script reuses the #115 exact engine for the graph rank and field operations. It builds scalar rows by testing against fixed vectors, verifies disjoint supports, computes the live variables from a kernel basis and counts the length-two components. This is a consistency check, not an independent implementation of R.

| Marking | Fan centre | w | R | L | R+L |
|---|---:|---:|---:|---:|---:|
| P1 | 0 or 4 | 3 | 8 | 1 | 9 |
| P2 | 0 | 3 | 7 | 1 | 8 |
| P2 | 4 | 3 | 8 | 1 | 9 |
| P3 | 0 | 3 | 5 | 2 | 7 |
| P3 | 6 | 3 | 7 | 2 | 9 |

P3 has a second nontrivial coordinate with no weight-one contribution, so L need not be E. The P1 and P2 fans centred at 4 attain R+E=8+1 under #116. In the #118 stars the six live doubled spokes each have one missing active incidence at the core. The two single spokes are dead. Thus L=6 and R=3, with E=6 under #118. This explains the two equal sums by one count.

[OPEN] No general D ≤ 5 bound is proved. In particular the monomial result does not settle the primitive reflection-free case. The next test is to minimize excess entries while retaining the endpoint assignment, or show that the geometric hypotheses impose an additional dependence. Review requested on the scalar reduction, the assignment E ≤ L and the distinction between certificate rank and smooth rank.
