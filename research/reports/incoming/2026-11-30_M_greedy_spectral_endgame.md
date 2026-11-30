# Incoming report M (2026-11-30; titled "Report K" by its author): greedy sequencing with a spectrally controlled endgame

Status: received. K1 and K2 were checked locally. K3–K6 are long probabilistic proofs: I read them but did not audit them line by line. Not a proof of Graham's conjecture.

## Claims
- **Scaling (author's C++).** Random greedy to the first dead end, then a random tail, then one round of 2-SAT repair (Theorem 2 of report J).

  | density | p = 1009 | p = 10007 | p = 100003 |
  |---|---|---|---|
  | 0.5 | 50/50 | 50/50 | 20/20 |
  | 0.8 | 41/50 | 49/50 | 20/20 |
  | 0.9 | 3/50 | 31/50 | 20/20 |

  The unused tail at the dead end is roughly constant in p (about 24 at density 0.9). The normalized availability minimum improves with p.
- **K1 (deterministic dead end on Fourier-pseudorandom sets).** Take Q = quadratic residues, g a generator of Q, and the prefix v_i = gⁱ − 1 (0 ≤ i < q). Then U = Q − 1 and s = g⁻¹ − 1. Set C = (Q − h) ∖ ((g−1)Q ∪ {0}) with h = s + 1, remove a 5-set D (chosen by Dias da Silva–Hamidoune) so the total is zero, and put R = C ∖ D, A = E ⊔ R.
  - Then |A| ≈ 3p/4, all of Â, R̂, Û are O(√p), and α(s) = 0.
  - **The deterministic Fourier version of G1 is false.**
- **K2 (spectral exceptional-set avoidance).** If α(s) ≥ μ/3, 12M < μ³ and μ ≥ 6, there is a legal step keeping α ≥ μ'/3. Here M = min(λ_R² u(1 − u/p), λ_U² r(1 − r/p)), with λ_R, λ_U the largest nontrivial Fourier coefficients of R and U.
- **K3 (block-mixing greedy).** Blocks of length L = p^{1/3}. Assume δp ≤ |A| ≤ (1−ε)p and λ_A ≤ ηp. Then a modified random greedy orders all but δ'p elements with high probability, and λ_{R_t}, λ_{U_t} ≤ C(λ_A + p^{2/3}√log p) throughout.
- **K4 (bounded-pattern preservation).** N_H(F_t) = p(|F_t|/p)^h + O(λ_A + p^{2/3}√log p), uniformly over patterns with |H| = h.
- **K5 (two-bridge absorption).** Any prescribed label a with |F ∩ (F − a)| ≥ γp can be appended via two reserve labels. The leftover reserve is not consumed.
- **K6.** Ordinary random greedy, not only the modified one, has uniformly concentrated in- and out-availability up to the residual density.
- **Open (per the author):**
  - reserve closure (exhaust the reserve and close at 0);
  - structured initial sets (large Fourier coefficient);
  - explicit constants and cutoff;
  - fixed-set bounded-core exclusion.

## Local checks (`experiments/certify/greedy_spectral_check.py`, `.log`)
- **K1** at p = 137, 1009, 10007, 100003. All assertions pass:
  - the prefix is simple with distinct nonzero labels;
  - U = Q − 1, and A is zero-sum and disjoint from the used labels;
  - every label in R is blocked (α(s) = 0) against naive means 14.6, 123.6, 1248, 12498;
  - |A| and |R| exactly as in the report's table;
  - max nontrivial Fourier coefficient / √p ∈ [0.99, 1.12].
- **K2:** the Parseval identity holds to 1e−15 on 200 random (R, U). The one-step extension succeeds from all 12,467 qualifying endpoints.

## Reading notes on K3–K6 (unaudited)
- The error bookkeeping in K3 is consistent. Over p/L blocks it gives Azuma √(pL log p), burn-in p/L, coupling L², and a Grönwall term in λ, so L = p^{1/3} balances at p^{2/3}.
- The Z-term in K6 handles the i = j coincidences correctly: v_{i−1} = x, or 2a_i = x − v_{i−1}.
- **Scope.** Dense (δp ≤ |A| ≤ (1−ε)p) and Fourier-pseudorandom (λ_A ≤ ηp) sets only. η, δ' and the implied p₀ are inexplicit.
