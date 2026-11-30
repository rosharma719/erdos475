# Incoming report E (2026-11-30): A stronger local lemma for cyclic orders

Digest.

- **Cyclic-interval negative dependence.** For a uniform random cyclic order of B and events E_S = {S consecutive}, the intersection graph (S ∼ T iff S ∩ T ≠ ∅) is a valid lopsided dependency graph. Proof by contracting S to a label s and re-expanding (coupling).
- **Crossing-bipartition local lemma.** Bipartitions {S, B∖S}; crossing iff all four sets S∩T, S∖T, T∖S, B∖(S∪T) nonempty. Only crossing pairs need edges. Proof: extract the two classes at a boundary chosen from the membership pattern.
- **Conditional spread with crossing distortion.** q_P = m/C(m,|S|); weights x_P with q_P ≤ x_P Π_{Q crosses P}(1 − x_Q); G_ℱ(T) = Π_{P crosses {T,T^c}} (1 − x_P)^{−1}; Pr(σ(I) = T | avoid ℱ) ≤ G_ℱ(T)/C(m,j).
- **Inverse pairs, unconditional:** inverse-pair bipartitions never cross; x_P = q_P = 2/(m−1); a cyclic ordering with no adjacent inverse pair exists, with distortion ((m−1)/(m−3))^{s(T)} (s(T) = pairs split by T).
- **Uniform short-interval elimination.** If m ≥ 8r³, some cyclic ordering has no zero-sum interval of length ≤ r; distortion ≤ exp(2r(r+1) min(j,m−j)/(m−r+1)). For minimum atoms alone, m ≥ 8k² suffices, distortion ≤ exp(4k min(j,m−j)/(m−k+1)).
- **Two-scale absorption.** Λ_ℱ = Σ_{P∈𝒵∖ℱ} q_P G_ℱ(P) (residual collisions); K_ℱ = (k/(k−1)) Σ_i Σ_{j=i}^{m−k+i} (1/(C(k,i)C(m,j))) Σ_{ΣS = ΣT} G_ℱ(T). If Λ_ℱ + K_ℱ < 1 then A is rearrangeable.
- **Example p = 199 (k = 2):** B = {15,17,36,48,60,70,77,96,115,126,134,141,172,191,194,196}, C = {27,184}; B has 5 inverse pairs + 6 unmatched; zero-sum subset counts by size 2..8: 5, 3, 13, 25, 35, 53, 58. Ordinary union bound 51277/45045 ≈ 1.138351; old local-lemma condition impossible (j = 7: 5194/11440 > 1/e); new bound with ℱ = inverse pairs: Λ + K = 20251868125/26759829096 ≈ 0.7568 (Λ ≈ 0.628069, K ≈ 0.128732) < 1.
- Invariant Ψ(B,C) = inf (Λ_ℱ + K_ℱ); Ψ < 1 ⇒ rearrangeable. Next: long-interval repair under short-interval conditioning.
