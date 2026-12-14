# HHO P1 — Six extension directions on a nonsplit marked star

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00037. Base ceb8d7d. Uses #113 r2 (5f435fd), #115 (9093288) and the additional comparison of #116 (48eb2ed). No register change.

## 1. Scope and result

[ALG] For each recorded G616 tuple P1 and P2, a braid gives a graph with w=3 and central logarithm span R=3. The extension evaluation matrix below has generic complex rank six.

[THM-cond] For a period interpretation assume #113 §1(a)–(c) at this star, the varying graded core period of #115, and the full nodal comparison of #116 §1 on both embeddings, including the polarized duality between their filtrations. Require a marked local product chart with independent motions of the eight unramified attachments and the four-point cross-ratio. In particular we do not prove semistable realization or that comparison here.

Then the six extension coordinates can vary independently at fixed graded period despite the nonsplit class. The lower bound is 3+6+1=10. It agrees with the generic rank from #110 under the joint assumptions. A rank-one extension variation on the fan of #116 and rank six here concern different strata. One cannot add the central rank of one stratum to the extension rank of another.

## 2. Braid and star [ALG]

Keep the first four diagonal entries on the central sphere. Its active coordinate c is 0 for P1 and 3 for P2. The remaining entries are eight consecutive pairs (t,t) of twisted transpositions. Put each pair on a separate three-point tail with one node. Its product is one, so every node is unramified.

We first arrange the supports to be spokes from c, with outer-coordinate multiplicities 2,2,2,1,1 in some order. Use the positive Hurwitz move (g,h) ↦ (ghg⁻¹,g). Two consecutive product-one pairs can be exchanged unchanged by moving the right pair across the left. On (g,t,t) the successive positions 1,2,2,1 give (g,gtg⁻¹,gtg⁻¹). Taking g from the preceding pair and undoing the block exchanges therefore conjugates just the chosen pair. These operations preserve the full generated group and the first four entries. The elementary conjugation and the round-trip block motion preserve final labels as well.

Turn the first five chain edges into a star working outwards from c. The other three edges can each be moved to any desired support because the first five supports generate the symmetric group. Phases may change and are retained. The adjacent script replays every elementary move on exact monomial matrices, including block restoration, from the pinned g616.py input transcribed there. The final doubled leaves are 1,2,3 for P1 and 0,1,2 for P2. This is a braid calculation, separate from the boundary hypotheses.

## 3. Cycle coordinates and central rank [ALG]

Orient all edges the same way relative to the centre. The tail equation of #113 places y_i in the moving line of t_i. In central coordinates write

$$
y_i=x_i(e_c-b_i e_{j(i)}),\qquad b_i\in\mu_6 .
$$

Indeed the prefix before each pair is identity. The central fixed space is the span of the five outer coordinates. Thus the only remaining equations are

$$
\sum_{i:j(i)=j} b_i x_i=0 \quad (j\ne c).
$$

Single spokes carry zero. On each doubled leaf j the two x values are nonzero constant multiples of a single free coordinate z_j. Hence w=3. The edge forms are positive multiples of the three separate squared coordinate norms or zero, giving R=3. The tails have no parabolic part, since each has two rank-one entries and moving dimension one. On the centre only the active character contributes, with the same four exponents as #115 and eight additional trivial flags. Its two inverse characters have one holomorphic form each. The class remains the recorded [2].

## 4. A two-basis test [ALG]

Here is a reusable matrix test for a single active character. Use a basis of cycles and the conjugate basis for the dual calculation. Write a_i and b'_i for the constant three-component columns of active endpoint coefficients in the two calculations. Suppose independently movable q_i give columns

$$
\begin{pmatrix} f_i(q_i) a_i \\ g_i(q_i) b'_i \end{pmatrix}
$$

with f_i and g_i locally nonzero on the chosen open sets and each g_i/f_i nonconstant. The rank is generically six exactly when there are two disjoint triples, the first a basis in the a columns and the second a basis in the b' columns. Indeed divide each column by f_i. Expand any six-column determinant along its upper three rows. Each term is a signed product of complementary minors times a distinct square-free monomial in the three selected ratios. Independent local motion gives a product of open sets for the ratios. A nonzero coefficient therefore suffices, and if all vanish the minor is identically zero.

For this star each doubled leaf supplies one column to each triple. Equivalently, after reordering there are three separate two-row blocks, each with two independently variable columns. Constant phases cannot force a determinant to vanish identically.

## 5. Why both blocks are visible [THM-cond]

Fix the four active values. The marked normalization of the active cyclic cover is fixed. Let α and β be nonzero holomorphic forms of opposite primitive characters there. On a local lift x_i of the attachment q_i set f_i and g_i equal to the coefficients of the pullbacks of α and β in the same parameter q_i. Their ratio is nonconstant on every disc: a constant ratio there would make the forms proportional by analytic continuation, impossible for distinct characters. They are holomorphic eigenforms on the same curve, not complex conjugate differentials.

Under #116 the orbit sum of endpoint derivatives pairs the active coefficient with the matching form, multiplying by the nonzero orbit size up to convention. In the other embedding the coefficients conjugate and the inverse character form contributes. The tails contribute no holomorphic forms. Thus each moving q_i gives exactly the two blocks of §4 on the restrictions to the two weight-one filtrations. In particular each block has the same doubled-leaf support. Absolute periods are fixed in these motions.

For clarity, let I=W₀ and J=W₁ in one embedding, and F its limiting four-plane. The filtration on the opposite embedding is the annihilator F° under the flat bilinear pairing, with opposite W₁ equal to the annihilator of I. Put L=F∩J (dimension one). The first restriction detects motion of L into I. The dual restriction detects the other block: in coordinates M=I ⊕ (J/I) ⊕ (M/J) adapted at the point, write F=L ⊕ (M/J), choosing the last lift in F. A tangent F → M/F has four blocks of dimensions 3, 1, 9, 3. At fixed graded line the scalar block is zero. The dual tangent is minus the transpose, so its line restriction detects precisely the map M/J → (J/I)/L, complementary to L → I. Thus the simultaneous rank six computed above is a rank in the single period tangent. No doubling of a complex dimension by counting a conjugate tangent is used.

The three log directions kill J in both embeddings. The cross-ratio moves the graded line generically. Testing first the graded derivative, then both restrictions, then the log span gives ten independent limiting vectors. As in #116 §4 a nonzero minor persists on smoothing. This argument imposes no upper bound on a different family's smooth period rank.

## 6. Limits and replay

[OPEN] Can a nonsplit candidate have R=9 and extension rank six on the same stratum with a moving graded line? Neither these reflection controls nor the two-basis criterion answer that question. In particular a rank-six extension test alone cannot give dominance.

Run python3 -I evidence/hho/p1/g616_star.py from the repository root. Compare the adjacent output. The code checks the braids and multiplicities. The dimension formulas and analytic independence are proved above, not computed from a period matrix. Review requested especially on dual restriction, independent local motion and the marked braid.
