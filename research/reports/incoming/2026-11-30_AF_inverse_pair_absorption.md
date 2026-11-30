# Incoming report AF (2026-11-30): sharp inverse-pair absorption into a fixed cycle

Status: received. Checked locally (see below). Not a proof.

## Claims
- **Setting.** U is the vertex set of a simple cycle of a zero-sum B (|B| = m), and {a, −a} is disjoint from B. Let r(a) = |U ∩ (U + a)|.
- **Theorem.**
  1. If r(a) < m/2, a wrap insertion (a, v − u, −a) at some edge u → v gives a simple cycle of B ∪ {a, −a}.
  2. If r(a) = m/2 and every wrap insertion fails (both orientations), then U = T ⊔ (T + a) alternates around the cycle.
  3. In that exceptional configuration, no placement of a and −a anywhere in the fixed cycle works.
  - Proof idea: failing wraps make T a vertex cover of the cycle graph; at equality the only covers of size m/2 are the two parity classes; an interval-counting argument rules out every other placement.
- **Escape condition.** One adjacent transposition of B with w_i ∉ U and |{w_i ± a} ∩ (U ∖ {u_i})| ≤ 1 destroys the exceptional configuration. The report tested this on 7,814 samples; it is not proved universally.

## Local checks (`experiments/certify/inverse_pair_check.py`, `.log`)
- **(1):** 36,875/36,875 random fixed cycles with r(a) < m/2 admit a wrap insertion.
- **(2):** in random sampling, the r(a) = m/2 cases (1,206) never had all wraps failing. So I constructed exceptional configurations directly (vertices alternating T, T + a; exact r(a) = m/2; distinct labels avoiding ±a).
- **(3):** in 3,000/3,000 constructed exceptional configurations, no placement of a, −a anywhere in the fixed cycle works.
- **Escape:** in 3,000/3,000, one adjacent transposition of B followed by some placement works.

## Relation to existing work
- **Part (1) is report K's support theorem (Theorem B) at k = 2.** With X = {0, a}, |V − X| = 2m − r(a), so 2|V − X| > 3m ⇔ r(a) < m/2.
- **The k = 2 case of ABS (existence over cycles) is already resolved analytically** (§129, Theorem 123).
- **New here:** the exact equality-case classification (alternating T ⊔ (T + a)), and the proof that the fixed-cycle obstruction is total.
