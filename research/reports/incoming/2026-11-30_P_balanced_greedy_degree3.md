# Incoming report P (2026-11-30; titled "Report M" by its author): polynomial spectral bootstrap and degree-three absorption

Status: received. The finite combinatorial claims (M4, M5) and the balancing construction (M1) were checked locally. M2, M3 and M6 (probabilistic) were read, not audited. Asymptotic only; not a proof of the all-primes conjecture.

## Claims
- **M1 (support-preserving balancing).** If P is row-stochastic with ‖ΠPΠ‖ ≤ 1 − γ, entries ≤ D/m and column sums within τ of 1, where τ ≤ cγ/√D, then Q_ij = P_ij(1 + v_j − (Pv)_i) is doubly stochastic. Here (I − H)v = b, H = C⁻¹PᵀP, b_j = (1 − c_j)/c_j. Moreover Q/P ∈ [1/2, 3/2] and ‖ΠQΠ‖ ≤ 1 − cγ.
- **M2 (balanced restricted Cayley walk).** Arbitrary dense R, pseudorandom F. The walk is exactly doubly stochastic on W ⊆ F, with |F ∖ W| = O(λ²/p) and spectral gap c δ².
- **M3 (polynomial greedy).** The linear drift error disappears; only an error quadratic in λ remains. Grönwall is no longer needed, and the sufficient condition is p ≥ C δ⁻⁴⁰ ε⁻¹⁶.
- **M4 (degree-three template).** A slot of degree d becomes a chain of d slots with d − 1 fixed pairs, matching-equivalent under every deletion. This turns the BBKMM degree-40 template into degree 3, with ≤ 120t slots and a placement pattern of 5 vertices instead of 42.
- **M5.** With 2 ≤ ℓ < |X|, no template of maximum slot degree ≤ 2 is robust to all ℓ-deletions.
- **M6.** Every A with αp ≤ |A| ≤ (1 − ε)p has a valid ordering when p ≥ C α⁻⁸⁰ ε⁻³³⁶ (sharper form: p^{1/3}/√log p ≥ C' α⁻²⁰ ε⁻⁸⁴). Corollary: p^{399/400} ≤ |A| ≤ p − p^{399/400} for large p.
- **Open (per the author):**
  - ordinary unweighted greedy;
  - extreme densities (the tail scale ℓ ~ α²h⁸/p⁷ with h = p − |A|);
  - the characteristic-uniform algebraic closure;
  - all primes.

## Local checks (`experiments/certify/balanced_template_check.py`, `.log`)
- **M4:** the chain transform agrees with the original template on 2,585/2,585 (template, deletion set) instances (random templates with up to 6 flexible and 3 fixed pairs, ℓ ∈ {1, 2}). Maximum new slot degree is 3.
- **M5:** exhaustive search over 14,369 small templates with maximum slot degree ≤ 2 (3–5 flexible pairs, 2 ≤ ℓ < |X|) found no robust template.
- **M1** on 30 restricted Cayley walks (p ≤ 211):
  - Q is exactly doubly stochastic (errors ~1e−15).
  - The compressed norm is preserved (e.g. 0.340 → 0.353).
  - Q/P stays in [1/2, 3/2] in 22/30 cases. The others have τ ≈ 0.3–0.45, outside the theorem's small-τ hypothesis.

## Assessment
- The bound is polynomial but still enormous: α = ε = 0.1 gives p₀ ≳ 10⁴¹⁶ times an absolute constant.
- This range is already covered by Pham–Sauermann / BBKMM.
- M4/M5 are clean and self-contained. They are worth recording regardless.
