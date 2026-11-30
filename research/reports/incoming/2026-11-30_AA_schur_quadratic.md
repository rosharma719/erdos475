# Incoming report AA (2026-11-30): Schur-shape support, interval formula, quadratic cancellation criterion

Status: received. Partly checked (see below). Rank 16 was not rerun. Not a proof.

## Claims
- **Theorem 1 (two-column survival).** In E_{k,d} = Alt[F_k e_d(s)]/Δ(y) = Σ c_λ s_λ, only λ = (2^i, 1^j) contribute to the terminal Fourier flow, each to a unique edge. The flow support is the edges (0, s) plus the wraparound edges (r, s) with r + s > n.
- **Theorem 2 (Schur interval formula).** Φ_{n,1}(1, z) = (−1)^k Σ (−1)^j c_{i,j} z^{k−i−j}(1 + … + z^j). Hence A₀ = c_{0,k} and A₁ = c_{0,k} − c_{0,k−1} + c_{1,k−2}. Proposed two-coefficient certificate: gcd(A₀, A₁).
- **Identity (1).** Φ_{n,1}(a, b) = ±U · 𝒜_k(U, V; b), with 𝒜_k(Z) = Alt[F*_k Π_{j<k}(Z + s_j)]/Δ(y), U = a + b, V = ab.
- **Reflection (2).** Reflection symmetry gives the factorization Φ = ±U(b − a)^ε C_k(U, V, U² − 4V).
- **Theorem 3.** Φ_{n,1} ≡ 0 ⇔ Z² − UZ + V divides 𝒜_k(U, V; Z), in characteristic ≠ 2.
- **§5.** Degree, reflection parity and symmetry alone cannot exclude the divisibility. An explicit structural counterexample polynomial is given.
- **Rank 16.** cont(Φ_{16,1}) = 8, so Q₁₆ ≠ 0 in every odd characteristic. gcd(A₀, A₁) = 16 at that rank.

## Local checks (`experiments/linear_alternation/quadratic_criterion_check.py`, `.log`)
- **Identity (1):** Φ_{n,1}(1, z) = ±(1 + z)𝒜_k(z) at every n-th root z ≠ 1, for n = 4..9.
- **gcd(A₀, A₁)** for n = 4..10: 1, 1, 4, 28, 6, 12, 36. Every prime factor is ≤ n, consistent with the report. The full contents are 1, 1, 4, 28, 6, 2, 12.
- **Factorizations of A₀:**
  - n = 8: 2·3·7·23
  - n = 9: −2²·3·30539
  - n = 10: −2²·3²·9989341 = −359,616,276

## Relation to existing work
- **A₀ = Φ_{n,1}(1, 0) is the linear boundary marker α_{n−1,1} = ±κ.** At n = 10, A₀ = −359,616,276 = α_{9,1}, the first entry of the §60 rank-9 Bézout pair.
- The large primes 30539 (n = 9) and 9989341 (n = 10) are the same ones that appear in report S's cubic boundary packet (marker t³, m = 8 and 9).
- **So the two-coefficient certificate is the linear/quadratic boundary-marker pair of §59–§61.** It survives because two integers with large, unrelated prime factors happen to be coprime away from small primes, not through any visible structure.
- Theorem 3 is an equivalence (quadratic divisibility ⇔ Φ ≡ 0), i.e. a reformulation.
- Theorem 1 (two-column support), Theorem 2 (interval formula) and identity (1) are new structural facts about the certificate.
