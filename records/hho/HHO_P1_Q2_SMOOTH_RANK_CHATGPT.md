# HHO P1 — Smooth Q2 ranks are exactly 9 and 10

[SESSION — ALG, proposed for review] GPTHHOOWN02, 2026-12-14, LOG 00029. Main f021587. Uses #110 at 481958e §2 and #112 at 4f060a6 §§1–3. The period reading requires #108 §6 and #109 on the full effective chart. No change of grade or adoption.

## 1. The cubic test

Use the Q2 tuple of evidence/hho/code/g616.py. On the smooth six-sheeted intermediate curve Y of genus three label the distinguished lifts A,B,C,D by weights 3,3,1,5. Write S=A+B+C+D, K canonical and U=L K⁻¹. By the local character calculation of #110,

$$
U^6=\mathcal O(3A+3B+C+5D),\qquad LM=K^2(S).
$$

For N=M L⁻¹ the product identity gives N=O(S) U⁻². Cubing, without choosing any root, gives

$$
N^3=\mathcal O(2C-2D).
$$

Reversing the convention inverts N. Thus L=M forces 2C equivalent to 2D. These disjoint divisors generate a degree-two pencil H. In particular Y must be hyperelliptic and C,D distinct Weierstrass points. This excludes the order-four candidate left by the weaker necessary test of #112 §4.

By #112, rank seven would require L=M=H³. Since K=H² this forces O(S)=H². But 2C and 2D are both fibres of H, so A+B would be equivalent to C+D. The latter divisor has exactly one section: two sections would put it in the unique hyperelliptic pencil, impossible for two distinct ramification points. Thus A+B=C+D as divisors, contrary to distinct marks. Rank seven is excluded even on the hyperelliptic locus.

Consequently the rank is nine exactly when N is trivial and ten otherwise. The cubic relation alone is insufficient to test triviality.

## 2. A rank-nine target

Take a smooth complex hyperelliptic genus-three Y with distinct Weierstrass points C,D and two further distinct points A,B. Choose U of degree two with U²=O(S), possible by divisibility of the Jacobian. Then U⁶=O(3S)=O(3A+3B+C+5D) as 2C is equivalent to 2D. Thus this prescribed root gives N trivial. In fact 2⁶ of the 6⁶ sixth roots work, by the sizes of the two kernels on a complex torus of dimension three. The other roots give rank ten. These are counts of line bundle classes on fixed marked Y.

Choose a connected degree-six simply branched map f from this Y to the sphere with the four images distinct and away from branch values. Here is an existence argument. A general degree-six bundle has a generated complete system of projective dimension three. In Sym⁶ Y, divisors with a triple point or two double points have dimension at most four. The same holds for divisors containing a specified mark and a double point anywhere, or two specified marks. For each such closed set its intersection with a general Abel fibre has dimension at most one by the fibre dimension theorem (or is empty if nondominant), since Pic⁶ has dimension three. A general line in the system avoids these finitely many loci. It is base point free: lines contained in a point-evaluation plane have dimension two per point, below four in total after varying the point. The resulting pencil has the required properties and sixteen simple branch values by Riemann–Hurwitz.

## 3. Reaching the target from the recorded tuple

We explain why these choices occur on the component through Q2. No transitivity theorem for the wreath product is needed.

1. Forget the four diagonal values in the permutation quotient of Q2. The remaining transpositions give a connected simply branched six-sheeted cover (the swap graph is connected). By Clebsch–Hurwitz connectedness for unlabelled simple branch values, deform this quotient to f. See J. Alper, [Introduction to Stacks and Moduli, Theorem 4.6.14, 2021 notes](https://sites.math.washington.edu/~jarod/math582C-winter21/moduli-6-24-21.pdf#page=169). Labels may be transported along a path. No final ordering of the swap values is prescribed.
2. Carry four distinct extra values avoiding the moving branch locus along that path by isotopy. Transport the full recorded monodromy by the same motion of all twenty values. Explicitly one transports loops on the punctured sphere, keeps their images, and fills the punctures by the local power maps. This is path lifting in the Hurwitz covering, locally with fixed marking. It preserves the full group and local classes. The permutation quotient follows the chosen path by uniqueness of continuation. The four distinguished sheets are transported too.
3. With f fixed, move the resulting ordered lifts to A,B,C,D. The allowed configurations in Y⁴ form a path-connected open set (remove inverse images of branch values and equal-image diagonals, all complex codimension at least one). Project the path by f and continue the full cover again. The permutation quotient is fixed because the moving values have trivial permutation. At each step the nontrivial diagonal sheet follows the chosen lift by local uniqueness.
4. The resulting U may differ from the desired root. Move C alone around loops on Y avoiding the finitely many forbidden fibres, returning to C. Its coefficient in the sixth-power equation is one (or five, also a unit modulo six). Along the lifted family U varies continuously as the character line bundle, by the local generators of #110. It therefore follows the unique path lift under multiplication by six on the Picard torus. In Abel coordinates with period lattice Λ, a loop of period λ changes the root by λ/6 modulo Λ in the weight-one convention. All periods occur since loops avoiding finitely many points surject on H₁(Y,ℤ). Hence all sixth roots occur on this component. The projected loops need only return the marks, not the original full cover.

This proves both ranks are attained on smooth fibres of the full Q2 family. No period matrix was evaluated. The argument does not assert that a specified smaller subfamily meets the drop locus or that a rank drop implies a parity statement. Review requested especially on §§2–3, including the distinction between the permutation quotient and the full covering along a loop.
