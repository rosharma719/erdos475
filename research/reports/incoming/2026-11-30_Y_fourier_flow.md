# Incoming report Y (2026-11-30): exterior recurrence and the Fourier-flow identity for the adjacent two-marked certificate

Status: received. The certificate contents were checked independently (see below). Theorems 2–3 were read; the identities were not independently derived. Not a proof.

## Claims
- **Theorem 1 (exterior recurrence).**
  W(S) = (Σ_{i∈S} ±W(S∖{i})) ∧ v(s(S)), with v(z) = (z, …, z^{n−1}) at the roots of unity.
  The recurrence costs about C(2n−1, n) states instead of n! permutations.
- **Extraction.** Φ_{n,1}(a,b) = ±W(S) ∧ v(−b) / Δ(Y). This is the adjacent two-marked certificate, i.e. §61's binary certificate P_{m;a,b} for adjacent marked labels.
- **Theorem 2 (single wraparound).** In the integer cyclic-shift encoding 𝒯_n^{n−2}(1 ⊗ 1), every terminal coefficient C_{h;r,s} has r + s − h ∈ {0, n}.
- **Theorem 3 (Fourier-flow identity).** (1 − z)Φ_{n,1}(1, z) = Σ_{r<s} w_{rs}(z^{r̄} − z^{s̄}). Hence cont(Φ_{n,1}) = gcd of the vertex divergences of an explicit integer flow.
- **Contents, ranks 4..15:** 1, 1, 4, 28, 6, 2, 12, 16, 8, 8, 8, 32. Every prime factor is ≤ n, so Q_n ≠ 0 in every admissible characteristic through rank 15.
- **Open:** show that the exterior-generated flow is never a circulation modulo p > n.

## Local checks (`experiments/linear_alternation/adjacent_marked_check.py`, `.log`)
- Method: an independent route (direct alternation at n-th roots of unity in F_q, interpolation of the degree-(n−3) polynomial, CRT with the report's coefficient bound).
- **Contents for n = 4..10: 1, 1, 4, 28, 6, 2, 12.** These match the report exactly. Polynomials:
  - n = 4: −1 − z
  - n = 5: 1 − z²
  - n = 6: 4(1 + z − z² − z³)
  - n = 7: −28(1 + 6z + 10z² + 6z³ + z⁴)

## Relation to existing work
- **The adjacent certificate is one member of the binary-certificate family (§61).**
  - The ledger's joint contents over all marked pairs are 1, 1, 2, 2, 6 (m = 4..8) and 2 (m = 9). The single adjacent pair is weaker; for example it has content 28 at rank 7.
  - Ranks 11–15 extend the single-certificate data. Coverage of Graham itself is already recorded through |A| ≤ 15 via the linear packet.
- **The exterior recurrence and the Fourier-flow encoding are new.** They give the first presentation of the certificate as an explicit integer operator power.
