# Incoming report AD (2026-11-30): singleton-conflict blocker core; equal-block construction; rank 19; modular nilpotence

Status: received. The combinatorial core was checked locally (see below). Theorem 7 and rank 19 were not checked. Not a proof.

## Claims
- **Theorems 1–2.** If a boundary swap of a bad split S *newly* creates a bad split T, then some intersection cell of S and T is a singleton. In an inverse-free zero-sum set, two distinct splits have at most one singleton cell, so at most one boundary swap of S can create a given T.
- **Theorem 3.** If the singleton-conflict graph is a forest, weighted adjacent-swap descent terminates in a simple ordering.
- **Theorem 4 (compatibility).**
  - Setting: neighbours T = {x} ∪ R and U = {y} ∪ Q of S.
  - Same side: compatible iff |R ∩ Q| = max(0, |R| + |Q| − (m − 2)).
  - Opposite sides: compatible iff y ∉ R and x ∉ Q.
  - x = y: never compatible.
- **Theorem 5 (core reduction).**
  - Peeling: repeatedly remove splits with no compatible pair of remaining neighbours.
  - Claim: if some ordering avoids every core split, a simple ordering exists, via weights 2^i in peeling order. In particular an empty core implies A is sequenceable.
- **Theorem 6.** If μ + ν < 2 on the core, a core-free ordering exists. Exact rational formulas (4)/(5) are given for ν.
- **Census.** All 9,200 inverse-free zero-sum sets for p ≤ 23 are certified by peeling + first moment + blocker inequality. The dense p = 31 set has all 528 splits in its core, with μ = 7606/3003 and ν ≈ 0.2399, so it is not certified.
- **Theorem 7.** A = C₁ ⊔ … ⊔ C_t (t ≤ 4), with equal-size zero-sum blocks and every zero-sum subset size divisible by k, is sequenceable.
- **Rank 19.** cont(Φ_{19,1}) = 4 and gcd(A₀, A₁) = 16.
- **Theorem 8.** In R_n ⊗ F_p, L_I = Σ_{i∈I} x_i (|I| = ℓ) has nilpotence index min(p, ℓ(n − ℓ) + 1). Example: n = 10, ℓ = 4, p = 11, with Pieri Smith form diag(1, …, 1, 55). So generic lower-half Lefschetz injectivity fails at admissible primes.

## Local checks (`experiments/certify/blocker_core_check.py`, `.log`)
- **Theorem 1 (newly created splits have a singleton cell): 553/553.**
  - An earlier run that also counted splits already contiguous before the swap is superseded.
- **Theorem 2:** 0/752 split pairs have more than one singleton cell.
- **Theorem 4 formula vs brute force over all arrangements, newly created splits: 478/478.**
  - The first run counted pre-existing contiguity and reported a spurious mismatch.
- **Theorem 5 descent:** from random orderings, for sets with empty core: 48/48 terminate in a simple ordering (p ≤ 31, n ≤ 13).
- **Census** (all inverse-free zero-sum subsets of F_p^×, not quotiented):

  | p | sets | empty core | core μ < 1 | combined |
  |---|---|---|---|---|
  | 7 | 2 | 2 | 2 | 2 |
  | 11 | 22 | 22 | 22 | 22 |
  | 13 | 56 | 56 | 56 | 56 |
  | 17 | 384 | 368 | 384 | 384 |
  | 19 | 1,034 | 900 | 1,010 | 1,034 |

  These match the report exactly. p = 23 was not rerun.
- **p = 31 dense example:** 528 splits, core 528, μ = 7606/3003 = 2.5328005, ν = 0.239895. Matches exactly.

## Assessment notes
- **This is a deterministic mechanism valid at every p.**
  - It certifies sets whose zero-sum relation system is sparse enough.
  - It fails exactly on dense relation systems (the p = 31 example), which is the regime where report X showed relation rank is already full.
  - The obvious next test: does a two-swap (or longer) blocker extension empty the p = 31 core?
- **Theorem 8** is the same phenomenon as §66, where the Gr(5,10) Pieri determinant −143 = −11·13 showed admissible-prime rank loss.
