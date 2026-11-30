# Incoming report U (2026-11-30; titled "Report P" by its author): prime-field localization and multiplicative-orbit sequencing

Status: received. The orbit-lifting results were checked locally (see below). The algebraic parts were checked by hand. Not a proof of the full conjecture.

## Claims
- **P1.** The parameter algebra 𝒜_{p,n} = F_p[E]/(H_{h+1}, …, H_{p−2}, H_{p−1} − 1) is ≅ Π_{|A|=n} F_p. It is reduced, its idempotents J_B have degree ≤ h, and Graham at (p, n) ⇔ 1 ∈ 𝔠_n + 𝒟_{p,n} + (E₁).
- **P2 (orbit lifting).**
  - Setting: H ≤ F_p^× has order d, and A = C₁ ⊔ … ⊔ C_k is a union of cosets of H.
  - Claim: suppose v₀, …, v_k has v_i in distinct cosets, v_i − v_{i−1} ∈ C_i, and v_k = ζv₀. Then the ordering a₁..a_k, ζa₁..ζa_k, … is a simple cycle.
- **P3.** A triple of translated cosets of index q, with distinct centres, has intersection ≥ p/q³ − (2q³ − 3q² + 1)√p/q³ − 3/q (Weil). It is nonempty for p ≥ (2q³ − 3q² + 4)².
- **P4/P5.**
  - Every union of cosets of a nontrivial subgroup of index q is sequenceable when p ≥ (2q³ − 3q² + 4)².
  - Computer check up to the cutoff for q ≤ 7: 819,286 unions, 0 failures. So every set invariant under a nontrivial subgroup of index ≤ 7 is sequenceable, for every prime.
- **P6.**
  - Stratum saturation: 𝔠_n + 𝒟_{p,n} + (E₁) + (E_j : d ∤ j) = (1) on those strata.
  - |Stab(A)| = gcd(p − 1, {j : e_j(A) ≠ 0}).
  - The number b_{p,n} of counterexample sets is either 0 or ≥ max(8, ⌊(p/4)^{1/6}⌋ + 1, (p − 1)/gcd(n, p − 1)).
- **P7.** Graham at (p, n) ⇔ 1 ∈ 𝒱_{p,n}, the span of dilation-invariant products E^ν c_β with |ν| ≤ h.
- **Proposed target:** dim ℬ_{p,n} < (p − 1)/gcd(n, p − 1).

## Local checks (`experiments/certify/orbit_lift_check.py`, `orbit_lift_check.log`, `orbit_lift_q6.log`)
- **P3 bound:** 0/3,000 random exact triple intersections fall below the stated lower bound (q ≤ 6, p < 4000).
- **Orbit lifting, every prime up to the analytic cutoff:**

  | index q | primes | coset unions | failures |
  |---|---|---|---|
  | 3 | 77 | 231 | 0 |
  | 4 | 443 | 4,430 | 0 |
  | 5 | 854 | 21,350 | 0 |

  The prime and union counts match the report exactly. Index 6: 5,111 primes, 286,216 unions, 0 failures (matches the report). Index 7 was not rerun.
- **Lifted cycles rebuilt and verified simple:** 17,316/17,316 (p < 2000, q = 3..7).
- **P2 and the stabilizer formula:** checked by hand.
  - In P2, the vertices ζ^j v_i are distinct because the v_i lie in distinct cosets.
  - For the stabilizer formula: gA = A ⇔ g^j e_j = e_j for all j.
- **Orbit-size argument:** checked by hand. Dilations of a counterexample are counterexamples, and the orbit has size (p − 1)/|Stab|.

## Assessment notes
- **P4/P5 cover only sets with a nontrivial multiplicative stabilizer.** That is a thin family: by the lift's own bound such sets have size ≥ (p − 1)/7, or a stabilizer of order ≳ p^{5/6}.
- **Related ideas already in the repo:** cyclotomic double-transversal and folded-cycle constructions.
- **P1 and P7 are exact but p-specific.** "1 ∈ 𝒱_{p,n}" is a linear-algebra restatement of Graham at a single (p, n), of dimension ~ C(p−1, n).
- **The proposed target is not a reduction.** "dim ℬ_{p,n} < (p − 1)/gcd(n, p − 1)" bounds the number of counterexample sets. Every known upper-bound tool for counting such sets would have to control generic (asymmetric) sets, which is the original problem.
