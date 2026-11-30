# Incoming report V (2026-11-30): uniform survival of complete chord layers via block alternation

Status: received. Checked locally (see below). Not a proof of full chord survival.

## Claims
- **Theorem 1.** P_{n,k} = Π_i (x_i + … + x_{i+k−1}) ≠ 0 in R_n for 2 ≤ k ≤ n − 2 and characteristic 0 or p > n.
  - Proof: deg = n, so if P_{n,k} lay in the ideal it would be constant on the orbit of the n-th roots of unity.
  - But an adjacent swap changes it by a nonzero factor.
- **Orbit-degree criterion.** Suppose deg f = rn. If Alt_ℬ f (alternation within disjoint blocks of sizes L_j) is nonzero at some orbit point and Σ C(L_j, 2) > (r − 1)n, then f ≠ 0 in R_n.
- **Theorem 2 (layers 2–3, n ≥ 14).**
  - Uses 5-label blocks separated by gaps of 2, with the identity Alt₅ G₅ = −6 e₃ Δ₅.
  - Blocks are chosen with a without-replacement Schwartz–Zippel bound.
  - n = 20 uses an extra two-label alternation and the fact that Φ₂₀ ∤ P(z).
- **Theorem 3 (layers 2–4, n ≥ 44).** 8-label blocks; Alt₈ G₈/Δ₈ = −4172 e₁² + 43548 e₂, content 4.
- **Theorem 4 (layers 2–5, n ≥ 196).**
  - Alt₁₀ G₁₀ = 0, by reflection.
  - The first-boundary matrix of U_q = Alt(G₁₀/(x₁ + … + x_q))/Δ₁₀ (q = 1..4), in the basis (e₁⁴, e₁²e₂, e₂², e₁e₃, e₄), has rank 4 and gcd of maximal minors 24.
- **Theorem 5.** For r ≥ 8 consecutive layers, no arrangement of isolated blocks satisfies the orbit-degree inequality, so cross-block factors must be controlled.
- **Rank 13.** Two quadratic markers on T₁₂ have coefficient gcd 2, so Q₁₃ ≠ 0 in every odd characteristic.
- **Proposed next step:** control cross-block resultants Res(F_I, F_J).

## Local checks (`experiments/linear_alternation/layer_block_check.py`, `layer_block_check.log`, `layer_block_ten.log`)
- **Theorem 1:** the Artin normal-form content of P_{n,k} is 1 for every 2 ≤ k ≤ n − 2 and n = 5..8 (2 at n = 4).
- **Identity (1):** Alt₅ G₅/Δ₅ = −6 e₃ exactly (13 factors), with a consistent overdetermined fit.
- **Theorem 3 certificate:** Alt₈ G₈/Δ₈ = −4172 e₁² + 43548 e₂ exactly (30 factors).
- **Theorem 4 (ten-label matrix):** rank 4, gcd of maximal minors 24, reproduced (`layer_block_ten.log`).
- **n = 20 step:** checked by hand. Φ₂₀ and P are monic of degree 8 with degree-7 coefficients 0 and 3, so P ≠ Φ₂₀.
- **Orbit-degree criterion:** checked by hand. If f ∈ (e₁, …, e_n), then f|orbit = ±g_n|orbit with deg g_n = (r − 1)n. Alternation of a nonzero polynomial within the blocks is divisible by Π Δ_{L_j}.
- **Rank 13:** not rerun (markers not given). The ledger's linear packet already covers m ≤ 14.

## Combinatorial meaning
A homogeneous f ≠ 0 in R_n ⊗ F_p has a unit constant Artin coefficient, so it is nonzero on the permutation orbit of every zero-sum n-set of distinct elements.

So Theorem 4 says: every zero-sum A ⊆ F_p^× with |A| = n ≥ 196 and p > n has a cyclic ordering with no zero-sum cyclic window of length 2..5. Theorems 2 and 3 say the same for lengths ≤ 3 and ≤ 4.

This is short-window elimination. It is the same kind of statement as report E's short-interval elimination (m ≥ 8r³, via a local lemma), which is reachable by probabilistic means.
