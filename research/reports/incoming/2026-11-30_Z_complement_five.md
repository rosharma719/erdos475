# Incoming report Z (2026-11-30): complement-five, extended range and coset constructions

Status: received. The coset constructions were checked (see below). The C5 extension to p ≤ 179 and the integer seeds through height 20 were **not** rerun. Not a proof.

## Claims
- **R1.** C5 (Graham for |A| = p − 6) holds for every prime p ≤ 179, extending p ≤ 113. That is 304,903 dilation orbits for p ∈ [127, 179], each certificate checked directly.
- **Integer two-path seeds IT(5) through height 20.** 7,850 new five-sets; 10,004 in total.
- **R2 (three-coefficient reduction).** If uE₂, vE₃ and wE₄ + zE₂² lie in the coefficient ideal mod p with uvw ≠ 0, then any complement-five counterexample has its hole set equal to a coset of the order-5 subgroup.
- **R3 (quotient skip).**
  - Setting: g generates F_p^×/H, ω ∈ H, and ζ = ωg^q generates H.
  - Claim: if (ωg² − 1)/(g − 1) ∈ H ∪ gH, then complements of the cosets of H are sequenceable.
- **R4 (twisted interior skip).** A further construction, with explicit witness at p = 8821.
- **R5.** For every p < 10⁴ (306 primes with 5 | p − 1), the complement of an order-5 coset is sequenceable.
- **R6.** Contracting vertices of full geometric cycles reaches only O(φ(p − 1)) orbits of minimal zero-sum 5-sets, against ~p³/120 inverse-free orbits. Geometric contraction cannot cover complement-five.
- **Proposed target:** uniform survival of the weight-2, weight-3 and weight-4 (mod E₂²) coefficient components.

## Local checks (`experiments/certify/coset_complement_check.py`, `.log`)
- **R4 witness at p = 8821:** valid. ζ has order 5 and h, ω ∈ H; the lifted cycle has 8,815 distinct labels, no repeated vertex, and closes at 0; the 5 missing labels form one coset of H.
- **R3 sweep over all primes < 10⁴ with 5 | p − 1: 305/306 certified.** The only exception is p = 8821, which R4 resolves. This reproduces the report (236 + 69 + 1). An earlier version of the script capped g ≤ 400 and used a wrong membership test; it is superseded.
- **R2:** checked by hand. With E₁ = 0 on both sides, comparing coefficients of the identity ∏(1 − at)∏(1 − ht) = 1 − t^{p−1} up to t⁴ forces e₂(H) = e₃(H) = e₄(H) = 0.
- **R6:** the counting reads correctly; not rechecked numerically.

## Assessment notes
- R1 and the IT(5) extension are computational and should be rerun before being recorded as established.
- R2 replaces the constant packet (γ_n) by three low-weight packets. Uniform survival of those is the same kind of statement as the constant-packet problem.
