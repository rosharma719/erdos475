# Incoming report S (2026-11-30): boundary certificates via alternation; generic-transfer obstruction

Status: received. Checked locally (see below). Not a proof.

## Claims
1. **Restriction identity.** ρ_{x₂=0}(∂₁Q_n) = T_m := tB_m (m = n − 1). So T_m ≢ 0 (mod p) ⇒ Q_n ≢ 0 (mod p), in both parities.
2. **Theorem 1 (complete boundary detector).**
   - cont(B_m) = gcd over cubic monomials M of c_M, where Alt(M·B_m) = c_M Δ_m.
   - cont(T_m) = gcd of c_M over the cubic M divisible by t.
   - The c_M can be evaluated exactly at the integer point a_i = 2i − m − 1, with no quotient reduction.
3. **Data.**

   | chord rank | cont B | cont T |
   |---|---|---|
   | 9 | 2 | 6 |
   | 10 | 1 | 1 |
   | 11 | 1 | 1 |
   | 12 | 2 | 2 |

   Hence Q_n survives in every odd characteristic for n ≤ 12.
4. **Theorem 3 (star alternation).** tT_m = ±Q_m(W₀ + W₁) with W_i = P'(S_i). If T_m = 0, then Q_m W_{i+1} = −Q_m W_i; for odd m (characteristic ≠ 2), Q_m W_i = 0 for all i.
5. **Theorem 4.** The map L_m : E_m → (R_m)_{N_m−3}, q ↦ q·(H(t) − H(0))/t, has a nonzero kernel for large m, already at m = 10: dim ≥ 1101 − 155. Here E_m is the dihedral-character component of (R_m)_{D_m}. Generic transfer using degree and symmetry alone is impossible.
6. **Identity.** Q_m · Π x_i = ±Δ(S) (mod e₁), but Alt(Δ(S)) = 0 for ranks 3..9.
7. **Target.** A uniform bound on the quadratic/cubic boundary-packet gcd.

## Local checks (`experiments/linear_alternation/alternation_packet_check.py`, `packet_pattern_scan.py`, logs)
- **Alternation method:** exact via CRT over 31-bit primes. For m = 4..9 it reproduces the Artin-basis contents of §151 exactly. cont B: 2, 1, 2, 2, 2, 1; cont T: 2, 2, 2, 6, 6, 1. m = 10 (rank 11): cont B = cont T = 1, matching the report.
- **Alt(Δ(S)) = 0** at the test point for m = 3..7. **dim (R_10)₃ = 155.**
- **Theorem 3 identity:** checked by hand (W₀ = (−1)^{m−1} t H(0), W₁ = (−1)^{m−2} t H(t)).
- **Pattern scan of individual cubic markers (m = 5..9).** No simple marker shape stays a unit. Coordinates carry large primes, e.g. t²x₂: 2, −68 = −2²·17, −2628 = −2²·3²·73, 2⁷·3·5·239, …
  - The primes 17 and 73 are the same ones the old linear packet produced (§63, ledger "17, 73, 661").
  - Reflection pairs agree up to sign (t²x₂ ↔ t²x_m, x₂³ ↔ x_m³).

## Relation to existing coverage
- The ledger already records the linear packet g_m for m ≤ 14 (Graham for every |A| ≤ 15 at every prime) and boundary/binary contents through rank 13 (reported through 17), with no prime factor above 3 (algebraic programme, status section).
- So the rank 9–12 results confirm known coverage; they do not extend it.
