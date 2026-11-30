# Incoming report AC (2026-11-30): sharp extremal bound for chord layers

Status: received. Checked numerically (see below). Not a proof.

## Claims
- **Theorem.** For unit-modulus x with Σx = 0: |P_{n,ℓ}(x)| ≤ (sin(πℓ/n)/sin(π/n))^n.
  - Proof: Parseval plus the spectral inequality (2), |sin(πqℓ/n)/sin(πq/n)| ≤ sin(πℓ/n)/sin(π/n), then AM–GM.
  - Equality: the geometric ordering of the n-th roots of unity attains it, and for n ≥ 5 it and its reversal are the only maximizers up to rotation.
  - Hence |Q_n| ≤ n^{n/2}/(2 sin(π/n))^N.
- **Coefficient bound.** |A_j| ≤ (n − 2)! n² H_{⌊n/2⌋} (n/6)^N (rational, for CRT).
- **Admitted limitation.** Complex extremality gives no modular noncancellation, so an arithmetic identity is needed.
- **Data.** gcd(A₀, A₁) for ranks 4..18: 1, 1, 4, 28, 6, 12, 36, 16, 8, 16, 8, 32, 16, 192, 16.
- **Rank 8.** A₀ = 966 = 2·3·7·23, so the constant coefficient alone fails mod 23 and a one-coefficient induction is impossible.

## Local checks (`experiments/linear_alternation/extremal_layer_check.py`, `.log`)
- **(2):** holds for all n ≤ 60 and all ℓ, q; the maximum ratio is exactly 1.
- **Layer bound:** 0 violations in 14,960 (sample, ℓ) checks. Samples are unit-modulus zero-sum configurations made of rotated regular polygons, randomly permuted, with n = 4..12.
- **Q_n bound:** never exceeded; equality holds for the geometric ordering at n = 9.
- **gcd(A₀, A₁) for n = 4..10 and A₀ = 966 at n = 8:** match the values computed in §158.

## Assessment notes
- The theorem is correct and sharp. Its uses are the CRT bound and a clean extremal characterization of the geometric ordering.
- As the report says, it does not bear on modular cancellation.
