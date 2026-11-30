# Incoming report R (2026-11-30): symmetric-parameter coefficient ideal; split Gröbner basis

Status: received. Checked locally (see below). Not a proof.

## Claims
- **N1.** Expand Q_n = Σ_β c_β(E₂, …, E_n) x^β in the free Artin basis of the splitting algebra. A zero-sum set A of distinct elements has a simple cyclic ordering iff some c_β(e(A)) ≠ 0. So instead of 1 ∈ 𝔠_n ⊗ F_p, the weaker target E_n^k ∈ 𝔠_n ⊗ F_p suffices.
- **N2 (coordinate-axis saturation).** For ⌈n/2⌉ ≤ j ≤ n: E_j^{⌊D/j⌋} ∈ 𝔠_n + (E_i : i ≠ j) over Z[1/(n·j)].
  - Witness: the j-th roots of unity in geometric order, with n − j zero labels inserted into distinct gaps.
  - This uses the fact that Q_n omits adjacent differences.
- **N3 (complement moments).** For A ⊆ F_p^× with complement H, h = |H|: some e_j(A) ≠ 0 with 1 ≤ j ≤ min(|A|, h). The proof is Newton's identities plus Σ_{x∈F_p^×} x^k = 0.
- **N4.** {v^j h_{n−1−j} : 0 ≤ j ≤ n−1} is a lex Gröbner basis of (h_{n−1}, h_n), and gr_v P_n ≅ K[t,v]/(t,v)^{n−1}.
- **N5.** For even n, there are q with q mod v ≠ 0 and tq = 0. Generic transfer is impossible; this is the same phenomenon as §63's annihilator counterexample.
- **Proposed target:** E_n ∈ √(𝔠_n ⊗ F_p), or for dense sets E₂, …, E_{h+1} in the radical.

## Local checks
- **N2 witness** (`axis_witness_check.py`, `.log`): 731/731 witness tuples have Q_n ≠ 0, n = 4..12, over C and over F_p (p ≡ 1 mod j).
- **N4:** correct for n = 4..9 (mod 101) (in `boundary_annihilator_check.log`).
- **Radical target** (`symparam_radical_check.py`, `.log`): for n = 4, 5, both E_n ∈ √𝔠_n and 1 ∈ 𝔠_n hold, in characteristic 0 and mod 5, 7, 11.
  - This is uninformative, since γ_n = 1 there.
  - Points from non-sequenceable multisets such as {a, a, −a, −a} are **not** in V(𝔠_n): the coefficients do not all vanish there, because of nilpotents in the non-reduced algebra. So such multisets are no obstruction to the radical target.
- **Logical status.** By weighted homogeneity, 1 ∈ 𝔠_n ⊗ F_p ⇔ p ∤ γ_n (the coinvariant content). Since γ_n ∈ {1, 2} for n ≤ 9, the radical target only matters at ranks where an admissible prime divides γ_n, and none is known.
