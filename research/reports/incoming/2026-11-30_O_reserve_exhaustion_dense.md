# Incoming report O (2026-11-30; titled "Report L" by its author): exact reserve exhaustion; removal of the Fourier hypothesis

Status: received. L1 was checked numerically. L4 and the closing argument were checked by hand. L2, L3 and L5 are long probabilistic proofs, read but **not audited**. They give an asymptotic result only, in a regime already covered by the literature. Not a proof of the all-primes conjecture.

## Claims
- **L1 (dense spectral gap).** If |R| ≥ δp, then max_{k≠0} |R̂(k)|/|R| ≤ 1 − κ_δ, with κ_δ = (1 − cos(πδ/4))/2 ≥ δ²/16.
- **L2 (mixing with arbitrary dense labels).** If |F| ≥ εp and λ_F ≤ ρp (F = free vertices, λ_F its largest nontrivial Fourier coefficient), the restricted walk P(y,z) ∝ 1_W(z) 1_R(z−y) mixes geometrically to uniform on W, up to an O(λ_F/p) error. There is no hypothesis on R. The key point is that only O_{δ,ε}(1) frequencies are heavy.
- **L3 (greedy for arbitrary dense remaining sets).** Block random greedy consumes all but a fixed small fraction of the labels, and λ_{F_t} ≤ C(λ_{F₀} + p^{2/3}√log p) throughout. This removes report M's assumption that the labels are Fourier-pseudorandom.
- **L4 (exact pair-reserve reduction).**
  - Take disjoint reserve pairs with a common sum g.
  - Repeatedly append x_i, a, b, where a + b ≠ 0 are two pending labels; y_i becomes pending.
  - Special case: if the last two pending labels sum to zero, append x_i, a instead.
  - Extra reserve pairs are consumed by appending x_i, a.
  - This consumes everything except one label a\*. Sum conservation then puts the endpoint at −a\*, and appending a\* closes the cycle at 0.
- **Absorber.** Interchangeable equal-sum pairs in a robust matching template (BBKMM, Prop. 9.3, imported) let any ℓ released pairs be absorbed without moving the absorber's endpoint.
- **L5.** For fixed 0 < α and ε, with p ≥ p₀(α,ε), every zero-sum A with αp ≤ |A| ≤ (1−ε)p has a simple cyclic ordering. The author's rough estimate is p₀ ≤ exp(C₀ α⁻⁶ ε⁻¹³⁷). Nonzero-sum sets follow by the standard reduction.
- **Open (per the author):**
  - self-correcting spectral drift (to avoid the Grönwall exponential);
  - a cheaper absorber (the template uses patterns of 42 vertices);
  - densities α → 0 or ε → 0;
  - any practical cutoff;
  - all primes.

## Local checks
- **L1** (`experiments/certify/dense_gap_check.py`, `.log`): intervals, dilated APs, two-interval unions and random sets at p ∈ {1009, 10007}, δ ∈ {0.02, …, 0.4}. All satisfy the bound; intervals are the worst case, e.g. 0.757 vs 0.976 at δ = 0.4.
  - The proof's arc count is valid, and in fact gives the sharper 1 − (3/4)(1 − cos(πδ/4)).
- **L4:** the label accounting was checked by hand. Each step lowers the pending count by one. In the inverse-pair case y_i ≠ a because reserve labels are disjoint from the pending set. The final edge closes because Σ A = 0.
- **Step 1:** pairs with a common sum g are automatically disjoint, since a + b = a + c forces b = c.

## Assessment notes
- **Asymptotic only.** The p₀ bound is astronomically large, and the fixed-density regime is already covered by Pham–Sauermann and BBKMM.
- **The absorber is BBKMM's.** The new ingredient relative to the literature is L2/L3: mixing with arbitrary dense labels via a bounded number of heavy frequencies. Its novelty needs checking against BBKMM and Bucić–Frederickson–Müyesser–Pokrovskiy–Yepremyan.
