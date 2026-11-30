# Incoming report W (2026-11-30): cross-block pair determinant; block-size obstruction

Status: received. Checked locally (see below). Not a proof.

## Claims
- **Theorem 1.** Group the labels into m pairs (a_i, b_i), with boundary vertices v_i and internal vertices w_i = v_i + a_i. Then Q_{2m} = ±Δ(v) Δ(w) Π G_i(w_i) = ±Δ(v) det[w_i^{j−1} G_i(w_i)].
- **Pair divided differences.** 𝒟_m Q_{2m} = ±Δ(v) det D.
- **Obstruction example.** At p = 17 with ordering (15,6,5,7,4,14), every pair orientation is simple, yet the unweighted alternation vanishes.
- **Theorem 2.** In the free basis a_S of R_{2m} over P_{2m}, Q_{2m} = ±Σ_S a_S Δ(v) det M_S. So Q_{2m} ≠ 0 ⇔ some C_S = Δ(v) det M_S ≠ 0, and cont(Q_{2m}) = gcd_S cont(C_S).
  - Extraction formula: C_S = ±𝒟_m(Q_{2m} Π_{i∉S}(−b_i)).
- **Theorem 3 (block-size obstruction).**
  - For n ≥ 9, independent block alternation satisfying the orbit-degree bound A > N − 2n needs a block of size exactly n − 2.
  - Blocks of size ≤ n − 3 give at most N − 3n + 9, and a block of size n − 1 kills Q_n.
- **Theorem 4.** The strongest block certificate is the two-marked polynomial Φ_{n;a,b} of degree n − 3. Its nonvanishing is equivalent to the partial alternation surviving, and to nonvanishing at some ordered pair of distinct n-th roots of unity.
- **Proposed target.** The ideal Δ(v)⟨det M_S⟩ is nonzero in P_{2m} in every characteristic p > n.

## Local checks (`experiments/linear_alternation/pair_determinant_check.py`, `.log`)
- **Theorem 1:** 272/272 random zero-sum tuples (p ∈ {101, …, 109}, n = 4..12).
- **p = 17 example:** reproduced exactly.
  - Orientation values: 2, 2, 7, 9, 6, 1, 10, 7.
  - The alternation is 0.
  - The extracted C_S at the point are (0, 10, 16, 12, 0, 1, 1, 0).
- **Theorem 3 arithmetic:** checked by hand. C(n−3, 2) + 3 = N − 3n + 9 ≤ N − 2n exactly when n ≥ 9.

## Relation to existing work
- **Theorem 4's two-marked polynomial is the binary certificate P_{m;a,b} of §61.** That section has the same two-position degree count, m − 3, and joint contents 1, 1, 2, 2, 6 (m = 4..8), 2 (m = 9).
- **Theorem 2 is an equivalence, not a reduction.** "Some C_S ≠ 0" ⇔ Q_{2m} ≠ 0, and gcd_S cont(C_S) = cont(Q_{2m}). This parallels the single-swap and content-conservation statements of report N.
- **New:**
  - the determinant presentation of the cross-block structure;
  - the cancelling-orientation example;
  - the block-size obstruction (Theorem 3), which completes report V's Theorem 5.
