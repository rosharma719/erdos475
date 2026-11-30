# Incoming report N (2026-11-30): Schubert-basis divided-difference descent

Status: received. Partly checked locally. Not a proof.

## Claims
1. **Theorem 1 (exact kernel).** For f ∈ (R_n)_d, the common kernel of {ρ_n ∂_w f : ℓ(w) = n−2} is (x_1^{n−1})_d, equivalently {f : x_1 f = 0}, over any field. The proof uses Schubert-basis coordinate projections and the factorization 𝔖_v = x_1^{n−1} 𝔖_ṽ when v(1) = n.
2. **Cyclic elimination.** A cyclic eigenvector f of degree < N_n is nonzero iff some ρ_n ∂_w f ≠ 0. Applied to Q_n: Q_n ≠ 0 ⇔ ∃w, ℓ(w) = n−2, with ρ_n ∂_w Q_n ≠ 0, and the descendants land in degree D_{n−1}.
3. **Integral content conservation.** γ_n = gcd_w cont(ρ_n ∂_w Q_n).
4. **Single-swap content preservation.** cont(∂_1 f) = cont(f) for any positive-degree integral cyclic eigenvector. Hence Q_n ≠ 0 (mod p) ⇔ ∂_1 Q_n ≠ 0 (mod p).
5. **Adjacent-split factorization.** Q_n = t · Q_{n−1}(t, x_3, …, x_n) · H(a), so ∂_1 Q_n = t · Q_{n−1} · J_n with J_n = (H(a) − H(b))/(a − b). Here a = x_1, b = x_2, t = a + b, u = ab, and H(Z) = Π_{j=3}^{n−1}(s_j − Z) over the partial sums s_j.
6. **Split-variable filtration.** In P_n = Z[t, u, y]/(…) (the S_2-parabolic ring), u^r P_n / u^{r+1} P_n ≅ R_{n−1}/(t^{n−1−r}) (degree shift 2r), integrally. This comes from the Schur basis σ_{i,j} = u^j h_{i−j} of G_n = Z[t, u]/(h_{n−1}, h_n).
7. **Corollaries.** For q = Q_m ≠ 0 (m = n−1): q ∉ (t^{m−2}), and every lift q̃ satisfies u² q̃ ≠ 0 and u t q̃ ≠ 0.
8. **Even n.** J_n = ±u^r + Σ_{j<r} u^j B_{n,j} with r = (n−4)/2 (monic top split coefficient). Survival of this term in the quotient is not proved.
9. **Open (per the author):** Q_{n−1} ≠ 0 ⇒ t Q_{n−1} J_n ≠ 0.

## Local checks (`experiments/linear_alternation/schubert_descent_check.py`, `.log`)
- **Theorem 1:** dim of the common kernel equals dim (x^{n−1})_d in every degree d, for n = 3, 4, 5 (mod 101), restricting either end variable. This is a dimension match, consistent with the theorem.
- **Single-swap content:** cont(∂_i f_m) = cont(f_m) for every i, m = 4..8. Contents are 1, 1, 2, 2, 2, matching γ_m from §60.
- **Split terms:** q̃, t q̃, u² q̃, u t q̃ are nonzero mod 10007 for n = 4..8 (one lift each). The monic term u^r t q̃ is nonzero for n = 4, 6, 8.

## Relation to existing work
- The factorization in (5) is the edge-splitting factorization F_m = F_{m−1} G_m (§63).
- P_n is the rank-2 two-component presentation of §65.
- "Q_{n−1} ≠ 0 ⇒ t Q_{n−1} J_n ≠ 0" is the product-persistence statement (P) of §65. By (4) it is **equivalent to the original statement Q_n ≠ 0**, so the remaining step is the full problem.
- §63 already showed that generic multiplication-injectivity fails.
- **New:**
  - the exact kernel theorem and its integral form, the content conservation;
  - single-swap preservation;
  - the u-adic filtration (3);
  - the corollaries in (7).
