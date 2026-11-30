# Incoming report X (2026-11-30; titled "Report Q" by its author): relation-rank obstruction for the counterexample algebra

Status: received. Partly checked (see below). The LLL proof of Q1 was read, not audited. Not a proof.

## Claims
- **(Q1) injectivity.** If restriction to P is injective on W(A) = span of the zero-sum incidence vectors, then zero-sum subsets are determined by their intersection with P.
- **Theorem Q1 (rank-deficiency sequencing).**
  - Setting: an information set P, with m = |P|, q = n − m and L = ⌈m/q⌉.
  - Claim: if q ≥ 10⁴ L², then A has a simple cyclic ordering. The proof uses a two-class layout, Lu–Székely lopsided LLL for short intervals, conditional LLL bounds, and injectivity for long intervals.
  - Hence (for n ≳ 10⁴) a counterexample satisfies dim W(A) > n − 22 n^{2/3}.
- **Q7.** An explicit (very weak) bound on dim ℬ_{p,n}.
- **Q8.** The discriminant-localized bad variety over F̄_p has dimension ≤ ⌈22 n^{2/3}⌉ − 1.
- **Theorem Q2 (dense saturation).** If |A ∩ (−A)| ≥ (2p+4)/3 (e.g. |A| ≥ (5p+1)/6), then dim W(A) = n − 1. So relation rank cannot separate good from bad sets in the dense regime.
- **Theorem Q3 (Bézout certificate).** If h − 2 homogeneous coefficient-ideal relations in the complement variables cut out a zero-dimensional locus on Σy = 0, the number of bad complement orbits is ≤ gcd(h, p−1)·Π d_i / h!. For h = 5, degrees with product < 120 would exclude every asymmetric bad complement-5 set.

## Local checks
- **Q1 injectivity:** checked by hand (1_S − 1_T ∈ W and vanishes on P, so 1_S = 1_T).
- **Theorem Q2** (`experiments/certify/relation_rank_check.py`, `.log`): zero-sum relation rank n − 1 in 75/75 random sets meeting the hypothesis (p ∈ {23, 29, 31, 37}). The proof (well-definedness of F on S + S, additivity via a three-point chain, extension to A ∖ S) reads correctly; it needs p ≥ 22 for its counting margins.
- **Theorem Q3:** the counting is correct. Bézout bounds all geometric points, and a bad complement with stabilizer of order d contributes h!/d projective points.

## Assessment notes
- **Theorem Q1 is uniform in p but asymptotic in n.** It is vacuous unless 22n^{2/3} < n, i.e. n > 10⁴.
  - It belongs with the relation-system/torsion programme: a minimal counterexample has nearly full relation rank.
  - Theorem Q2 then shows this is automatic for dense sets, so rank arguments cannot reach the dense regime.
- **Q7 is far from the orbit threshold. Q8 is a geometric statement over F̄_p.**
- **Theorem Q3 for h = 5** would need explicit low-degree relations, uniformly in p. The coefficient relations have weights up to D ≈ p²/2, so finding low-degree ones is the whole difficulty.
  - The repo's complement-five work already gives C5 for p ≤ 113, reduced to IT(5) at large heights (ledger 2026-11-26).
