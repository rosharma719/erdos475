# Incoming report C (2026-11-30): Conditional vertex spread

Digest. External tool: Lu–Székely lopsided local lemma for random injections.

- **Conditional slice spread theorem.** 𝒵 = zero-sum subsets S ⊆ B with 2 ≤ |S| ≤ ⌊m/2⌋. x_j = e^{θj}/(m)_j, w_j = −log(1 − x_j), L_a = Σ_{S∋a} m |S|! w_{|S|}, L_max, L̄ = (1/m)Σ L_a. If L_max + L̄ ≤ θ then B has a simple cyclic ordering and, for uniform simple σ, Pr(σ(I) = T | simple) ≤ e^{θ min(j, m−j)}/C(m,j); hence Pr(interval sum = t | simple) ≤ e^{θ min(j,m−j)} N_j(t)/C(m,j). Label-sensitive version: ≤ exp(j L̄ + Σ_{a∈T} L_a)/C(m,j). Proof via canonical events E_{I,S,π}, dependency through shared positions/labels.
- **Weighted mixed-slice absorption.** P_{i,j} = Pr(ΣS_i = ΣT_j) for uniform S_i ∈ C(C,i), T_j ∈ C(B,j). Rearrangeable if (k/(k−1)) Σ_{i=1}^{k−1} Σ_{j=i}^{m−k+i} e^{θ min(j,m−j)} P_{i,j} < 1. Minimality restricts i ≤ j ≤ m − k + i.
- **Numerical case:** B = {±2^i : 0 ≤ i < 30}, θ = log(11/10): ordinary collision union bound 1.076131; L_max + L̄ upper bound 0.094762 < θ lower bound 0.095238 — local lemma applies where the union bound fails (family already solved by symmetric constructions).
- **Effective coset absorption.** d = (p−1)/q, M_{p,d} = (p − 2 + 3(d−1) + (d−1)(d−2)√p)/d². For block-geometric complement (L cosets of H, |H| = q): absorption if k L M_{p,d} < q (Jacobi sums). Corollary: suffices q > 2kL√p and q ≤ (p−1)²/(2kLp). Stepanov/Vyugin–Shkredov for smaller subgroups.
- Vandermonde track: no new identity; tasks — integral rank propagation, arithmetic saturation of coefficient gcd, independent verification.
- Proposed work packages: conditional anticoncentration; Vandermonde; dense/symmetric; structured cycles; independent referee. Next target: effective conditional spread dichotomy (small loads L_a or exploitable additive structure).
