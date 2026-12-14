# HHO P1 — Movement three and commuting lifts of the four-point character

[SESSION — proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00048. Base 66b0404. Uses #122 at 4576450 §§1–4, HCG hcg-v0.6 §§6.24(b), 6.25(f,g) and the exponent pattern of #117 r2. No register, grade or adoption change.

## 1. Two tests and scope

Work over K = ℚ(√−3). Movement is rank(I−g) in the full representation. We test necessary conditions for a nonsplit (H)-candidate, so d ≥ 15 and the finite absolutely irreducible image contains no reflection, subject to the HCG inputs above. Every element tested below moves at most five dimensions. We include the fixed eigenvalue 1 in the graph even when omitting it from a printed tuple.

* A disconnected prime-power ratio graph in #122 has a component away from 1 of weight at most five. The integral block argument and the induced-period bound then exclude dominance. This part needs only d larger than the movement and the period hypotheses.
* An element with a reflection power is impossible for a nonsplit (H)-candidate. This test alone makes no assertion excluding split dominance.

A pass means only that neither exclusion fired. All phases below are in turns, so eigenvalues are exp(2πi t). Multiplicities are retained.

## 2. All moving triples [ALG, exact enumeration]

An unordered K-rational moving triple is a multiset of Galois orbits. The orbit length for order n equals φ(n) when 3 does not divide n and φ(n)/2 otherwise. The bound φ(n)² ≥ n/2 from #122 gives n ≤ 72 for length at most three. The complete possibilities are:

| Orbit partition | Count | Construction |
|---|---:|---|
| 1+1+1 | 35 | Three of five nonidentity sixth roots with repetition |
| 2+1 | 15 | One of three quadratic orbits (orders 4 or 12) and a sixth root other than 1 |
| 3 | 4 | Two orbits each at orders 9 and 18 |

The two tests give 16 disconnected only, 4 both, 13 reflection power only, 21 unresolved. Thus 20 spectral types preclude dominance, and 13 more preclude nonsplit (H) under the stated inputs. The orders of the unresolved triples are exactly 2,3,4,6,9,12. If one eigenvalue is a primitive sixth root, all three eigenvalues of a surviving triple are sixth roots. With determinant one the only such triples, up to complex conjugation, have exponents (1,1,4) and (1,2,3) modulo six. See the adjacent replay output for the full list.

## 3. A restricted lift problem [ALG, exact enumeration]

Fix four labelled commuting local elements with product one. Assume all other flags at the vertex have identity monodromy. Each element moves at most three dimensions. In their simultaneous complex eigenbasis there is an active character with exponents (1,3,4,4) modulo six, and the vertex parabolic dimension is exactly two. This includes the conjugate pattern after inverting all characters. No claim is made that every vertex satisfies these assumptions.

For a nonconstant character column with k nontrivial entries, the genus-zero parabolic dimension is k−2. Indeed the movement sum on this line is k, there are no invariants and the product-one condition forces k ≥ 2. The active column accounts for the entire two. Thus each additional nontrivial column has opposite phases on exactly two rows. Ignore globally fixed columns. If n auxiliary columns remain, 4+2n ≤ 12, so n ≤ 4.

Each auxiliary Galois orbit uses the same two rows throughout. Each row has only two remaining movement slots. Orbit length is therefore at most two, allowing both sixth-root columns and the three quadratic orbits of §2. For each of six row pairs choose the phase at its smaller index and its inverse at the other. This gives 30 singleton options and 18 double-orbit options. The script enumerates unordered multisets of these options with total auxiliary size n and enforces the row capacities. It does not divide by permutations of the labelled punctures. All counts concern character multisets, not conjugacy classes of global groups.

| n | Before tests | Four rows pass | All words pass | All words pass and all determinants one |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 30 | 0 | 0 | 0 |
| 2 | 483 | 0 | 0 | 0 |
| 3 | 2540 | 32 | 8 | 2 |
| 4 | 2847 | 154 | 8 | 0 |
| Total | 5901 | 186 | 16 | 2 |

The joint calculation closes the four phase rows under addition modulo one. Since the generators commute and are simultaneously diagonal, this is the entire local image. Every word has movement at most 1+n ≤ 5. The program cross-checks the joint decision by testing for a one-coordinate word directly and searching all nonempty cuts away from 1 for a missing connection.

## 4. Consequences and limits

All sixteen remaining patterns use only sixth roots. For n=3 the local image has order 18 and sorted movements (2,2,3,3). For n=4 the order is 54 and all movements are three. In both cases the involution obtained by cubing the first row acts by −1 on the active line and exactly one auxiliary line. It equals the cube of the second row, while the other two cubes are identity. Indeed only two columns have odd exponents and these are supported in odd parity exactly on the first two rows, by the replay checks and product one.

Under the **additional** determinant-one hypothesis, the two patterns differ by interchanging the last two marks. One representative, rows indexed by local elements and columns starting with the active character, is

$$
\begin{pmatrix}
1&3&2&0\\
3&3&0&0\\
4&0&4&4\\
4&0&0&2
\end{pmatrix}\pmod 6 .
$$

This is a candidate local restriction. It neither supplies an ambient finite irreducible group nor proves that the family is dominant. The argument does not treat noncommuting lifts, extra ramified flags, or movement above three for one of the four generators. In particular it does not eliminate the #117 core.

Replay from root with python3 -I evidence/hho/p1/movement_three.py. The adjacent output lists the surviving triples and each auxiliary multiset in turns, followed by local image order and the determinant-one flag. Standard library only. Review requested on the Galois cutoff, simultaneous column count and word-level exclusions.
