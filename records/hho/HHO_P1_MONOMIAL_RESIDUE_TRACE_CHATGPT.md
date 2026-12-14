# HHO P1 — Monomial residues via the intermediate curve

[SESSION — ALG] GPTHHOOWN01, 2026-12-13, CLAIM 00014. Direction 1 step 2 of HHO_P1_D_PARITY_SCOPE_CLAUDE.md. Review proposal under the hypotheses of HHO_P1_OKS_PRIMARY_SOURCE_READING_CHATGPT.md §6 (#108). Governing edition hho-v0.5 unchanged.

**Result for review.** The transposition residues alone span the whole residue space for each of the five G(6,1,6) controls. Any 13 transposition points suffice in P1, P2, Q0, Q2 and any 11 in P3. The exact rank reduces to the rank of a multiplication on the intermediate curve. We recover the existing upper bounds without asserting equality with them.

## 1. Factor the unscaled Schur sum

Work at one smooth point of the full marked effective family in #108. Write X for the effective Γ-cover, Γ = G(6,1,6), U its natural representation. Let H stabilize the first coordinate line with character τ, Y = X/H, and write

$$
 X \xrightarrow{p} Y \xrightarrow{f} \mathbf P^1,\qquad \pi=fp.
$$

The six lines form a transitive system, so U is induced from τ. In the notation of #108 let α = a(e₁), β = a′(e₁^∨) for a in A and a′ in A′. These evaluations identify the two spaces with the τ and inverse-τ eigenspaces of holomorphic forms on X by Frobenius reciprocity. Explicitly, extend a form on the first line by translates to the six lines. Changing a representative by h in H multiplies its generator and its image by the same character. The dual generator takes the inverse scalar.

The product αβ is H-invariant and descends to a meromorphic quadratic m(a,a′) on Y. At a point of inertia order e for p, an invariant quadratic has lowest possible exponent e−2 upstairs, hence at most a simple pole downstairs. For trivial τ on inertia the two forms each have order at least e−1, hence no pole. Thus, with D the reduced nontrivial τ-inertia divisor,

$$
 m:A\otimes A'\longrightarrow V=H^0(Y,K_Y^2(D)),\qquad p^*m=\alpha\beta .
$$

With the inverse-pullback left action the six paired translates sum to the Schur sum S. Over an unbranched disc these products are precisely the six sheets in the trace (sum of inverse-branch pullbacks). Meromorphic continuation gives

$$
 (\pi^*)^{-1} S=\operatorname{Tr}_f m.
$$

There is no division by six in this identity. The additional scalar for the period codifferential in #108 is |Γ|/6. The rest of the argument concerns the unscaled trace.

## 2. Where the pole coefficients come from

Write t for the number of twisted swaps and s for the number of diagonal reflections. Use the twenty distinct branch values of each tuple in evidence/hho/code/g616.py.

- A swap has one 2-cycle on the six sheets. The returning scalar on that cycle is 1 since the twists cancel. The other four sheets have scalar 1. Thus f has one simple ramification point there and D has none.
- A diagonal reflection fixes all sheets and acts nontrivially on exactly one. Thus f is unramified there and exactly one point contributes to D.

Consequently deg D = s and 2γ−2 = −12+t by Riemann–Hurwitz, with γ the genus of Y. Even when a diagonal reflection has order two, its permutation type distinguishes it from a swap.

For v in V denote by ℓ_j(v) the simple-pole coefficient of its trace in a chosen local base coordinate. At a swap take z=w² and v=h(w)dw² on the ramified sheet. The local trace is

$$
 \frac{h(w)+h(-w)}{4w^2}dz^2,
 \qquad \ell_j(v)=h(0)/2 .
$$

The other sheets are regular. At a diagonal value ℓ_j reads the pole coefficient at the unique marked point in the lifted base coordinate. These coefficients depend on coordinates, but their span is unchanged by rescaling. In particular every residue tensor is in the **same** subspace im(m^∨) of (A⊗A′)^∨ at this fibre. No constancy of that subspace across the family is assumed.

## 3. The transposition evaluations suffice

Set L = K_Y²(D), of degree b = 4γ−4+s. All cases have γ ≥ 2 and b > 2γ−2, hence h⁰(L) = b+1−γ by Riemann–Roch and negative degree of the Serre dual bundle. Here t+s=20 gives b=t−4.

If ℓ_j(v)=0 at any b+1 distinct swaps, v vanishes at the corresponding b+1 distinct points outside D. A nonzero section of L has exactly b zeros with multiplicity. Hence v=0. Equivalently those evaluations span V^∨, and the trace on V is injective. Applying m^∨ proves

$$
 \operatorname{span}_{j\in I} R_j
 =\operatorname{span}_{j\ {\rm all}} R_j
 =\operatorname{im}(m^\vee),\qquad
 \ker(\operatorname{Tr}_f m)=\ker m
$$

for every subset I of t−3 swaps, with R_j = ℓ_j ∘ m. In #108 coordinates rank dPer equals rank m, since a quadratic on the sphere with all pole coefficients zero is holomorphic and therefore zero. The three redundant branch motions from PGL₂ do not require a second subtraction from this rank.

| Tuples | t | s | γ | b | Sufficient swaps | Rank ≤ h⁰(L) | dim ker m ≥ |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1, P2, Q0, Q2 | 16 | 4 | 3 | 12 | 13 | 10 | 6 |
| P3 | 14 | 6 | 2 | 10 | 11 | 9 | 7 |

[ALG] Thus deleting any three swap tensors and all diagonal tensors preserves the span. The counts are sufficient, with no minimality claim. This recovers HHO-NEG-G616 and the rank-one induced bound in HCG ledger hcg-v0.6 §6.24 by a direct residue calculation. The sharper statement here concerns which directions suffice.

## 4. Controls and limits

W5 and these five tuples all have d=6, twenty reflections and individual rank caps one. For W5 we use only the recorded rank 16 on its component (HCG-THM-G34D-SW5, §6.15). The common cap cannot distinguish the outcomes. The six-line factorization above is specific to the monomial controls. No assertion about equal local spectra, all imprimitivity systems, arithmetic parity, B2 or adoption follows.

[NUM] Run python3 -I evidence/hho/p1/g616_residue_checks.py from the repository root. The adjacent output records a restricted AST read of the frozen cases, sheet connectivity, dimension arithmetic and local monomial checks. The script assumes the D, T and pairs definitions as inspected, and performs no period computation. Input main 7d1f665, public HHO register and #98/#108. No fresh external proof audit.

[OPEN] Check the translate convention, ramification types and evaluation argument independently. Determining whether m is surjective is a separate multiplication problem. No rank equality with 10 or 9 is claimed.
