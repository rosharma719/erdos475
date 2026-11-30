# Incoming report T (2026-11-30; titled "Report O" by its author): coefficient-ideal saturation on two-parameter strata

Status: received. Checked locally (see below). Not a proof.

## Claims
- **Target.** The target needed for Graham is E_n · Disc_n ∈ √𝔠_n, not E_n ∈ √𝔠_n; repeated-root fibers can be ignored.
- **O1 (two-coset sequencing).**
  - Setting: H = ⟨ζ⟩ of order d ≥ 2 in characteristic 0 or > 2d.
  - Claim: aH ⊔ bH has a simple cyclic ordering, interleaved a, b, aζ, bζ, …, for suitable coset representatives, when the cosets are distinct, or coincident with d odd.
  - Method: the vertices form two translated cosets. Simplicity reduces to F(r) = (ζ + r)^d − (1 + r)^d ≠ 0 plus r ≠ −1, −ζ; deg F = d − 1, and Fourier interpolation handles the exceptional coset.
- **Nilpotent certificate.** For {a, a, −a, −a}, the roots a ± u, −a ± v with u² = v² = 0 give Q₄ = 2a(v − u) ≠ 0 in the splitting algebra.
- **O2.** For d ≥ 2, 2d ≤ n ≤ 4d, and characteristic 0 or > n: on the stratum E_j = 0 (j ∉ {d, 2d}), E_{2d} ≠ 0, Q_n ≠ 0 in the specialized splitting algebra. Zero roots go into distinct gaps; the coincident order-2 cases are handled by nilpotent/coinvariant certificates (n = 4, 6, 8).
- **O3.** E_{2d}^{2B−1} ∈ 𝔠_n + (E_j : j ∉ {d, 2d}) over Z[1/p…] for p > n, where B = ⌈⌊D/d⌋/2⌉.
- **Even n.** Combined with N2 on the E_n axis, the plane (E_{n/2}, E_n) meets V(𝔠_n) only at the origin, so dim V(𝔠_n) ≤ n − 3.
- **Open.** Sequencing of ≥ 3 cosets, the multivariate condition (O4); global discriminant-localized saturation; possibly imposing that the root polynomial divides X^{p−1} − 1.

## Local checks (`experiments/linear_alternation/two_coset_check.py`, `.log`)
- **O1, distinct cosets: 4,477/4,477** for p < 200 (all subgroups of order d with 2d < p, all relative cosets, normalized a = 1). This is exactly the report's count.
- **O1, coincident cosets with d odd: 90/90.** The report counts 219; the difference is likely normalization, since I fix a = 1.
- **O2, zero insertion:** Q_n ≠ 0 in 49,411/49,411 tuples (2d ≤ n ≤ 4d).
- **n = 8, d = 2 certificate:** the Artin normal form of (z₁ + z₂)(−z₄)z₂(z₂ + z₃) is −z₂z₃z₄² − z₂z₄³ − z₃²z₄² − z₃z₄³, exactly as stated.
- **Nilpotent Q₄ certificate:** checked by hand. This agrees with §151, where {a, a, −a, −a} was found not to lie in V(𝔠₄).
- **Dimension argument:** checked by hand. V(𝔠_n) is a weighted cone; the plane meets it only at the origin, so dim V + 2 − (n − 1) ≤ 0.
