# Incoming report K (2026-11-30): research audit; cyclic-gap absorption

Status: received. The analytic theorems A–D and the p = 31 counterexample were checked locally. The 107.5M-cycle census was **not** rerun. Not a proof of Graham's conjecture.

## Claims
- **Strategy.** Two independent sufficient routes:
  1. minimum-atom absorption, extended with a global "one member of a family succeeds" argument;
  2. integral saturation of the coinvariant residue Q_n. The target is that every prime dividing the content γ_n is ≤ n, possibly via an ideal descent I_{n−1}Λ_n ⊆ I_nΛ_n over Λ_n = Z[1/n!].

  Proposed effort split: absorption/gaps 40%, coinvariant 35%, relation rank 15%, explicit dense/structured cases 10%.
- **Theorem A (exact gap criterion).** For root x, host edge y→z of a fixed simple B-cycle, and atom C minimum with |C| = k, the number of successful internal cuts is (g⁺(x,y) + g⁻(x,z) − k − 1)₊. Minimality of C rules out collisions between the two new vertex groups.
- **Theorem B (support absorption).** W ≥ k(2|V−X| − (k+1)m), so 2|V−X| > (k+1)m implies absorption into that fixed cycle.
  - Identity: |V−X| = km − E/2 + Σ_{r(u)>0} C(r(u)−1, 2), so B strictly contains the cut-averaged energy criterion E < (k−1)m.
  - For k = 3 the condition reads E − 2T < 2m.
  - Ceiling: the criterion can only apply when m < 2p/(k+1).
- **Theorem C (gap-distribution obstruction).** Total failure on a fixed cycle implies Σ_{j≥t} N_j ≤ Σ_{j≤k+1−t} N_j for every t; in particular N_k ≤ N_1.
- **Theorem D (collision-distance band).** If D_ij = D_i'j' with a = i'−i (mod k) and b = j'−j (mod m), then a ≤ b ≤ a+m−k. When m = k, collision classes lie on diagonals.
- **p = 31 census (Proposition 180 set).** Across 107,500,164 simple complement cycles over all 16 minimum atoms:
  - the energy certificate covers 33.71%, the support certificate 71.68%, and the exact test 99.999998% (2 failures);
  - the minimum over atoms of the mean |V−X| is 30794254/1247685 ≈ 24.68 > 24, so the averaged support certificate succeeds for **every** atom, where averaged energy fails for every atom.
- **Fixed-cycle triple failure.** C = {12,21,29}, B = (1,13,6,23,17,26,9,20,4,15,24,28): 0/144 insertions succeed, and the reversed cycle also fails. The ordering (21,29,13,12,1,6,23,17,26,9,20,4,15,24,28) of A is simple.
- **§11 reduction** from arbitrary A to zero-sum A (standard).
- **Global bad-edge matching.** Hall or rainbow deficiency in the bad-edge graph forces absorption. This is a proposal, not a theorem.

## Local checks (`experiments/certify/gap_absorption_check.py`, `.log`)
Random instances: p ∈ {17,…,37}, 6 ≤ n ≤ 14, a random minimum atom, a random simple B-cycle.
- **Theorem A:** 51,962/51,962 (root, orientation, edge) cases match the brute-force cut count.
- **Support identity:** 5,814/5,814. **Theorem B:** 5,814/5,814.
- **Theorem C:** 64/64 inequalities hold on the 32 fixed cycles with total failure.
- **Theorem D:** 28,056/28,056 equal-entry pairs lie in the band.
- **p = 31 example:** 0 successes on the cycle and on its reversal; the repaired ordering is simple. Statistics: |V−X| = 19, E = 46, N = (23, 5, 8), N_3 ≤ N_1.

## Corrections to the report's status table
- The ABS census is exhaustive through **p = 23** (10.6M instances at p = 23, §137), not p = 43. The p = 43 data are spot checks of single blocked examples (§139, §142).
- Fixed-cycle failure is not new in kind. 32 of the random small fixed cycles above fail totally, and ABS (§137) was always an existence statement over complement orderings. The p = 31 example adds inverse-free with k = 3.
