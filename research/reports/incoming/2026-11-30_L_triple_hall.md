# Incoming report L (2026-11-30): triple Hall absorption, type potential, marker-dimension obstruction

Status: received. The finite and type-level claims were checked locally. The 2.93M exhaustive census and the 320k-cycle comparison were **not** rerun. Not a proof.

## Claims
1. **Theorem 1 (descent).** Writing k for the minimum atom size: when n < 2k, no proper zero-sum subsets exist; when n = 2k, a swap fixes complementary bad k-windows. In the n = 2k+1 case, one of the two boundary swaps of a bad k-window strictly reduces the number of bad k-windows, because a_1 = a_k = u + v is impossible.
2. **Theorem 2 (exact triple-edge criterion).** For C = {a,b,c} a minimum atom, edge y→z is good iff there are distinct a, c with a ∈ P_y, c ∈ M_z and (a ∈ P_z or c ∈ M_y). Here P_y = {x ∈ C : y+x ∉ V} and M_y = {x ∈ C : y−x ∉ V}. This gives 64 types, independent of p and m.
3. **Theorem 3 (label-aware Hall).** Let H be the bipartite graph on V → V with an edge when z−y ∈ B and the edge is bad. If ν(H) < |V|, every simple B-cycle on V absorbs. In particular |I| > min(|U|, |D|) suffices, where I = {P = M = C}, U = {P = ∅}, D = {M = ∅}.
4. **Data.**
   - The Hall test certifies 320,000/320,000 sampled cycles (Prop. 180 set), versus 33.8% for energy and 71.9% for support.
   - In 319,954 of those cycles a single vertex witnesses the Hall deficiency.
   - On the lexicographically first simple cycle, the Hall test certifies 2,933,392/2,933,392 set–atom pairs (inverse-free, p ≤ 31, exhaustive), 12,000 random instances at p ∈ {37, 43, 53, 61}, and 1,199 of 1,200 random instances up to p = 1009 (one search hit its node limit).
5. **Exceptional vertex set.** For C = {12,21,29} and the failing B-cycle at p = 31, the failing cycle is the only simple cycle on its vertex set V. So repair has to change V.
6. **Theorem 4 (type potential).** Slack δ(T,T') = 4 − w(T) + h(T') − h(T) is ≥ 0 on all bad transitions (1,585 bad, 124 zero-slack). The only nontrivial zero-slack SCC is {(∅,C), (C,C), (C,∅)}, and a zero-slack path has ≤ 3 noncritical types.
   - **Cor 4.1:** total failure implies E ≥ 2m + t/3.
   - **Cor 4.2:** E ≤ 2m implies absorption; the equality case is excluded by a translation argument in F_p.
7. **Theorem 5 (compatible rectangle).** |L| + |R| > m implies absorption for every cycle on V. Under an independent-hole heuristic, this holds when the hole probability q exceeds 0.52217, i.e. vertex density below ≈ 0.478.
8. **Theorem 6 (marker dimension).** For α < 1/2 and large n, some nonzero q ∈ (R_n)_{D_n} with the dihedral character of Q_n is killed by every partial alternation with ≤ αn marked coordinates. So bounded-marker detection must use product-specific structure.
9. **Algebraic target.** An integral divided-difference descent u_n Q_{n−1} = Σ a_w ρ_n ∂_w Q_n with ℓ(w) = n−2 and u_n having only prime factors ≤ n. Open.

## Local checks (`experiments/certify/triple_hall_check.py`, `.log`; `exceptional_vertexset.log`)
- **Theorem 4:** reproduced exactly: 1,585 bad transitions, 124 zero-slack, 0 negative-slack; one nontrivial SCC = the three critical types; at most 3 noncritical types per zero-slack path.
- **Theorem 2:** 2,803/2,803 edges match brute force (inverse-free random instances, p ≤ 43).
- **Theorem 1 (n = 2k+1 descent):** 250/250.
- **Exceptional V:** exactly 1 simple Hamiltonian cycle (the failing one), and H has a perfect matching. Confirmed.
- **Theorem 5 / Hall** on 482 random inverse-free cycles (p ≤ 43): every cycle had |L| + |R| > m and a Hall deficiency, and all absorb. No totally failing cycle appeared, so Cor 4.1/4.2 were checked only at type level.
- **Theorem 5 polynomial root:** 0.522166396.
- **Theorem 6 counts:** M(n, n/4) / (dim(R_n)_n / 2n) falls from 0.38 (n = 10) to 4.3e−8 (n = 80), as predicted.
